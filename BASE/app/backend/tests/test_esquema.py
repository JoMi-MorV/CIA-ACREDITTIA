"""Invariantes del esquema: versión, RLS y los chequeos de 05_verificacion.sql.

Estas pruebas no ejercitan la API: verifican que la base que la API asume es la
que realmente hay. Si una de ellas falla, todas las demás pierden valor porque
el aislamiento y la confidencialidad dejan de estar garantizados por el motor.
"""
from __future__ import annotations

import sqlalchemy as sa
import pytest

from app.database import SCHEMA_VERSION, schema_version


def _simular_esquema_anterior_a_v21(connection):
    connection.execute(sa.text(
        "ALTER TABLE password_reset_tokens "
        "DROP CONSTRAINT IF EXISTS ck_password_reset_tokens_uso"))
    connection.execute(sa.text(
        "ALTER TABLE password_reset_tokens DROP COLUMN IF EXISTS uso"))


def test_version_de_esquema(esquema):
    """Los scripts de negocio y consola instalan la versión exigida por la API."""
    assert SCHEMA_VERSION == 26
    assert schema_version() == SCHEMA_VERSION


def test_health_esquema(app_cliente):
    r = app_cliente.get("/health/esquema")
    assert r.status_code == 200, r.text
    assert r.json() == {"status": "ok", "schema_version": SCHEMA_VERSION}


def test_ajustes_negocio_persisten_en_el_esquema(esquema, motor_admin):
    with motor_admin.connect() as conn:
        fila = conn.execute(sa.text(
            "SELECT valor_uf, cac_clp, margen_bruto_pct, objetivo_churn_pct "
            "FROM ops_ajustes_negocio WHERE id = true")).one()
    assert tuple(map(float, fila)) == (39000.0, 0.0, 80.0, 2.0)


def test_migracion_v26_inicializa_precio_y_baseline_desde_catalogo(
        motor_admin, monkeypatch, empresa_a):
    from app import database

    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        plan_id = conn.execute(sa.text(
            "INSERT INTO planes (nombre, precio, moneda, periodo, activo) "
            "VALUES ('Plan migración NRR', 1234, 'CLP', 'anual', true) "
            "RETURNING id")).scalar_one()
        suscripcion_id = conn.execute(sa.text(
            "INSERT INTO suscripciones "
            "(company_id, plan_id, estado) "
            "VALUES (:company_id, :plan_id, 'activa') RETURNING id"),
            {"company_id": empresa_a["company_id"],
             "plan_id": plan_id}).scalar_one()

        conn.execute(sa.text(
            "DROP TRIGGER trg_suscripcion_evento ON suscripciones"))
        conn.execute(sa.text(
            "DROP TRIGGER trg_suscripcion_precio_contratado ON suscripciones"))
        conn.execute(sa.text("DROP TABLE suscripcion_eventos"))
        conn.execute(sa.text(
            "ALTER TABLE suscripciones "
            "DROP CONSTRAINT ck_suscripciones_precio_contratado, "
            "DROP CONSTRAINT ck_suscripciones_periodo_contratado, "
            "DROP COLUMN precio_contratado, "
            "DROP COLUMN moneda_contratada, "
            "DROP COLUMN periodo_contratado"))
        conn.execute(sa.text(
            "ALTER TABLE ops_ajustes_negocio "
            "DROP COLUMN historial_suscripciones_desde"))
        conn.execute(sa.text(
            "DROP FUNCTION fn_registrar_suscripcion_evento()"))
        conn.execute(sa.text(
            "DROP FUNCTION fn_suscripcion_precio_contratado()"))
        conn.execute(sa.text(
            "DELETE FROM app_schema_migrations WHERE version = 26"))

    try:
        assert database.schema_version() == 25
        assert database.apply_schema() == 26
        assert database.apply_schema() == 26
        with motor_admin.connect() as conn:
            precio, moneda, periodo = conn.execute(sa.text(
                "SELECT precio_contratado, moneda_contratada, "
                "periodo_contratado FROM suscripciones WHERE id = :id"),
                {"id": suscripcion_id}).one()
            baseline = conn.execute(sa.text(
                "SELECT evento, precio_contratado, source_key "
                "FROM suscripcion_eventos WHERE suscripcion_id = :id "
                "AND evento = 'baseline'"),
                {"id": suscripcion_id}).one()
        assert tuple(map(str, (precio, moneda, periodo))) == (
            "1234.00", "CLP", "anual")
        assert baseline.evento == "baseline"
        assert float(baseline.precio_contratado) == 1234
        assert baseline.source_key == f"migration-v26:{suscripcion_id}"
    finally:
        database.apply_schema()


def test_esquema_futuro_exige_migrar_antes_de_arrancar(motor_admin, monkeypatch):
    from app import database
    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        conn.execute(sa.text("ALTER TABLE users ADD COLUMN IF NOT EXISTS rut text"))
        conn.execute(sa.text(
            "INSERT INTO app_schema_migrations (version) VALUES (14) "
            "ON CONFLICT DO NOTHING"))
    try:
        assert not database.schema_version_compatible(14, 13)
        with pytest.raises(RuntimeError):
            database.assert_schema_version(13)
    finally:
        with motor_admin.begin() as conn:
            conn.execute(sa.text("DELETE FROM app_schema_migrations WHERE version = 14"))


def test_migracion_indices_desde_v7_repetible(motor_admin, monkeypatch):
    """Una base existente recibe los índices y repetir migración no cambia datos."""
    from app import database

    indices = ("ix_ops_jobs_componente", "ix_ops_jobs_pausado_por",
               "ix_ops_runs_actor", "ix_ops_incidentes_creador",
               "ix_metricas_plan_plan")
    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        antes = conn.execute(sa.text("SELECT count(*) FROM ops_jobs")).scalar()
        _simular_esquema_anterior_a_v21(conn)
        for nombre in indices:
            conn.execute(sa.text(f"DROP INDEX {nombre}"))
        conn.execute(sa.text("DELETE FROM app_schema_migrations WHERE version >= 8"))
    try:
        assert database.schema_version() == 7
        assert database.apply_schema() == SCHEMA_VERSION
        assert database.apply_schema() == SCHEMA_VERSION
        test_foreign_keys_con_indice(motor_admin)
        with motor_admin.connect() as conn:
            assert conn.execute(sa.text("SELECT count(*) FROM ops_jobs")).scalar() == antes
    finally:
        # Restaurar también si falla una aserción, sin contaminar otros casos.
        database.apply_schema()


def test_migracion_sesion_desde_v8(motor_admin, monkeypatch):
    from app import database
    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        _simular_esquema_anterior_a_v21(conn)
        conn.execute(sa.text("ALTER TABLE users DROP COLUMN auth_version"))
        conn.execute(sa.text("DELETE FROM app_schema_migrations WHERE version >= 9"))
    try:
        assert database.schema_version() == 8
        assert database.apply_schema() == SCHEMA_VERSION
        assert database.apply_schema() == SCHEMA_VERSION
        with motor_admin.connect() as conn:
            assert conn.execute(sa.text("SELECT count(*) FROM users WHERE auth_version <> 0 OR auth_version IS NULL")).scalar() == 0
    finally:
        database.apply_schema()


def test_migracion_actualiza_frecuencia_del_despachador(motor_admin, monkeypatch):
    from app import database

    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        _simular_esquema_anterior_a_v21(conn)
        conn.execute(sa.text(
            "UPDATE ops_jobs SET cron_expr='5 * * * *' "
            "WHERE clave='reportes_programados'"))
        conn.execute(sa.text("DELETE FROM app_schema_migrations WHERE version >= 12"))
    try:
        assert database.schema_version() == 11
        assert database.apply_schema() == SCHEMA_VERSION
        assert database.apply_schema() == SCHEMA_VERSION
        with motor_admin.connect() as conn:
            cron = conn.execute(sa.text(
                "SELECT cron_expr FROM ops_jobs "
                "WHERE clave='reportes_programados'")).scalar_one()
        assert cron == "* * * * *"
        with motor_admin.connect() as conn:
            backup_schedule, backup_active = conn.execute(sa.text(
                "SELECT cron_expr, activo FROM ops_jobs "
                "WHERE clave='admin_backup'")).one()
        assert backup_schedule == "0 2 * * *"
        assert backup_active is False
    finally:
        database.apply_schema()


def test_migracion_v22_actualiza_respaldo_semanal_a_diario(motor_admin, monkeypatch):
    from app import database

    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        conn.execute(sa.text(
            "UPDATE ops_jobs SET cron_expr='0 2 * * 0' "
            "WHERE clave='admin_backup'"))
        conn.execute(sa.text(
            "DELETE FROM app_schema_migrations WHERE version >= 23"))
    try:
        assert database.schema_version() == 22
        assert database.apply_schema() == SCHEMA_VERSION
        with motor_admin.connect() as conn:
            schedule, active = conn.execute(sa.text(
                "SELECT cron_expr, activo FROM ops_jobs "
                "WHERE clave='admin_backup'")).one()
        assert schedule == "0 2 * * *"
        assert active is False
    finally:
        database.apply_schema()


@pytest.mark.parametrize("version", (16, 17, 18, 19))
def test_migraciones_intermedias_completan_version_actual(version, motor_admin, monkeypatch):
    from app import database

    monkeypatch.setattr(database, "engine", motor_admin)
    with motor_admin.begin() as conn:
        _simular_esquema_anterior_a_v21(conn)
        conn.execute(sa.text(
            "DELETE FROM app_schema_migrations WHERE version > :version"),
            {"version": version})
    try:
        assert database.schema_version() == version
        assert database.apply_schema() == SCHEMA_VERSION
        assert database.apply_schema() == SCHEMA_VERSION
    finally:
        database.apply_schema()


def test_rls_habilitado_y_forzado(motor_admin):
    """Chequeo 1 de 05_verificacion: toda tabla con company_id tiene RLS.

    Se exige además FORCE: sin él, el dueño de la tabla (y por tanto cualquier
    migración o job que se conecte con ese rol) saltaría las políticas.
    """
    with motor_admin.connect() as conn:
        filas = conn.execute(sa.text("""
            SELECT c.relname, c.relrowsecurity, c.relforcerowsecurity
            FROM pg_class c
            JOIN pg_namespace n ON n.oid = c.relnamespace
            JOIN information_schema.columns col
              ON col.table_name = c.relname
             AND col.table_schema = 'public'
             AND col.column_name = 'company_id'
            WHERE n.nspname = 'public' AND c.relkind = 'r'
        """)).all()

    assert filas, "ninguna tabla con company_id: el esquema no se aplicó"
    sin_rls = [f.relname for f in filas if not f.relrowsecurity]
    assert sin_rls == []

    # bitacora_cambios queda sin FORCE por diseño (§4 de 04_rls.sql): los
    # triggers que la escriben corren como dueño de la tabla.
    sin_force = [f.relname for f in filas
                 if not f.relforcerowsecurity and f.relname != "bitacora_cambios"]
    assert sin_force == []


def test_foreign_keys_con_indice(motor_admin):
    """Chequeo 2 de 05_verificacion: ninguna FK sin índice de soporte."""
    with motor_admin.connect() as conn:
        filas = conn.execute(sa.text("""
            SELECT conrelid::regclass::text AS tabla, conname
            FROM pg_constraint pc
            WHERE contype = 'f'
              AND connamespace = 'public'::regnamespace
              AND NOT EXISTS (
                SELECT 1 FROM pg_index i
                WHERE i.indrelid = pc.conrelid
                  AND (i.indkey::int2[])[0:cardinality(pc.conkey)-1] @> pc.conkey::int2[]
              )
        """)).all()
    assert [(f.tabla, f.conname) for f in filas] == []


def test_constraints_validadas(motor_admin):
    """Chequeo 3: no quedan constraints NOT VALID pendientes."""
    with motor_admin.connect() as conn:
        filas = conn.execute(sa.text(
            "SELECT conrelid::regclass::text, conname FROM pg_constraint "
            "WHERE connamespace='public'::regnamespace AND NOT convalidated"
        )).all()
    assert [tuple(f) for f in filas] == []


def test_indices_validos(motor_admin):
    """Chequeo 13: ningún índice quedó inválido tras la migración."""
    with motor_admin.connect() as conn:
        filas = conn.execute(sa.text(
            "SELECT indexrelid::regclass::text FROM pg_index WHERE NOT indisvalid"
        )).all()
    assert [f[0] for f in filas] == []


def test_jwe_no_legible_fuera_del_worker(motor_admin):
    """Chequeo 17: solo acredittia_worker puede leer el JWE de la credencial.

    El resto de roles con LOGIN —en particular el de la API— tiene el SELECT
    revocado sobre `credencial_jwe`. Es la garantía de que un bug en un router
    no puede devolver el secreto ni siquiera por accidente.
    """
    with motor_admin.connect() as conn:
        roles = conn.execute(sa.text(
            "SELECT rolname FROM pg_roles "
            "WHERE rolcanlogin AND NOT rolsuper AND rolname NOT LIKE 'pg\\_%'"
        )).scalars().all()
        con_acceso = [
            r for r in roles
            if conn.execute(sa.text(
                "SELECT has_column_privilege(:r, 'plataforma_credenciales',"
                " 'credencial_jwe', 'SELECT')"), {"r": r}).scalar()
        ]
    assert "acredittia_worker" in roles
    assert con_acceso == ["acredittia_worker"], con_acceso

    # La API sí debe poder leer las columnas no secretas y escribir el JWE.
    with motor_admin.connect() as conn:
        assert conn.execute(sa.text(
            "SELECT has_column_privilege('acredittia_app',"
            " 'plataforma_credenciales', 'usuario', 'SELECT')")).scalar()
        assert conn.execute(sa.text(
            "SELECT has_column_privilege('acredittia_app',"
            " 'plataforma_credenciales', 'credencial_jwe', 'INSERT')")).scalar()


def test_api_conecta_sin_bypass_de_rls(motor_admin, esquema):
    """La suite prueba RLS de verdad: el rol de la API no puede saltarlo."""
    from app.database import engine
    with engine.connect() as conn:
        usuario = conn.execute(sa.text("SELECT current_user")).scalar()
        bypass = conn.execute(sa.text(
            "SELECT rolbypassrls FROM pg_roles WHERE rolname = current_user")).scalar()
    assert usuario == "acredittia_app"
    assert bypass is False


def test_tablas_append_only_rechazan_update(app_cliente, motor_admin, empresa_a):
    """Chequeo estructural: `actividad` y `bitacora_cambios` son inmutables."""
    with motor_admin.connect() as conn:
        for tabla in ("actividad", "bitacora_cambios",
                      "plataforma_credencial_versiones", "cumplimiento_snapshots"):
            disparadores = conn.execute(sa.text("""
                SELECT t.tgname FROM pg_trigger t
                JOIN pg_class c ON c.oid = t.tgrelid
                WHERE c.relname = :t AND NOT t.tgisinternal
            """), {"t": tabla}).scalars().all()
            assert any("inmutable" in d for d in disparadores), (tabla, disparadores)
