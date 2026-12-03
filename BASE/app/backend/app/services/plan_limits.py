"""Validaciones de capacidad operacional según los límites del plan vigente."""
from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..deps import err
from ..models import Company, Plan, Suscripcion


_RECURSOS = {
    "usuarios": ("usuarios activos", "LIMITE_USUARIOS_ALCANZADO"),
    "faenas": ("faenas activas", "LIMITE_FAENAS_ALCANZADO"),
}


def bloquear_cuenta(db: Session, company_id: uuid.UUID) -> None:
    """Serializa cambios de capacidad de la misma cuenta."""
    encontrada = db.scalar(
        select(Company.id).where(Company.id == company_id).with_for_update()
    )
    if encontrada is None:
        raise err(404, "NO_ENCONTRADO", "La cuenta de la empresa no existe")


def validar_limite_plan(db: Session, company_id: uuid.UUID, recurso: str,
                        uso_actual: int) -> None:
    """Rechaza nuevas asociaciones que excedan el límite configurado.

    Si no hay suscripción o el límite del recurso no está definido, se mantiene
    el comportamiento sin tope para cuentas existentes sin configuración.
    """
    if recurso not in _RECURSOS:
        raise ValueError(f"Recurso sin límite de plan definido: {recurso}")

    limites = db.scalar(
        select(Plan.limites)
        .join(Suscripcion, Suscripcion.plan_id == Plan.id)
        .where(Suscripcion.company_id == company_id)
    )
    if limites is None:
        return
    if not isinstance(limites, dict):
        raise err(500, "LIMITE_PLAN_INVALIDO",
                  "La configuración de límites del plan no es válida")

    limite = limites.get(recurso)
    if limite is None:
        return
    if isinstance(limite, bool) or not isinstance(limite, int) or limite < 1:
        raise err(500, "LIMITE_PLAN_INVALIDO",
                  f"El límite de {recurso} del plan debe ser un entero positivo")

    etiqueta, codigo = _RECURSOS[recurso]
    if uso_actual >= limite:
        raise err(
            409, codigo,
            f"El plan permite hasta {limite} {etiqueta}; "
            f"la cuenta ya utiliza {uso_actual}.",
        )
