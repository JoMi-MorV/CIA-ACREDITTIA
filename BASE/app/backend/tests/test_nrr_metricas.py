from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
import uuid

from sqlalchemy import text

from tests.conftest import API


def _plan(motor_admin, nombre: str, precio: int) -> str:
    with motor_admin.begin() as conn:
        return str(conn.execute(text(
            "INSERT INTO planes (nombre, precio, moneda, periodo, activo) "
            "VALUES (:nombre, :precio, 'CLP', 'mensual', true) RETURNING id"),
            {"nombre": f"{nombre} {uuid.uuid4().hex[:8]}",
             "precio": precio}).scalar_one())


def _suscripcion(motor_admin, company_id: str, plan_id: str) -> str:
    creada = datetime.now(timezone.utc) - timedelta(days=90)
    with motor_admin.begin() as conn:
        return str(conn.execute(text(
            "INSERT INTO suscripciones "
            "(company_id, plan_id, estado, created_at, updated_at) "
            "VALUES (:company_id, :plan_id, 'activa', :creada, :creada) "
            "RETURNING id"),
            {"company_id": company_id, "plan_id": plan_id,
             "creada": creada}).scalar_one())


def _evento_apertura(motor_admin, suscripcion_id: str, company_id: str,
                     plan_id: str, precio: int, source_key: str,
                     ocurrido_at: datetime) -> None:
    with motor_admin.begin() as conn:
        conn.execute(text(
            "INSERT INTO suscripcion_eventos "
            "(suscripcion_id, company_id, plan_id, estado, "
            "precio_contratado, moneda_contratada, periodo_contratado, "
            "evento, origen, source_key, ocurrido_at) "
            "VALUES (:suscripcion_id, :company_id, :plan_id, 'activa', "
            ":precio, 'CLP', 'mensual', 'baseline', 'seed_demo', "
            ":source_key, :ocurrido_at)"),
            {"suscripcion_id": suscripcion_id, "company_id": company_id,
             "plan_id": plan_id, "precio": precio,
             "source_key": source_key, "ocurrido_at": ocurrido_at})


def test_nrr_cohorte_usa_precios_contratados_y_cancelacion_inmediata(
        app_cliente, admin, motor_admin, empresa_a, empresa_b):
    mes = date.today().replace(day=1)
    inicio_historial = datetime.combine(
        mes, datetime.min.time(), timezone.utc) - timedelta(days=1)
    plan_basico = _plan(motor_admin, "Plan Base NRR", 100_000)
    plan_pro = _plan(motor_admin, "Plan Pro NRR", 150_000)
    plan_cliente_cancelado = _plan(motor_admin, "Plan Cancelado NRR", 200_000)
    suscripcion_a = _suscripcion(
        motor_admin, empresa_a["company_id"], plan_basico)
    suscripcion_b = _suscripcion(
        motor_admin, empresa_b["company_id"], plan_cliente_cancelado)

    _evento_apertura(
        motor_admin, suscripcion_a, empresa_a["company_id"], plan_basico,
        100_000, f"nrr-opening-a-{uuid.uuid4()}", inicio_historial)
    _evento_apertura(
        motor_admin, suscripcion_b, empresa_b["company_id"],
        plan_cliente_cancelado, 200_000,
        f"nrr-opening-b-{uuid.uuid4()}", inicio_historial)

    with motor_admin.begin() as conn:
        conn.execute(text(
            "UPDATE ops_ajustes_negocio SET "
            "historial_suscripciones_desde = :mes WHERE id = true"),
            {"mes": mes})
        conn.execute(text(
            "UPDATE planes SET precio = 900000 WHERE id = :plan_id"),
            {"plan_id": plan_basico})
        precio_guardado = conn.execute(text(
            "SELECT precio_contratado FROM suscripciones WHERE id = :id"),
            {"id": suscripcion_a}).scalar_one()

    assert float(precio_guardado) == 100_000
    suscripcion_out = app_cliente.get(
        f"{API}/suscripcion", headers=empresa_a["headers"])
    assert suscripcion_out.status_code == 200, suscripcion_out.text
    assert suscripcion_out.json()["plan"]["precio"] == 100_000
    assert suscripcion_out.json()["plan"]["moneda"] == "CLP"
    detalle = app_cliente.get(
        f"{API}/admin/clientes/{empresa_a['company_id']}",
        headers=admin["headers"])
    assert detalle.status_code == 200, detalle.text
    assert detalle.json()["suscripcion"]["mrr_clp"] == 100_000

    with motor_admin.begin() as conn:
        conn.execute(text(
            "UPDATE suscripciones SET plan_id = :plan_id, updated_at = now() "
            "WHERE id = :id"),
            {"plan_id": plan_pro, "id": suscripcion_a})
        conn.execute(text(
            "UPDATE suscripciones SET estado = 'cancelada', updated_at = now() "
            "WHERE id = :id"),
            {"id": suscripcion_b})

    respuesta = app_cliente.get(
        f"{API}/admin/ops/indicadores/resumen?mes={mes:%Y-%m}",
        headers=admin["headers"])
    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["nrr_pct"] == 50.0
    suscripcion_out = app_cliente.get(
        f"{API}/suscripcion", headers=empresa_a["headers"])
    assert suscripcion_out.status_code == 200, suscripcion_out.text
    assert suscripcion_out.json()["plan"]["precio"] == 150_000


def test_nrr_no_reconstruye_meses_anteriores_a_la_migracion(
        motor_admin, empresa_a):
    mes_anterior = (date.today().replace(day=1) - timedelta(days=1)).replace(day=1)
    with motor_admin.connect() as conn:
        nrr = conn.execute(text(
            "SELECT nrr_pct FROM ops_nrr_metricas(:mes, 39000)"),
            {"mes": mes_anterior}).scalar_one()
    assert nrr is None
