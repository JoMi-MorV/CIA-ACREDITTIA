import uuid

from sqlalchemy import text

from app.database import worker_session
from app.models import Company, User
from tests.conftest import API


def test_admin_identifica_cuentas_por_correo(app_cliente, admin, empresa_a):
    for cuenta in (admin, empresa_a):
        respuesta = app_cliente.get(
            f"{API}/admin/users", headers=admin["headers"],
            params={"search": cuenta["email"]})
        assert respuesta.status_code == 200, respuesta.text
        usuarios = respuesta.json()["items"]
        assert len(usuarios) == 1
        assert usuarios[0]["id"] == cuenta["user_id"]
        assert usuarios[0]["email"] == cuenta["email"]
        assert "password_hash" not in usuarios[0]
        assert "auth_version" not in usuarios[0]


def test_identidad_administrativa_restringida(app_cliente, empresa_a):
    ruta = f"{API}/admin/users"
    assert app_cliente.get(ruta, headers=empresa_a["headers"]).status_code == 403
    assert app_cliente.get(ruta).status_code == 401


def test_listado_usuarios_paginado(app_cliente, admin, empresa_a, empresa_b):
    ruta = f"{API}/admin/users"
    pagina_1 = app_cliente.get(
        ruta, headers=admin["headers"], params={"page": 1, "page_size": 1})
    pagina_2 = app_cliente.get(
        ruta, headers=admin["headers"], params={"page": 2, "page_size": 1})

    assert pagina_1.status_code == pagina_2.status_code == 200
    primera, segunda = pagina_1.json(), pagina_2.json()
    assert primera["total"] == segunda["total"] >= 3
    assert primera["total_pages"] == segunda["total_pages"] == primera["total"]
    assert primera["page"] == 1 and segunda["page"] == 2
    assert len(primera["items"]) == len(segunda["items"]) == 1
    assert primera["items"][0]["id"] != segunda["items"][0]["id"]


def test_listado_usuarios_pagina_todas_las_cuentas_de_prueba(
        app_cliente, admin, empresa_a):
    prefijo = "rfusu-pagination-"
    with worker_session(is_admin=True) as db:
        usuarios = [
            User(
                email=f"{prefijo}{indice}@test.local",
                password_hash="hash-de-prueba",
                role="company",
                company_id=uuid.UUID(empresa_a["company_id"]),
                nombre=f"Cuenta paginada {indice}",
                activo=True,
                status="approved",
            )
            for indice in range(10)
        ]
        db.add_all(usuarios)
        db.flush()
        ids_esperados = {str(usuario.id) for usuario in usuarios}
        db.commit()

    ids_recibidos = []
    pagina = 1
    while True:
        respuesta = app_cliente.get(
            f"{API}/admin/users",
            headers=admin["headers"],
            params={
                "page": pagina,
                "page_size": 3,
                "search": prefijo,
            },
        )
        assert respuesta.status_code == 200, respuesta.text
        datos = respuesta.json()
        assert datos["total"] == 10
        assert datos["total_pages"] == 4
        ids_recibidos.extend(item["id"] for item in datos["items"])
        if pagina == datos["total_pages"]:
            break
        pagina += 1

    assert len(ids_recibidos) == 10
    assert set(ids_recibidos) == ids_esperados


def test_listado_usuarios_ordenamiento_por_columnas_y_paginacion(
        app_cliente, admin, empresa_a, empresa_b):
    ruta = f"{API}/admin/users"

    for sort in ("nombre", "role", "empresa", "plan", "contrato",
                 "last_login_at", "activo"):
        respuesta = app_cliente.get(
            ruta, headers=admin["headers"],
            params={"page": 1, "page_size": 1, "sort": sort})
        assert respuesta.status_code == 200, respuesta.text

    def roles_en_orden(sort):
        primera = app_cliente.get(
            ruta, headers=admin["headers"],
            params={"page": 1, "page_size": 1, "sort": sort})
        assert primera.status_code == 200, primera.text
        datos = primera.json()
        roles = [datos["items"][0]["role"]]
        for pagina in range(2, datos["total_pages"] + 1):
            respuesta = app_cliente.get(
                ruta, headers=admin["headers"],
                params={"page": pagina, "page_size": 1, "sort": sort})
            assert respuesta.status_code == 200, respuesta.text
            roles.append(respuesta.json()["items"][0]["role"])
        return roles

    ascendente = roles_en_orden("role")
    descendente = roles_en_orden("-role")
    assert ascendente == sorted(ascendente)
    assert descendente == sorted(descendente, reverse=True)


def test_admin_users_muestra_plan_de_la_empresa(
        app_cliente, admin, empresa_a, motor_admin):
    with motor_admin.connect() as c:
        plan_id = c.execute(
            text(
                "INSERT INTO planes (nombre, precio, moneda, periodo) "
                "VALUES ('Plan de prueba', 8, 'UF', 'mensual') "
                "RETURNING id"
            )
        ).scalar_one()
        c.execute(
            text(
                "INSERT INTO suscripciones (company_id, plan_id, estado) "
                "VALUES (:company_id, :plan_id, 'trial')"
            ),
            {"company_id": empresa_a["company_id"], "plan_id": plan_id},
        )
        c.commit()

    respuesta = app_cliente.get(
        f"{API}/admin/users", headers=admin["headers"],
        params={"search": empresa_a["email"]})
    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["items"][0]["plan"] == "Plan de prueba"


def test_cambio_de_alcance_exige_motivo(app_cliente, admin, empresa_a,
                                         contrato_a):
    respuesta = app_cliente.patch(
        f"{API}/admin/users/{empresa_a['user_id']}",
        headers=admin["headers"],
        json={
            "role": "contract_admin",
            "company_id": empresa_a["company_id"],
            "contrato_id": contrato_a["id"],
        },
    )
    assert respuesta.status_code == 400
    assert respuesta.json()["error"]["code"] == "MOTIVO_REQUERIDO"

    listado = app_cliente.get(
        f"{API}/admin/users", headers=admin["headers"],
        params={"search": empresa_a["email"]})
    assert listado.json()["items"][0]["role"] == "company"


def test_cambio_de_alcance_guarda_motivo_y_valores_en_auditoria(
        app_cliente, admin, empresa_a, empresa_b, contrato_b):
    motivo = "Cambio aprobado por reasignación de cuenta"
    respuesta = app_cliente.patch(
        f"{API}/admin/users/{empresa_a['user_id']}",
        headers=admin["headers"],
        json={
            "role": "contract_admin",
            "company_id": empresa_b["company_id"],
            "contrato_id": contrato_b["id"],
            "motivo": motivo,
        },
    )
    assert respuesta.status_code == 200, respuesta.text
    assert respuesta.json()["role"] == "contract_admin"
    assert respuesta.json()["company_id"] == empresa_b["company_id"]
    assert respuesta.json()["contrato_id"] == contrato_b["id"]
    sesion_anterior = app_cliente.get(
        f"{API}/auth/me", headers=empresa_a["headers"])
    assert sesion_anterior.status_code == 401, sesion_anterior.text

    audit = app_cliente.get(
        f"{API}/admin/users/audit", headers=admin["headers"],
        params={"page_size": 25})
    assert audit.status_code == 200, audit.text
    entry = next(item for item in audit.json()["items"]
                 if item["usuario_id"] == empresa_a["user_id"])
    assert entry["motivo"] == motivo
    assert entry["cambios"]["role"] == {
        "antes": "company", "despues": "contract_admin"}
    assert entry["cambios"]["company_id"] == {
        "antes": empresa_a["company_id"], "despues": empresa_b["company_id"]}
    assert entry["cambios"]["contrato_id"] == {
        "antes": None, "despues": contrato_b["id"]}


def test_transferencia_directa_no_hereda_contrato_de_origen(
        app_cliente, admin, empresa_a, empresa_b, contrato_a):
    usuario_id = empresa_a["user_id"]
    cambio_a_contrato = app_cliente.patch(
        f"{API}/admin/users/{usuario_id}",
        headers=admin["headers"],
        json={
            "role": "contract_admin",
            "company_id": empresa_a["company_id"],
            "contrato_id": contrato_a["id"],
            "motivo": "Asignación temporal al contrato de origen",
        },
    )
    assert cambio_a_contrato.status_code == 200, cambio_a_contrato.text

    transferencia = app_cliente.patch(
        f"{API}/admin/users/{usuario_id}",
        headers=admin["headers"],
        json={
            "role": "company",
            "company_id": empresa_b["company_id"],
            "contrato_id": None,
            "motivo": "Transferencia aprobada a otra empresa",
        },
    )
    assert transferencia.status_code == 200, transferencia.text
    assert transferencia.json()["company_id"] == empresa_b["company_id"]
    assert transferencia.json()["role"] == "company"
    assert transferencia.json()["contrato_id"] is None


def test_transferencia_directa_exige_empresa_destino_aprobada(
        app_cliente, admin, empresa_a, empresa_b):
    with worker_session(is_admin=True) as db:
        destino = db.get(Company, uuid.UUID(empresa_b["company_id"]))
        assert destino is not None
        destino.status = "pending"
        db.commit()

    respuesta = app_cliente.patch(
        f"{API}/admin/users/{empresa_a['user_id']}",
        headers=admin["headers"],
        json={
            "role": "company",
            "company_id": empresa_b["company_id"],
            "contrato_id": None,
            "motivo": "Transferencia aprobada a otra empresa",
        },
    )
    assert respuesta.status_code == 400
    assert respuesta.json()["error"]["code"] == "EMPRESA_DESTINO_NO_APROBADA"

    usuario = app_cliente.get(
        f"{API}/admin/users",
        headers=admin["headers"],
        params={"search": empresa_a["email"]},
    ).json()["items"][0]
    assert usuario["company_id"] == empresa_a["company_id"]
