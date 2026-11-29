# Consola Interna de Administración — código backend

### Suite backend completa — 29-11-2026

Tras corregir las 20 fallas iniciales y validar el grupo focalizadamente
(20/20), `python -m pytest -q` desde `BASE/app/backend` pasó **565/565**, sin
fallos y con código de salida 0. Finalizó aproximadamente a las **16:00 hora
local**, tras **8923,53 s (2 h 28 min 43 s)**; se registró 1 warning no
bloqueante de compatibilidad/deprecación entre Starlette y httpx. Se usó
PostgreSQL temporal; el fixture sustituye `citext` y neutraliza `pg_trgm`.
No constituye certificación productiva. Evidencia detallada en
[Validación actual](documentacion/VALIDACION_ACTUAL.md).

### Suite backend completa — 19-11-2026

Registro histórico: `python -m pytest -q` desde `BASE/app/backend` pasó
**526 pruebas, 0 fallidas y 1 warning** no bloqueante de Starlette/httpx en
1200.50 s. La corrida posterior del 29-11 se registra arriba.

### Contexto del corte del 03-11-2026

Cinco regresiones focalizadas de
salud operacional pasaron en ejecución aislada (API inaccesible con workers
activos, heartbeat vencido/recuperación, umbral p95, Redis caído, worker ausente
y profundidad de cola). La suite completa no se ejecutó en este corte: su
`conftest` requiere Docker dentro del contenedor. El resultado histórico del
14-10-2026 fue **399 pruebas aprobadas, 0 fallidas**, con un warning de
compatibilidad `starlette.testclient` + `httpx`. La pila local permanece
detenida; el estado y los límites detallados están en
`documentacion/VALIDACION_ACTUAL.md`.

Esta guía conserva la documentación de la **Especificación de API — Consola Interna v1.0** y la implementación heredada (`Acredittia_Especificacion_API_Consola_Interna.docx`), pero no debe interpretarse como un estado de producción certificado. La evidencia actual y el SRS mantienen como bloqueo P0 la revisión legal/contractual de DEC-08, los permisos granulares y la auditoría con datos sensibles.

El módulo operativo sigue siendo una base funcional relevante, pero el estado real del proyecto se encuentra en la documentación principal del repositorio: [README.md](README.md), [documentacion/SRS.md](documentacion/SRS.md), [documentacion/GAP_ANALYSIS.md](documentacion/GAP_ANALYSIS.md) y [documentacion/VALIDACION_ACTUAL.md](documentacion/VALIDACION_ACTUAL.md).

## Mapa de archivos

| Archivo | Destino en el repo | Contenido |
|---|---|---|
| `modelo_datos/07_consola_interna.sql` | `modelo_datos/` | ENUMs, `companies.industria`, tablas `ops_*` y `metricas_mensuales*`, índices, triggers, RLS solo-admin, seeds de componentes y jobs |
| `modelo_datos/08_funciones_consola.sql` | `modelo_datos/` | Procedimientos almacenados: `ops_estado_cuenta`, `ops_usuarios_por_empresa`, `ops_precio_a_mrr_clp`, `ops_mrr_actual`, `ops_calc_metricas`, `ops_calc_metricas_plan`, `ops_snapshot_metricas`, `ops_upsert_disponibilidad`, `ops_podar_telemetria` |
| `app/models_ops.py` | `app/backend/app/` | ORM de las tablas nuevas sobre el mismo `Base`; añade `Company.industria` sin tocar `models.py` |
| `app/config_ops.py` | `app/backend/app/` | Settings `OPS_*` (valor UF, CAC, margen, umbrales del detector) |
| `app/services/ops.py` | `app/backend/app/services/` | Heartbeats (Redis/in-proc), detector de incidentes, ciclo de vida de runs, decorador `@con_run`, auditoría |
| `app/services/ops_probes.py` | `app/backend/app/services/` | Sondas de DB, API, Redis/Celery, Storage, IA e integraciones; sin sondeos externos facturables. Azure Blob queda explícitamente no verificado hasta contar con telemetría de operaciones reales |
| `app/routers/admin_ops.py` | `app/backend/app/routers/` | Los 20 endpoints (§5, §6, §7) |
| `worker/ops_tasks.py` | `app/backend/worker/` | Runners de los jobs, entrada `ops_ejecutar_run` para la cola y `registrar_ops(celery)` con el beat |
| `tests/test_admin.py` | `app/backend/tests/` | Suite pytest con el patrón del repo (pgserver + esquema real) |

## Instalación (6 ediciones pequeñas en archivos existentes)

1. **Copiar** los archivos según la tabla anterior.

2. **`app/main.py`** — montar el router:

   ```python
   from .routers import admin_ops                       # junto a los demás imports
   from worker import ops_tasks as _ops_tasks           # registra tareas también en inproc
   app.include_router(admin_ops.router, prefix=API)     # sección "Autenticación y administración"
   ```

3. **`app/database.py`** — registrar las migraciones vigentes y exigir la versión actual:

   ```python
   SCHEMA_SCRIPTS = [..., "21_baja_invitaciones_pendientes.sql",
                     "22_normalizar_tipo_token_password.sql",
                     "23_respaldo_diario_rpo24h.sql",
                     "24_solicitudes_estado_cuenta.sql",
                     "25_empresa_rechazada_borrado_auditable.sql",
                     "26_historial_suscripciones_nrr.sql"]
   SCHEMA_VERSION = 26
   ```

   El esquema vigente es la versión 26. `apply_schema()` aplica únicamente las
   migraciones pendientes y el migrador externo conserva el DDL fuera del
   arranque de la API. No actualizar solo el número esperado: deben existir
   todos los scripts desde el estado anterior compatible.

4. **`.env` / config** — `SCHEMA_VERSION_ESPERADA=26` y, cuando existan,
   los settings financieros: `OPS_VALOR_UF`, `OPS_CAC_CLP`,
   `OPS_MARGEN_BRUTO_PCT`, `OPS_OBJETIVO_CHURN_PCT` (defaults en
   `config_ops.py`; con `OPS_CAC_CLP=0` el endpoint devuelve `ltv_cac: null`
   en lugar de inventarlo).

5. **`worker/celery_app.py`** — al final:

   ```python
   from worker.ops_tasks import registrar_ops
   registrar_ops(celery)
   ```

   Con `QUEUE_BACKEND=inproc` no hace falta nada: la ejecución manual desde la
   consola ya funciona (la entrada `ops_ejecutar_run` se registra en `TAREAS`
   al importar explícitamente `worker.ops_tasks` en `main.py` en el paso 2;
   si se quiere el heartbeat periódico en desarrollo, añadir un job
   de APScheduler en `main.py` que llame `ops.disparar_por_cron("ops_heartbeat")`).

6. **`tests/conftest.py`** — para la suite:

   ```python
   SCRIPTS = [..., "06_migracion_v11.sql",
              "07_consola_interna.sql", "08_funciones_consola.sql",
              "09_indices_consola.sql"]
   CATALOGOS = {..., "ops_componentes", "ops_jobs", "app_schema_migrations"}
   ```

7. **`requirements.txt`** (opcional, recomendado): `croniter>=2.0` — calcula
   `proxima_ejecucion_at` en `GET /procesos`. Sin la librería el campo llega
   `null`; nada más se degrada.

## Decisiones que conviene conocer

* **La agregación vive en PostgreSQL.** Usuarios activos por empresa, estado
  de cuenta, MRR y snapshots son funciones PL/pgSQL (08). La API las llama con
  `text()`, filtra y serializa. Cambiar una definición de negocio (p. ej. qué
  es "factura vencida") es tocar una función, no desplegar la API.
* **El estado en tiempo real no toca PostgreSQL.** Los latidos van a Redis
  (TTL 5 min, historia de 24 h) o a un diccionario en proceso en desarrollo;
  a la BD solo llega el consolidado diario. Monitor sin latido fresco =
  componente `caido` (peor caso, nunca "último feliz").
* **Ejecutar ≠ pausar.** La pausa (`PATCH /procesos/{clave}`) solo detiene el
  cron; la ejecución manual de un job pausado está permitida a propósito. El
  tick de cron (`disparar_por_cron`) se salta jobs pausados y corridas
  solapadas.
* **Expansión/contracción de MRR = 0 por ahora.** Exigen historial de cambios
  de plan (`suscripcion_eventos`, decisión de producto pendiente); el NRR
  degenera en `(prev + perdido) / prev` y así está comentado en la función.
* **Auditoría cross-tenant.** Las acciones de la consola escriben en
  `actividad` con `modulo='ops'` y `company_id NULL` (07 relaja el NOT NULL);
  las políticas RLS por tenant dejan esas filas invisibles para las empresas.
* **Meses cerrados son inmutables.** `ops_snapshot_metricas` rechaza recalcular
  un mes `cerrado=true` salvo `p_forzar` — que solo llega vía ejecución manual
  del job `metricas_snapshot` con `params={"mes": "YYYY-MM", "forzar": true}`,
  y por tanto queda auditada con actor.

## Ejecutar la suite

```bash
cd app/backend
pytest tests/test_admin.py -q
```

## Endpoints implementados (traza contra la especificación)

§5: `GET usuarios/resumen · usuarios/por-plan · usuarios/por-industria ·
usuarios/actividad-mensual · clientes · clientes/{id}` —
§6: `GET sistemas/estado · sistemas/{comp}/disponibilidad · procesos ·
procesos/{clave}/ejecuciones` · `POST procesos/{clave}/ejecutar` ·
`PATCH procesos/{clave}` · `GET/POST incidentes` · `PATCH incidentes/{id}` —
§7: `GET indicadores/resumen · indicadores/mrr · indicadores/clientes-flujo ·
indicadores/churn · indicadores/por-plan`.
