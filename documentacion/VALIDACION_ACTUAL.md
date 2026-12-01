# Validación funcional — actualizado al 1 de diciembre de 2026

## Límites operacionales por plan — 1 de diciembre de 2026

La lógica quedó implementada en la API y revisada manualmente:

- Usuarios: el límite se aplica a los usuarios activos asociados a la empresa,
  incluido el usuario inicial y las invitaciones pendientes. Desactivar un
  usuario libera cupo; reactivarlo vuelve a comprobarlo.
- Faenas: se cuentan faenas distintas asociadas a contratos con
  `ciclo_estado='activo'`. Crear otro contrato en una faena ya asociada no
  consume otro cupo; desactivar el último contrato de esa faena lo libera y
  restaurar un contrato vuelve a validar el límite.
- Si la capacidad está agotada, la API rechaza la asociación con HTTP 409.
  Las altas del mismo tenant se serializan para evitar sobrepasar el límite
  por solicitudes concurrentes. Si la empresa no tiene suscripción o el plan
  no define ese límite, no se aplica un tope para ese recurso.

**Estado de pruebas automatizadas: pendiente.** Las pruebas de integración
focalizadas que se habían añadido se retiraron a petición del usuario porque
la ejecución quedaba bloqueada. La revisión manual confirma que las rutas de
alta y reactivación consultan el plan y aplican el conteo descrito, pero no
sustituye una futura ejecución automatizada estable ni certifica producción.

## Análisis estático local SonarQube — 30 de noviembre de 2026

Se analizó el backend, frontend y modelo de datos con SonarQube Community
Build 26.10.0.133078 y SonarScanner CLI 8.3.1.16491. El análisis indexó
179 archivos; no ejecutó pruebas ni la suite backend completa. Sonar mostró
0,0% de cobertura porque no se importó un reporte, por lo que la cobertura
real queda **sin medir**. El inventario registró 36 issues: 19 bugs, 8
vulnerabilidades potenciales y 9 code smells. El Quality Gate aparece `OK`
sin condiciones configuradas, así que no representa una aprobación de los
objetivos del proyecto. El informe detallado y la lista íntegra de hallazgos
están en [SONARQUBE_ANALISIS_LOCAL_2026-11-30.md](SONARQUBE_ANALISIS_LOCAL_2026-11-30.md).

## Suite backend completa — 29 de noviembre de 2026

Después de corregir las 20 pruebas que fallaron en la ejecución inicial del
29-11 y de validar ese grupo focalizadamente (20/20), se repitió la suite
completa desde `BASE/app/backend`:

```powershell
python -m pytest -q
```

Resultado final de pytest: **565 aprobadas, 0 fallidas**, **1 warning** de
compatibilidad/deprecación entre Starlette (`starlette.testclient`) y `httpx`;
duración **8923,53 s (2 h 28 min 43 s)**. El proceso terminó con código de
salida 0 aproximadamente a las **16:00 hora local** del 29-11-2026.
El proceso reportó un marcador de avance por prueba (`TEST_PROGRESS: n/565`)
tras finalizar cada caso.

La suite usó un PostgreSQL temporal en Docker (`acredittia-pgserver-666350979620`),
separado de la base del Compose de desarrollo. El fixture sustituye `citext`
y neutraliza `pg_trgm`, por lo que la ejecución no certifica el comportamiento
de esas extensiones reales ni un entorno productivo. Un monitor limitado a
esta base temporal liberó transacciones `idle in transaction` que bloqueaban
`TRUNCATE`; no se alteraron las bases ni los contenedores de desarrollo.

Tras la ejecución, el PostgreSQL temporal se detuvo. Los seis contenedores del
Compose de desarrollo siguieron levantados; API y PostgreSQL estaban saludables.
Esta regresión completa no sustituye pruebas de aceptación integral, extensiones
reales, preparación productiva ni los restantes criterios de RNF-VAL-01.

## RF-CLI-01 — cierre funcional local/ngrok — 29 de noviembre de 2026

RF-CLI-01 queda **IV/100% dentro del alcance funcional local/ngrok acordado
por el usuario**. Comprende registro sujeto a aprobación, login, recuperación
de contraseña, perfil y cambio seguro del correo de acceso. El cierre acepta
el comportamiento implementado y no exige cambios adicionales de código ni
pruebas de entregabilidad en producción.

La evidencia automatizada ya documentada incluye:

- `tests/test_auth.py tests/test_config_seguridad.py -k "forgot or reset or recuperacion_no_expone_token"`:
  **11 aprobadas, 69 excluidas, 0 fallidas**; cubre opacidad de la respuesta,
  emisión/invalidación/consumo de tokens, política de contraseña y revocación
  de sesiones. La ejecución no envió correos reales.
- `tests/test_auth.py` y `tests/test_esquema.py`: **56 aprobadas** en PostgreSQL
  temporal para el cambio seguro de correo y su esquema; el build frontend
  generó la ruta `/confirmar-correo`. La entrega/fallo SMTP de ese flujo se
  comprobó mediante dobles.
- El usuario confirmó que autenticación y recuperación funcionaron mediante
  enlaces locales accesibles por ngrok. Es confirmación manual reportada; no
  se reprodujo aquí ni demuestra entregabilidad productiva.

El intento filtrado del 29-11 no concluyó y no se contabiliza como evidencia;
posteriormente, la suite completa del mismo día pasó **565/565** (ver el
resultado detallado al inicio). La aceptación productiva del remitente,
dominio, URL HTTPS y entregabilidad/reputación del correo sigue pendiente como
preparación de despliegue; no bloquea el 100% funcional acordado.

## RNF-UX-01 — línea base funcional al 95% — 28 de noviembre de 2026

Se acota el cierre al **95%**: experiencia funcional del portal y consola en la
línea base común de teclado, etiquetas, foco y estados de interfaz. La
validación responsive visual en teléfonos/tabletas queda pendiente como el 5%
restante, según lo solicitado; no se afirma compatibilidad probada en
dispositivos ni conformidad WCAG.

Para eliminar brechas identificadas en componentes compartidos:

- Los diálogos del portal y de la consola reciben foco al abrirse, confinan la
  navegación Tab/Shift+Tab, cierran con Escape y devuelven el foco al control
  que los abrió.
- Los controles interactivos tienen indicador de foco visible; los enlaces del
  menú del portal conservan nombre accesible aunque el texto visual se oculte,
  y exponen la ruta activa.
- Los errores y avisos del login, y los estados de carga/error/vacío comunes,
  se exponen mediante regiones semánticas para tecnologías de asistencia.
- Los campos del formulario de login usan etiquetas asociadas; los componentes
  `Campo`, `Spinner`, `Vacio` y `Estado` establecen patrones reutilizables para
  formularios y estados.

La revisión de componentes más `npm run build` valida compilación y tipos; no
es una auditoría visual en dispositivos, un recorrido manual exhaustivo de
todas las páginas ni una certificación de accesibilidad. La validación
responsive permanece abierta. En un smoke browser local de `/login`, los
campos Email y Contraseña se localizaron por sus nombres accesibles; Tab y
Shift+Tab recorrieron los controles y el foco de teclado mostró un outline de
2 px en color accent. No se enviaron credenciales. El ciclo de foco de los
modales quedó implementado en el hook compartido y revisado en código, pero no
se ejecutó un recorrido manual autenticado de cada diálogo.

## Datos sintéticos para ver NRR y LTV/CAC en desarrollo — 28 de noviembre de 2026

Se extendió la semilla idempotente con líneas base históricas `seed_demo` para
dos suscripciones demo. La configuración de historial se movió al primer día
del mes actual únicamente cuando su fecha estaba en el futuro; el NRR se obtuvo
del cálculo por cohorte, no de un valor insertado en el snapshot. La prueba
`tests/test_demo_seed.py` comprobó **NRR 110,00%** y LTV/CAC positivo en
PostgreSQL temporal (**1 aprobada**, con un warning no bloqueante de
Starlette/httpx).

En la base local Compose de desarrollo (esquema 26), se reconstruyó y reinició
solo la API. Se configuró por el endpoint ADMIN auditado CAC de **$500.000 CLP**
y margen bruto de **80%**, conservando los demás ajustes. La API respondió
NRR **110,00%**, churn de ingresos **0,28%** y LTV/CAC **365,9×**; `/health`
respondió `ok`. La cohorte usa exclusivamente eventos `seed_demo`; estos
valores y supuestos son sintéticos, no deben interpretarse como métricas reales
ni trasladarse a producción. No se ejecutó la suite backend completa.

## RF-CLI-04 — alcance local con revisión IA simulada — 28 de noviembre de 2026

El usuario acepta cerrar RF-CLI-04 al **100% dentro del alcance local con IA
simulada**. El alcance comprende carga directa a almacenamiento mediante URL
firmada, validación de extensiones PDF/JPG/JPEG/PNG y límite de 20 MB,
confirmación del archivo con verificación de empresa y tamaño almacenado,
descarga firmada con motivo auditado, y revisión asíncrona que publica estado,
hallazgos y aplica cambios/alertas al expediente. El modo `simulada` está
identificado por la sonda de Sistemas. La pantalla del expediente no marca cada
resultado como real o simulado; el usuario acepta expresamente la presentación
actual para este alcance.

La implementación de `SimulatedReviewer` produce resultados demostrativos, no
una evaluación real del contenido. El adaptador Claude no forma parte del
alcance aceptado; no se afirma que esté configurado, integrado o validado. La
configuración de proveedores y almacenamiento para producción, la precisión
de análisis y la aceptación del despliegue productivo siguen fuera de RF-CLI-04.

La última ejecución automatizada documentada para
`tests/test_admin_exports.py` y `tests/test_documentos.py` pasó **46/46** el
18-11-2026, con un warning no bloqueante de Starlette/httpx. En esta revisión
se intentó volver a ejecutar solo `tests/test_documentos.py`, pero el proceso
seguía activo después de más de cuatro minutos y se detuvo sin resultado
concluyente; no se registra como aprobado ni fallido. El cierre de alcance se
basa en la implementación existente, la evidencia anterior y la aceptación
explícita del usuario del comportamiento actual; no equivale a una nueva
regresión ni a validación de IA real.

## RF-SAL-01 — cierre funcional resumido — 28 de noviembre de 2026

Se conservan los criterios iniciales revisables de DEC-04: acreditación bajo
70% con documentos obligatorios evaluables; tres o más documentos requeridos
faltantes/vencidos por contrato; y riesgo de inactividad cuando una empresa
aprobada con al menos una cuenta elegible no registra actividad humana durante
30 días.
El corte menor a 50% de usuarios activos se mantiene como señal descriptiva,
no como criterio formal de riesgo.
Las empresas aprobadas sin usuarios o sin documentos obligatorios evaluables
se identifican por separado y no como sanas ni como riesgo cero.

El resumen de contratos muestra los 25 casos más prioritarios y entrega el
total global exacto; la bandeja presenta las 50 alertas activas más recientes
y su total global exacto. Por decisión aprobada para simplificar el cierre, no
hay paginación ni navegación al resto en este alcance; la interfaz identifica
explícitamente que las filas son una muestra.

Desde `BASE/app/backend`, se ejecutaron en PostgreSQL temporal los cuatro
selectores RF-SAL-01 de `tests/test_ops.py`: empresa sin usuarios, actividad
solo de cuentas elegibles y límite descriptivo de 50% (incluido el caso sin
actividad humana), acreditación bajo/en 70% con datos no evaluables, y totales
con más de 25 contratos/50 alertas. Resultado: **4
aprobadas, 0 fallidas**; se mantuvo un warning no bloqueante de Starlette/httpx.
`npm run build` en `BASE/app/frontend` pasó y verificó tipos. No se ejecutó la
suite backend completa, no se desplegó al servicio ngrok ni se realizó una
migración. El cierre es funcional para el alcance aprobado y no valida
producción; RF-SAL-02 cuenta con una validación focalizada independiente más
adelante, mientras RF-SAL-03 conserva sus pendientes.

## RF-MET-01 — cierre funcional — 28 de noviembre de 2026

La migración v26 conserva eventos con estado, plan y términos comerciales
contratados. El backfill toma el precio, moneda y período actuales del catálogo
como línea base; el historial comienza el primer día del mes siguiente a la migración. No se
reconstruyen cambios anteriores no registrados: el NRR de esos períodos queda
`null`, no cero. Para demostración local, la semilla añade una cohorte separada
con eventos sintéticos y calcula NRR para el mes actual; no atribuye ese
historial a clientes reales. Editar el catálogo no altera contratos vigentes;
un cambio explícito de plan usa los términos actuales del nuevo plan. La
cancelación se refleja desde su solicitud.

Además, se validaron el uso de `America/Santiago` para DAU/WAU, la exclusión de
ADMIN y eventos del sistema, las series completas de 30 días/12 semanas, el
requisito de cuenta aprobada y activa para «usuarios habilitados», los valores
MRR/ARR conocidos para 12,5 UF mensuales y CLP anuales, la fuente/vigencia de
la configuración UF, un snapshot ausente frente a uno explícito en cero y la
distinción entre revisiones IA y documentos únicos. El agrupamiento visual de
`Básico`/`Basico` se probó con entradas sintéticas y conserva los IDs.

Desde `BASE/app/backend`, se ejecutaron en PostgreSQL temporal:

| Selector | Resultado |
|---|---:|
| Regresión focalizada de DAU/WAU, métricas MRR, snapshots y `test_nrr_metricas.py` | 6 aprobadas |
| Normalización MRR mensual UF/anual CLP y regresión de resumen | 2 aprobadas (1 repetida) |
| Total de pruebas focalizadas únicas | 7 aprobadas, 0 fallidas |
| `npm run build` en `BASE/app/frontend` | Aprobado |
| Comprobación runtime del helper de agrupamiento | Aprobada |

Las dos ejecuciones backend mostraron un warning no bloqueante de deprecación
de Starlette/httpx. Los tests NRR comprobaron 50% con valores conocidos, precio
contratado, exclusión de períodos previos sin historial y cancelación desde la
solicitud. `npm run build` compiló y verificó tipos. No se hizo recorrido
manual de navegador; la validación visual se limitó a build y ejecución
sintética del helper, conforme a la preferencia por validación automatizada.
La BD Compose de desarrollo reportó esquema 26 en una consulta de solo lectura;
no se ejecutó ninguna migración durante esta validación. La suite backend
completa sigue diferida por decisión del usuario y no se comprobó el esquema
productivo. RF-MET-01 queda IV/100% dentro del alcance funcional acordado; esto
no acredita preparación para producción.

La validación focalizada del historial v26 registrada el 25-11-2026 también
incluyó:

| Selector | Resultado previo |
|---|---:|
| `tests/test_esquema.py::test_migracion_v26_inicializa_precio_y_baseline_desde_catalogo` | 1 aprobada |
| `tests/test_cambios_plan_admin.py::test_solicitud_de_plan_espera_aprobacion_admin_y_conserva_periodo` | 1 aprobada |
| `tests/test_cambios_plan_admin.py::test_cancelacion_conserva_acceso_hasta_fin_del_periodo` | 1 aprobada |

## RF-USU-01 — paginación con 10 cuentas — 28 de noviembre de 2026

Desde `BASE/app/backend`, se ejecutó:
`python -m pytest tests/test_admin_identidad.py::test_listado_usuarios_pagina_todas_las_cuentas_de_prueba -q`.
Resultado: **1 aprobada, 0 fallidas, 94,73 s** y un warning de deprecación
Starlette/httpx. La prueba crea 10 cuentas, solicita páginas de 3 y recorre las
cuatro páginas, comprobando total, cantidad de páginas e IDs sin omisiones ni
duplicados.

El tiempo incluye la preparación global de la suite: `tests/conftest.py`
arranca PostgreSQL 16 embebido al importar y aplica el esquema/migraciones
antes de las pruebas. Además, la serialización de cada usuario consulta datos
relacionados, por lo que las pruebas de volumen multiplican lecturas. El tiempo
no es una medición aislada del endpoint ni un benchmark. Este alcance no valida
más de 10 cuentas ni carga de producción.

También pasaron, ejecutadas individualmente, `test_transferencia_directa_no_hereda_contrato_de_origen`
(1 aprobada en 93,95 s) y `test_transferencia_directa_exige_empresa_destino_aprobada`
(1 aprobada en 112,51 s). Ambas mostraron el warning no bloqueante Starlette/httpx.
En la segunda, el volcado de `faulthandler` a los 90 s mostró la espera en
`psycopg` durante `seeds.py:327`, dentro del arranque del `TestClient`; el test
terminó aprobado después. Esto confirma que el tiempo de inicio de la aplicación
y la siembra contribuyen de forma importante al retraso.

La corrida agrupada de identidad, reactivación e invitación no terminó: se
interrumpió tras más de 10 minutos sin resultado final. No se considera una
validación aprobada de ese grupo ni de la suite backend completa.

## Planes y servicios — validación focalizada — 23 de noviembre de 2026

- Desde `BASE/app/backend`, `python -m pytest -q tests/test_admin_identidad.py`
  pasó **7 pruebas, 0 fallidas**. Incluye la
  respuesta ADMIN con el plan asociado a la empresa y el ordenamiento por plan.
  Se mantuvo un warning no bloqueante de deprecación Starlette/httpx.
- Desde `BASE/app/frontend`, `npm run build` finalizó correctamente: compiló,
  verificó tipos y generó la ruta `/planes-servicios`.
- La prueba backend valida el dato informativo del listado ADMIN; el build
  comprueba compilación/tipos, no el comportamiento interactivo de la página.
  No se realizó recorrido manual ni prueba end-to-end de catálogo, contratación,
  cambio/reactivación, permisos de rol o estado de suscripción.
- No se conectó una pasarela ni se generó un cobro. Los límites de catálogo
  siguen sin aplicarse; cancelación e historial de facturas no están expuestos
  en la página, aunque sus endpoints backend existen.

Esta evidencia es focalizada y no equivale a aceptación de producto ni modifica
el estado GO/NO-GO. La funcionalidad de planes y servicios se documenta como
adición fuera de las 37 fichas actuales del SRS; no se recalculan sus
porcentajes.

## Smoke test externo de staging temporal vía ngrok — 20 de noviembre de 2026

El smoke test ejecutado por el asistente fue de solo lectura y no inició sesión
ni creó/modificó registros. Las interrupciones controladas se registran aparte
de los flujos que el usuario probó y confirmó:

- `GET /login` por HTTPS respondió **200** y la verificación TLS del cliente
  pasó. La URL HTTP redirigió a HTTPS con **307**.
- La pantalla de acceso y el formulario de registro se renderizaron. No se
  enviaron credenciales, formularios ni correos.
- **Confirmación del usuario (20-11-2026):** autenticación, invitación y
  recuperación de contraseña funcionaron con los enlaces generados por ngrok.
  Es evidencia reportada por el usuario; no se reprodujeron aquí las acciones
  autenticadas ni el envío de correo.
- `GET /api/v1/auth/me` a través del proxy público respondió **401
  `TOKEN_AUSENTE`**, comportamiento esperado sin sesión.
- En el equipo local, `/health` respondió `status=ok`, versión `1.1.0`, y
  `/health/esquema` respondió `status=ok`, versión de esquema `23`.
- En PostgreSQL 16 se verificaron `citext=1.6` y `pg_trgm=1.6`; consultas
  funcionales confirmaron la comparación insensible a mayúsculas de `citext` y
  `similarity(...)=1` para `pg_trgm`. Se ejecutaron con el rol `postgres` del
  Compose de desarrollo: acreditan las extensiones del contenedor, no el rol
  productivo `NOBYPASSRLS` ni el RLS con credenciales de mínimo privilegio.
- En Compose, API, PostgreSQL y Redis estaban saludables; web, worker, beat y
  ngrok estaban activos. El contenedor de migración terminó con código `0`,
  esperado para ese job de una sola ejecución.
- Antes de las interrupciones de worker, Redis y PostgreSQL se confirmó que
  Celery no tenía tareas activas/reservadas y la cola estaba vacía. Se detuvo y
  restauró cada servicio por separado; la API siguió respondiendo durante las
  caídas de worker y Redis. Redis volvió con `PONG` y el worker respondió al
  ping de Celery. La API también se detuvo y restauró por separado.
- Con PostgreSQL detenido, `/health` siguió en **200**, mientras
  `/health/esquema` respondió **500**; al restaurar la base, ambos volvieron a
  **200** sin reiniciar la API. Con la API detenida, el proxy público respondió
  **500**; tras recuperarla, el contenedor quedó saludable y
  `/api/v1/auth/me` volvió al **401** esperado sin sesión.
- Al terminar, todos los servicios quedaron activos/saludables y la página
  pública volvió a responder **200** por HTTPS. No se alteraron registros.
- La respuesta observada de `/login` incluyó `X-Powered-By: Next.js` y
  `Cache-Control: s-maxage=31536000`. No se observaron
  `Strict-Transport-Security`, `Content-Security-Policy`,
  `X-Content-Type-Options` ni `X-Frame-Options` en esa respuesta. Esto es una
  observación puntual, no una revisión completa de cabeceras para todas las
  rutas.

Esta comprobación acredita un smoke test HTTPS temporal, no la configuración
TLS del origen: ngrok termina HTTPS y reenvía al frontend local. No cierra el
entorno de aceptación ni producción. El **500** de `/health/esquema` ante caída
de PostgreSQL se acepta para RNF-OPE-01 como respuesta no-2xx de readiness en
el alcance local; no se exige que sea 503, que se reserva para una versión de
esquema incompatible. El usuario confirmó que autenticación, invitación y
recuperación funcionaron vía ngrok. También reportó el recorrido manual
multiempresa y la revisión de
auditoría, reintentos y alertas; los límites de esa evidencia se detallan abajo.
Siguen pendientes retención por fuente y Log Analytics, recuperación
externa/ante pérdida total y validar el rol real del despliegue. La confirmación
de flujos no acredita un remitente corporativo ni la estabilidad del dominio
ngrok. No se hicieron restauraciones ni mutaciones en la base ngrok; las
restauraciones automatizadas usaron la base aislada documentada abajo.

## RNF-OPE-01 — cierre local de observabilidad y recuperación — 28 de noviembre de 2026

Se cierra RNF-OPE-01 al **100% dentro del alcance local Compose**: health checks,
sondas de componentes, heartbeat/umbrales e incidentes de degradación y
recuperación, junto con reintento operativo de ejecuciones fallidas o
atascadas. El cierre no equivale a un SLA/SLO de producción ni certifica el
entorno de despliegue.

La evidencia manual del 20-11-2026 cubre detención y recuperación por separado
de API, worker, Redis y PostgreSQL. Todos recuperaron servicio. Antes de parar
worker, Redis y PostgreSQL se confirmó que no había tareas activas/reservadas y
que la cola estaba vacía. Con PostgreSQL detenido, `/health` se mantuvo en 200
como liveness y `/health/esquema` respondió 500 como readiness no disponible;
ambos respondieron 200 tras restaurar la base, sin reiniciar la API. La caída
de API también quedó visible y se recuperó al restaurar el servicio.

La evidencia automatizada ya registrada incluye las regresiones de
`tests/test_ops.py` para heartbeat vencido, API inaccesible, errores 5xx/p95,
Redis caído, ausencia de workers y profundidad de cola; `tests/test_admin.py`
para reintentos de runs fallidos/atascados; y `tests/test_esquema.py` para
readiness con esquema vigente. Estas pruebas no demuestran redelivery de una
tarea que estuviera en curso al matar un worker, y el recorrido manual no la
probó porque la cola estaba vacía. No se repitió la suite backend para este
cierre documental.

**Límites expresos del cierre:** los thresholds configurados son defaults
operativos locales, no objetivos de disponibilidad aprobados. Azure Blob se
mantiene como no verificado. Se excluyen uptime/SLA productivo, continuidad
ante pérdida total y redelivery end-to-end ante caída abrupta de worker. La
caída de PostgreSQL puede responder 500 en `/health/esquema`; para este alcance
basta que readiness devuelva no-2xx, y no se modifica el endpoint. La
recuperación ante pérdida total corresponde a RNF-REC-01; disponibilidad,
trazabilidad ampliada y garantía de jobs en vuelo no se declaran cerradas por
esta ficha.

## RF-SAL-02 — cierre funcional de monitoreo local — 28 de noviembre de 2026

RF-SAL-02 queda **IV/100% dentro del alcance funcional local Compose**. No se
cambió código de aplicación: el cierre usa las sondas y pruebas existentes,
junto con la evidencia de recuperación local de API, worker, Redis y PostgreSQL
del 20-11. El recorrido manual detuvo y restauró esos componentes por separado;
la cola estaba vacía antes de detener worker, Redis y PostgreSQL, por lo que no
demuestra redelivery de tareas en curso.

El 28-11 se ejecutaron desde `BASE/app/backend` seis pruebas focalizadas
existentes de `tests/test_ops.py`:

- `test_heartbeat_expirado_se_clasifica_como_caido`
- `test_sonda_api_mide_latencia_y_respuestas_5xx`
- `test_sonda_api_inaccesible_se_clasifica_como_caida`
- `test_sonda_api_aplica_umbral_p95`
- `test_sonda_workers_detecta_redis_caido`
- `test_sonda_workers_distingue_worker_y_umbral_de_cola`

Resultado: **6 aprobadas, 0 fallidas**, en 1,25 s; un warning no bloqueante de
deprecación de Starlette/httpx. La última regresión comprueba que un worker
puede seguir respondiendo mientras la sonda de API detecta la caída, y que una
cola de 500 permanece dentro del umbral mientras 501 se degrada. La prueba de
heartbeat vencido confirma clasificación `caido`; las demás cubren latencia,
errores 5xx, p95 y Redis.

Los valores documentados son defaults locales, no un SLA: p95 sobre 800 ms,
cola sobre 500, heartbeat TTL 300 s, apertura de incidente caído tras 3
latidos fallidos, monitoreo tras 5 sanos, resolución tras 30 minutos sanos y
anti-rebote de 10 minutos.
PostgreSQL se degrada sobre 85% de conexiones. Si no existen muestras, p95
permanece sin valor y la interfaz no lo presenta como medición; esto se
verifica en la implementación, no con una prueba visual dedicada.

**Límites:** Azure Blob permanece `no_verificado`; no se declara uptime/SLA
productivo, recuperación ante pérdida total ni redelivery end-to-end ante una
caída abrupta del worker. La asociación de impacto a empresa requiere evidencia
verificable; la trazabilidad correlacionada de incidentes pertenece a RF-SAL-03.
No se ejecutó nuevamente la suite backend completa ni se usó la base ngrok.

## Recorrido manual reportado por el usuario — 20 de noviembre de 2026

El usuario confirmó que pasaron en ngrok:

- Aislamiento Empresa A/B en listados y detalles, cambios, archivos y
  exportaciones; acceso de `contract_admin` limitado a su contrato.
- Concesión ADMIN con motivo y alcance, acceso correspondiente y revocación.
- Auditoría de cambios de rol/permisos, estado y pausa/reanudación, con valores
  anterior/nuevo, actor, fecha, objeto, resultado y motivo, sin secretos ni PII
  innecesaria.
- Reintentos y alertas. No se detallaron los fallos simulados, condiciones
  terminales, componentes, umbrales o tiempos revisados; por eso esta
  confirmación, por sí sola a esa fecha, no bastaba para reevaluar RF-SAL-02/03.

Esta es evidencia reportada por el usuario; no se reprodujo independientemente
en esta sesión ni se modificó la base ngrok. RF-AUD-01 sube de 90% a 100% en el
alcance funcional y el recorrido amplía la evidencia para RF-SEG-01/02, pero
RF-SEG-02 conserva su pendiente de inventario de otras lecturas sensibles y de
validación del despliegue.

## Regresión focalizada de seguridad y operación — 20 de noviembre de 2026

Se ejecutaron dos lotes desde `BASE/app/backend`:

- Autenticación, tenants, rol PostgreSQL, auditoría, operaciones, exportaciones,
  alertas y contratos (`test_auth.py`, `test_tenants.py`,
  `test_db_runtime_role.py`, `test_ops.py`, `test_admin.py`,
  `test_admin_exports.py`, `test_operacion.py` y `test_contratos.py`):
  **254 aprobadas, 0 fallidas** en 682.58 s.
- Privacidad/retención, respaldos y esquema (`test_privacidad.py`,
  `test_admin_backups.py` y `test_esquema.py`): **48 aprobadas, 0 fallidas**
  en 159.39 s.

Resultado conjunto: **302 aprobadas, 0 fallidas**. Cada lote emitió el mismo
warning no bloqueante de deprecación de `starlette.testclient` con `httpx`.
Los fixtures usaron PostgreSQL 16 aislado y `acredittia_app` con `NOBYPASSRLS`;
el esquema de pruebas sustituye `citext` por un dominio y neutraliza los
índices `pg_trgm`. Por tanto, esto valida lógica API/RLS en la suite, no los
roles del Compose/ngrok, el correo real, Azure ni la operación productiva. No
se enviaron correos ni se usó la base de ngrok en estos lotes.

## Ejecución previa de suite backend — 19 de noviembre de 2026

Desde `BASE/app/backend`, `python -m pytest -q` finalizó en **1200.50 s**
(20 min) con **526 aprobadas, 0 fallidas y 1 warning** no bloqueante de
deprecación Starlette/httpx. Esta ejecución incluye las correcciones de las
migraciones y respaldos. Se usó PostgreSQL temporal; el fixture sustituye
`citext` y neutraliza `pg_trgm`, por lo que el resultado no valida esas
extensiones reales ni certifica el entorno productivo.

## RNF-REP-01 — reproducibilidad — 19 de noviembre de 2026

Los locks runtime y de pruebas de Python se generaron con pip-tools 7.7.0 en
Python 3.12/Linux para incluir dependencias específicas de plataforma, con
versiones exactas y hashes. La instalación con verificación de hashes pasó en
la imagen backend y se validaron ambos locks con `pip install
--dry-run --require-hashes`. La regresión ejecutada desde un entorno virtual
instalado con el lock de pruebas pasó **532/532**, con 1 warning no bloqueante,
en **1297.33 s**.

En frontend, `npm ci` y `npm run build` pasaron; la construcción Docker también
pasó. Se añadió `.dockerignore`, reduciendo el contexto de build de 424.2 MB a
780.8 kB y evitando copiar dependencias y artefactos generados por el host.
Durante `npm ci`, npm reportó 4 avisos de auditoría (1 moderado, 2 altos y 1
crítico); su evaluación y remediación están fuera de RNF-REP-01 y requieren
seguimiento independiente antes del despliegue.

## Cierre focalizado RF-SEG-01 — 19 de noviembre de 2026

Se ejecutaron las suites de aislamiento de tenants, exportaciones administrativas
y privilegios PostgreSQL. Resultado: **54 aprobadas, 0 fallidas y 1 warning**
no bloqueante de deprecación Starlette/httpx.

RF-SEG-01 queda cerrado al 100% bajo DEC-10 con el alcance acordado:
aislamiento contractual en la autorización API, RLS empresarial para defensa
en motor y credenciales PostgreSQL de mínimo privilegio. No se adopta RLS
contractual independiente. Las pruebas cubren denegaciones entre empresas,
dos contratos dentro de una empresa, personal, documentos, archivos,
exportaciones y rechazo de roles PostgreSQL inseguros.

## Recuperación de respaldos — 19 de noviembre de 2026

El objetivo funcional acordado es RPO ≤24 horas y RTO ≤30 minutos, con respaldos
diarios. La última restauración local reportada el 19-11-2026 obtuvo
`status=restored`, `schema_version=23`, RPO de 13,659 s y RTO de 7,815 s; cumple
ambos objetivos. No se requiere prueba separada en staging para cerrar el
alcance funcional local. La programación diaria permanece pausada hasta
configurar y habilitar el respaldo. La evidencia local no certifica producción
ni recuperación ante pérdida total del entorno.

Tras implementar la migración 23 y actualizar el fixture/versión esperada,
`pytest tests/test_esquema.py tests/test_admin_backups.py -q` pasó **41/41**,
incluida una prueba que migra un respaldo v22 en la base aislada antes de
validarlo; solo se emitió un warning no bloqueante de deprecación Starlette/httpx.

## Exportación general de consola ADMIN — 18 de noviembre de 2026

Se mantuvieron PDF y ZIP CSV+JSON, limitados a indicadores globales agregados,
distribuciones agregadas, métricas mensuales, salud de servicios, procesos,
incidentes agrupados y actividad por tipo/módulo. No incluyen filas
identificables de empresas, usuarios, contratos, documentos ni actividad
individual. La exportación de negocio con alcance y documentos permanece
separada en `/api/v1/admin/exports/data`.

La regresión de respaldos, privacidad y exportación de negocio pasó **37/37**;
`npm run build` pasó. Quedó un warning no bloqueante de Starlette/httpx.

## RF-CLI-08 — cierre funcional reducido — 28 de noviembre de 2026

**Estado aprobado por el usuario: IV/100% en alcance funcional reducido.** La
decisión excluye la configuración productiva de SMTP/dominio y el acceso desde
un dispositivo externo de los criterios funcionales de esta ficha. Esos puntos
permanecen como preparación de despliegue; no implican que el sistema esté listo
para producción.

Como evidencia manual reportada el 18-11-2026, el correo de invitación llegó a
Spam; se abrió el enlace, se creó la contraseña y se inició sesión
correctamente.

Se implementó el flujo simple de invitación para crear una cuenta dentro de la
misma empresa:

- Una cuenta `company` puede invitar usuarios desde `/gestion-cuentas`.
- La invitación acepta `company` con alcance de toda la empresa o
  `contract_admin` con un contrato activo obligatorio.
- El usuario invitado queda asociado al `company_id` de la empresa.
- El backend crea un token de activación aleatorio de 72 horas y guarda solo su
  hash; el enlace se entrega por SMTP.
- `/reset?token=...` permite crear la contraseña y la cuenta puede iniciar sesión.
- Si SMTP falla, la cuenta se conserva creada y la API responde
  `email_enviado=false`; el token no se devuelve.

Validación automatizada ejecutada:

```powershell
python -m pytest tests/test_auth.py -k "invitacion or eliminar_invitacion or empresa_puede_eliminar" -q
```

Resultado: **5 aprobadas, 42 excluidas, 0 fallidas**; el build frontend aprobó.
Una comprobación repetida posterior de eliminación pendiente también pasó. La
prueba cubre el flujo funcional local, no la reputación/entrega del remitente ni
la configuración final de producción.

## SMTP real — 18 de noviembre de 2026

Se configuró Gmail con `smtp.gmail.com:587`, STARTTLS y contraseña de aplicación.
Compose fue recargado para API y worker y `docker compose config --quiet` pasó.

La invitación real llegó a la carpeta Spam del destinatario. El usuario confirmó
que el enlace permitió activar la cuenta e iniciar sesión. Esto valida el flujo
local y SMTP, pero no garantiza la ubicación en la bandeja de entrada: los
filtros y la reputación del remitente quedan fuera del control de la aplicación.

Para producción falta configurar un remitente real de la empresa y establecer
`FRONTEND_URL` con la URL HTTPS pública. En pruebas con ngrok, el túnel debe
seguir activo y `FRONTEND_URL` debe apuntar al dominio de ngrok para que el enlace
se pueda abrir desde otro dispositivo. No se debe compartir `.env` ni secretos.

## Recuperación de contraseña desde el login — 18 de noviembre de 2026

El acceso **¿Olvidaste tu contraseña?** en `/login` usa el endpoint
`POST /auth/password/forgot`; el enlace abre `/reset`. La respuesta es opaca
para evitar revelar si un correo tiene cuenta. El token se almacena como hash,
es de un solo uso, expira a los 60 minutos por defecto y una solicitud nueva
invalida el token anterior. Al cambiar la contraseña se revocan las sesiones
anteriores. El mensaje de confirmación recomienda revisar Spam/Promociones.

Validación ejecutada:

```powershell
python -m pytest tests/test_auth.py tests/test_config_seguridad.py -k "forgot or reset or recuperacion_no_expone_token" -q
```

Resultado: **11 aprobadas, 69 excluidas, 0 fallidas**. `npm run build` también
pasó en la validación previa. Las pruebas no envían correos reales. Después de
la corrección, el usuario confirmó que el flujo local de recuperación y cambio
de contraseña funciona correctamente. En producción aún se debe configurar el
remitente corporativo y una `FRONTEND_URL` pública accesible.

### Error 500/CORS al solicitar el restablecimiento — corregido

El 18-11 se confirmó que PostgreSQL aceptaba `restablecimiento` e `invitacion`,
pero el endpoint intentaba insertar `reset`; el `CheckViolation` generaba el
500 y, como efecto secundario, la respuesta carecía de la cabecera CORS. La API
ahora usa el valor `restablecimiento`. La migración 22 normaliza la restricción
y la ruta de actualización desde v21.

Verificación local: migración aplicada correctamente (**v21 → v22**); API
saludable; `OPTIONS` devolvió **200** con `Access-Control-Allow-Origin:
http://localhost:3000`; `POST /auth/password/forgot` con un correo válido sin
cuenta devolvió **200** y la misma cabecera CORS. No se envió un correo real en
esta comprobación técnica; posteriormente el usuario confirmó que el flujo
completo de recuperación funciona correctamente en local.

## Preparación operativa local — 18 de noviembre de 2026

Validaciones ejecutadas sin usar la base activa para restauraciones ni enviar
correo a destinatarios reales:

- `python -m pytest -q tests/test_admin_backups.py`: **22 aprobadas**. Cubre
  controles de acceso/configuración, cifrado e integridad del paquete, límites
  de importación, auditoría de exportaciones, cálculo del RPO desde la fecha del
  respaldo y rechazo de reutilizar la URL de lectura como destino de restauración
  en producción.
- `python -m pytest -q tests/test_auth.py tests/test_config_seguridad.py -k "forgot or reset or invitacion"`:
  **12 aprobadas, 54 excluidas**. Se ejecutó con PostgreSQL temporal y SMTP de
  prueba; no valida entrega a un servidor de correo real.
- `docker compose config --quiet`: aprobó. API y PostgreSQL reportaron estado
  saludable; frontend, worker, beat y Redis estaban activos. API y frontend
  escuchan solo en `127.0.0.1`, por lo que esta comprobación no valida acceso
  HTTPS público.
- Smoke test local: `/health`, preflight CORS y solicitud de recuperación con
  dirección sintética respondieron **200**; CORS permitió
  `http://localhost:3000`. No se envió correo.

Las suites emitieron un warning no bloqueante de deprecación de
`starlette.testclient` con `httpx`. Los resultados de prueba de esta sección no
constituyen por sí solos una restauración integral ni miden el RTO de un
incidente; la ejecución local reportada posteriormente se documenta al inicio
de este archivo. Para preparación productiva siguen pendientes configurar y
comprobar la infraestructura de respaldo y el destino externo, y demostrar
recuperación ante pérdida total. No se exige una prueba separada en staging para
cerrar el alcance funcional local. También faltan la URL HTTPS pública y el
remitente corporativo para validar invitación y recuperación desde producción.
No se abrió ni modificó `.env`.

## DEC-08 — alcance de desarrollo y pruebas — 18 de noviembre de 2026

El usuario confirma que el desarrollo y el entorno de pruebas usan únicamente
datos simulados. DEC-08 queda **cerrada como no aplicable a esos entornos**; esto
no autoriza el uso de datos reales ni cierra el bloqueo de producción.

Para producción, el usuario designa al **responsable de Producción** como dueño
de la revisión, indica 90 días como plazo de retención y dispone que los
históricos permanezcan con acceso restringido y auditado, sin borrarlos hasta
aprobar formalmente su disposición. El plazo y las categorías deben conciliarse
con la política DEC-08 ya documentada antes del go-live. Siguen pendientes la
validación contractual/legal, la evidencia de retención en las fuentes de
producción y el inventario/revisión de históricos.

**Aclaración de alcance — 18-11-2026:** el usuario confirma que producción
tendrá clientes reales y que solo el seed inicial será simulado. Por tanto, el
bloqueo DEC-08/RNF-PRV-01 sí aplica antes de manejar datos reales. Para la primera
salida se confirma una empresa por cuenta, sin transferencia entre empresas;
auditoría de mutaciones/lecturas sensibles y exportación CSV/JSON más documentos
autorizados forman parte del alcance P0. Aún no hay URL HTTPS de staging,
remitente corporativo ni buzón de prueba, de modo que no se validó entrega de
correo ni acceso externo.

La transferencia de una cuenta ya existente entre empresas queda fuera del
alcance de la primera salida por decisión del usuario (18-11-2026). El modelo
mantiene una empresa por cuenta; una fase futura requerirá una nueva aprobación.

## Correcciones de auditoría de código — 17 de noviembre de 2026

Se corrigió la conciliación de pagos: los estados se interpretan como tokens
terminales, no por coincidencia parcial; `unpaid`, estados desconocidos y
estados contradictorios no actualizan facturas ni suscripciones. Los webhooks
limitan el cuerpo a 1 MiB. La lectura limitada se hace por streaming, con
rechazo temprano por `Content-Length` cuando está disponible.

También se limitó por streaming la subida de blobs locales al máximo configurado
y la solicitud multipart de importación de respaldos al máximo de 2 GiB más
64 KiB de envoltura. El tamaño del archivo se comprueba antes de copiarlo a un
segundo temporal. El almacenamiento local valida la contención con rutas reales
y `commonpath`, evitando aceptar rutas hermanas con un prefijo parecido.

Validación ejecutada desde `BASE/app/backend`:

```powershell
pytest -q tests/test_request_body.py tests/test_webhooks.py tests/test_storage.py tests/test_admin_backups.py::test_import_respaldo_rechaza_archivo_superior_al_limite tests/test_admin_backups.py::test_import_respaldo_rechaza_content_length_superior_al_limite tests/test_documentos.py::test_el_put_rechaza_cuerpo_mayor_al_limite_sin_guardarlo tests/test_documentos.py::test_flujo_sas_completo
```

Resultado: **14 aprobadas, 0 fallidas** en PostgreSQL temporal; un warning no
bloqueante de deprecación de `starlette.testclient` con `httpx`. La suite
completa 492/492 del 16-11 no se reejecutó después de estos cambios. No hubo
cambios de frontend, por lo que no se repitió `npm run build`. Esta validación
focalizada no equivale a pentest ni valida el despliegue productivo.

## Regresión general — 16 de noviembre de 2026

Se ejecutó la suite backend completa desde `BASE/app/backend`:

```powershell
python -m pytest -q
```

Resultado: **492 aprobadas, 0 fallidas**, en PostgreSQL temporal; un warning no
bloqueante de deprecación de `starlette.testclient` con `httpx`. El fixture
reemplaza `citext` por un dominio de pruebas y neutraliza `pg_trgm` porque esas
extensiones no están disponibles en su entorno. También pasaron
`npm run build` desde `BASE/app/frontend` y `docker compose config --quiet`
desde `BASE/app`. Esto valida la regresión del código y la configuración, no un
despliegue productivo, ni elimina los pendientes de RNF-VAL-01.

## RF-DAS-01 — universos del resumen global — 14 de noviembre de 2026

Se acordaron y aplicaron las definiciones del dashboard: empresas de todos los
estados (aprobadas indicadas aparte); contratos activos e históricos separados;
trabajadores/equipos sin baja; usuarios no ADMIN, con habilitados aparte. El
porcentaje de acreditación y los contadores por estado consideran el mismo
universo: documentos obligatorios no EMSIPOR de empresas aprobadas. La
morosidad permanece como alerta separada. Si no existen documentos evaluables,
la API devuelve `null` para los porcentajes y la interfaz muestra “N/A / Sin
documentos evaluables”, no 0%.

La regresión `tests/test_ops.py::test_stats_documentos_usan_mismo_universo_aprobado`
comprueba el conteo de los cuatro estados, excluye documentos opcionales y
EMSIPOR, verifica que todos los conteos dejan de incluir una empresa al pasar
a pendiente y cubre el denominador cero. También pasó
`test_stats_incluye_empresa_aprobada_sin_usuarios`.

Validación ejecutada desde `BASE/app/backend`:

```powershell
python -m pytest tests/test_ops.py::test_stats_documentos_usan_mismo_universo_aprobado tests/test_ops.py::test_stats_incluye_empresa_aprobada_sin_usuarios -q --tb=short
```

Resultado: **2 aprobadas, 0 fallidas**. Se mantiene un warning no bloqueante
de compatibilidad `starlette.testclient` + `httpx`. `npm run build` en
`BASE/app/frontend` compiló, validó tipos y generó las 29 rutas. El usuario
confirmó la revisión visual y que las métricas se ven bien en general;
RF-DAS-01 queda **IV/100%** en su alcance funcional.

## Recálculo del avance general — 14 de noviembre de 2026

RF-DAS-01 pasa de 90% a 100% tras acordar y aplicar los universos de los KPI,
unificar el universo de documentos del porcentaje y sus estados, y representar
la ausencia de documentos evaluables como “N/A”. La regresión focalizada pasó
2 pruebas, el build frontend pasó y el usuario confirmó que revisó visualmente
el dashboard y las métricas se ven bien en general. Después, RF-SEG-02 subió de 55% a 90% tras integrar concesiones en los flujos
API cubiertos y añadir el botón ADMIN “Autorizar lectura y ver (1 h)”. Pasaron
88/88 pruebas focalizadas y `npm run build`; se observó el botón y su diálogo.
El usuario confirmó que revisó el recorrido completo, funciona y queda
auditado, por lo que RF-SEG-02 sube a 95%. El usuario confirmó también
RNF-SEG-01 en el entorno destino: roles separados de mínimo privilegio, RLS
activo y comprobado con los roles reales de API/worker, denegaciones entre
empresas/contratos, secretos externos y la condición aplicable de DEC-10. El
requisito queda IV/100%. La suma vigente en el SRS
v0.92 es 3.013/37 = **81,4%**; antes de RF-SEG-02 era 2.928/37 = 79,1%.
El promedio de las ocho prioridades ADMIN es **81,0%**,
P0 81,7%, P1 84,7% y P2 69,2%. RF-DAS-01 queda IV/100%, RF-SEG-02 PAR/95%
y RNF-SEG-01 IV/100%. Continúan pendientes otras lecturas sensibles y brechas
de producción; no cambia el NO-GO general. La suite focalizada de roles,
configuración, tenants y esquema pasó **76/76**, con un warning no bloqueante
de Starlette/httpx.

## Recálculo tras el cierre de RNF-PER-01 — 15 de noviembre de 2026

RNF-PER-01 pasa de 55% a **100% (IV)** para el escenario local sintético
acordado. Al sumar las estimaciones actualmente escritas en las 37 fichas, el
resultado es **3.098/37 = 83,7%**; P0 81,7% (735/9), P1 84,7% (1863/22) y P2
83,3% (500/6). El total anterior 3.013/37 no coincidía con las estimaciones
vigentes y se corrige en este corte. El promedio de ocho prioridades ADMIN
permanece en 81,0%. Estas cifras son estimaciones de cobertura, no aceptación
integral; producción sigue en NO-GO.

Se actualizaron únicamente los requisitos directamente afectados: RF-CLI-01
de 75% a 80% por el flujo de cambio seguro de correo y RF-SAL-03 de 90% a 95%
por el progreso persistido/medible de procesos, la actualización automática y
el historial junto a su proceso. Al verificar las 37 estimaciones individuales
actuales del SRS, la suma base previa es 2.908 (78,6%) y la suma actual es 2.918
(78,9%); el total 2.888 publicado en el corte anterior no coincidía con dichas
fichas y queda corregido. El efecto de estos dos cambios es +10/37, es decir,
**+0,3 puntos porcentuales**. Las ocho prioridades ADMIN pasan de 77,1% a
**77,3%**, Salud de 81,7% a **83,3%**. Recalculados desde los requisitos
individuales, P0 pasa a 72,2% (650/9), P1 a 84,2% (1853/22) y P2 a 69,2%
(415/6); la base P1 era 83,8% (1843/22). No se suma nuevamente la mejora
visual de la pantalla de procesos. Son estimaciones de cobertura, no aceptación
integral ni preparación productiva; NO-GO para producción con datos reales
permanece.

## Progreso y actualización automática de procesos críticos — 12 de noviembre de 2026

Las ejecuciones en cola se ordenan por fecha de creación y aparecen de inmediato
en la primera página del historial. Los endpoints de procesos e historial usan
`Cache-Control: private, no-store`; la pantalla actualiza procesos cada 10
segundos en reposo y cada 2,5 segundos mientras hay una ejecución activa. El
historial abierto se refresca automáticamente durante la ejecución y recoge el
resultado final sin recargar la página.

Se agregaron campos persistidos de porcentaje y etapa a cada run (migración
19). Los runners informan hitos medibles; el panel y el historial muestran una
barra con porcentaje cuando existe esa medición. En etapas sin avance
cuantificable se muestra estado indeterminado, no un porcentaje ficticio. Una
prueba de integración verifica la aparición en cola, el progreso durante una
ejecución bloqueada de prueba, las cabeceras anti-caché y el cierre en 100%.

Para evitar saltos visuales, `useOps` conserva el contenido ya cargado durante
las recargas periódicas; el estado de carga solo reemplaza el contenido en la
carga inicial. Cada historial expandido ahora se renderiza dentro de la fila
inmediatamente posterior al proceso que lo abrió, no al final de la tabla.
`npm run build` en `BASE/app/frontend`: correcto; Next.js compiló, validó tipos
y generó las 29 rutas.

## Cambio seguro de correo en Mi perfil — 12 de noviembre de 2026

Se conserva el cambio de nombre sin contraseña. Para solicitar un correo nuevo
se valida la contraseña actual, se comprueba que la dirección esté disponible y
se envía un enlace de confirmación con token aleatorio de un solo uso (solo se
guarda su hash, TTL de 24 horas). El correo de acceso vigente no cambia hasta
que la persona confirma el enlace; confirmaciones inválidas, vencidas o
reutilizadas se rechazan. La página de enlace requiere pulsar un botón y no
consume el token al abrirse. Si SMTP no está configurado o falla el envío, la
solicitud se rechaza sin actualizar el correo ni dejar un token activo.

Migración 18 crea `email_change_tokens`, limita su lectura/escritura por RLS al
usuario dueño o a una sesión ADMIN de autenticación y registra la confirmación
en actividad. `SCHEMA_VERSION` y la versión esperada de configuración pasan a
18. Las pruebas `tests/test_auth.py` y `tests/test_esquema.py` finalizaron con
**56 aprobadas** en PostgreSQL temporal. La build de producción del frontend
pasó y generó 29 rutas, incluida `/confirmar-correo`. Gmail real se probó el 18-11-2026 con envío exitoso; falta
entrega correcta y el fallo de entrega se validaron mediante dobles de prueba.

## UX de Mi perfil ADMIN — 12 de noviembre de 2026

La vista presenta encabezado de identidad con iniciales, correo y estado de
acceso; separa datos personales de seguridad de cuenta y añade ayudas
informativas para rol, estado y cambio de contraseña. Se conserva la API y el
flujo previo de guardar nombre/correo y cambiar contraseña opcionalmente; los
mensajes de validación y éxito ahora usan el idioma seleccionado (español,
inglés o portugués). Se corrigieron dos detalles visuales: el botón Guardar
usa las clases base y primaria compartidas (`ops-btn ops-btn-primary`), y se
retiró `overflow-hidden` de la tarjeta para que las ayudas de información no
queden recortadas por el contenedor blanco.

`npm run build` en `BASE/app/frontend`: correcto; Next.js compiló, validó tipos
y generó las 28 rutas de la aplicación, incluida `/ops/perfil`.

## UX de Ajustes de negocio — 12 de noviembre de 2026

Se reorganizó la pantalla con secciones diferenciadas para valor UF y
supuestos de rentabilidad. Cada campo y sección dispone de un botón de ayuda;
los textos describen el significado, uso, limitaciones y efecto de los valores.
La vista también destaca el alcance administrativo, el guardado/auditoría y la
última actualización. El enlace de Ajustes de negocio se movió al final del
menú lateral, inmediatamente después de Mi perfil. Se conservaron
validaciones, persistencia y el flujo de actualización. Textos disponibles en
español, inglés y portugués.

`npm run build` en `BASE/app/frontend`: correcto; Next.js compiló, validó tipos
y generó las 28 rutas de la aplicación, incluida `/ops/ajustes-negocio`.

## Seed multiempresa y LTV/CAC demo — 10 de noviembre de 2026

**Alcance de aplicación:** la prueba se ejecutó en la base PostgreSQL temporal
creada por pytest. No se ejecutó `seeds.run` contra la base local del usuario,
Compose habitual ni un entorno compartido; por lo tanto, esos entornos no
recibieron las 14 empresas nuevas.

La semilla se amplió de 16 a un mínimo de 30 empresas sintéticas. Cada una queda
marcada como demo y recibe acceso, contratos, trabajadores, equipos, documentos,
alertas y eventos de calendario. Se distribuyen suscripciones en planes y
estados distintos, incluido un churn de ingresos en el mes de siembra. En
conjunto con el snapshot histórico previo y CAC configurado, permite demostrar
un LTV/CAC calculado. Los datos se mantienen dentro del guard de seed, que
prohíbe ejecutarlo en producción.

La prueba `tests/test_demo_seed.py` pasó: confirmó al menos 30 empresas marcadas
como demo, conteos operacionales por empresa, alertas y calendario, unicidad de
patentes/nombres, idempotencia sin alterar los conteos existentes y un LTV/CAC
positivo con CAC configurado y churn demo disponible. Resultado: **1 aprobada**.
Permanece el warning no bloqueante de deprecación de Starlette/httpx.

Para poblar un entorno no productivo hay que habilitar explícitamente
`SEED_DEMO_ENABLED` y reiniciar la aplicación. No habilitarlo en producción;
el seed puede crear empresas y datos sintéticos y no forma parte de la
validación ya ejecutada.

## Ajustes de negocio ADMIN — 10 de noviembre de 2026

Se agregó `/admin/ajustes-negocio` para modificar UF y su vigencia/fuente,
CAC, margen bruto y objetivo de churn. Los valores se guardan en la tabla
`ops_ajustes_negocio` (migración 17), se aplican a los cálculos en vivo y
snapshots futuros y no recalculan snapshots históricos. Solo ADMIN tiene acceso;
cada cambio exige motivo y queda en auditoría con valores anterior/nuevo.

Validación ejecutada:
- `tests/test_ajustes_negocio.py tests/test_esquema.py tests/test_admin.py tests/test_ops.py`:
  **86 aprobadas**.
- `npm run build`: correcto; se agregó la ruta de consola, navegación y soporte
  de modo demo.
- Regresión posterior: **4 pruebas aprobadas** en ajustes de negocio y cálculo
  de indicadores. Tras cambiar CAC, el resumen se sirve con `Cache-Control:
  private, no-store`; el indicador muestra el payback cuando es calculable y
  distingue un churn de ingresos faltante de un CAC no configurado. El build
  frontend volvió a completarse correctamente.

La UF se ingresa manualmente; no hay consulta automática al SII/CMF. CAC,
margen y churn son estimaciones internas. El warning no bloqueante de
deprecación Starlette/httpx permanece.

## Buscador global — RF-BUS-01/02 — 10 de noviembre de 2026

El usuario reporta haber realizado pruebas y confirma el funcionamiento de
RF-BUS-01. El requisito se registra como IV (100%) para su alcance funcional.

Para RF-BUS-02, el usuario confirma que la búsqueda no revela tokens ni
información sensible. Además, la validación automatizada ejecutada desde
`BASE/app/backend` aprobó **83 pruebas** con:

```powershell
python -m pytest tests/test_admin_busqueda.py tests/test_admin.py tests/test_admin_backups.py tests/test_privacidad.py -q --tb=short
```

La regresión cubre denegación de búsqueda sensible sin concesión; concesiones
ajenas, vencidas, revocadas o de categoría incorrecta; alcance por empresa y
recurso; redacción de la ficha directa; y denegación/filtrado de la exportación
ZIP. También se añadieron aserciones de que la respuesta del buscador no incluye
el término consultado, RUT, tokens ni contraseñas. El PDF se genera como resumen
agregado, sin filas de identidades; el build frontend pasó con `npm run build`.

RF-BUS-02 queda **IV/P0 al 100%** para `GET /admin/search`, la ficha vinculada
`GET /admin/companies/{id}` y las exportaciones cubiertas. No se realizó un
recorrido manual de navegador. El listado administrativo independiente
`GET /admin/users` queda en RF-USU y no se considera validado por este cierre.
El estado funcional del requisito no implica autorización integral de todas las
vistas ADMIN ni preparación de producción.

## Estado general de salud — 10 de noviembre de 2026

| Área | Estado | Evidencia |
|---|---|---|
| Backend | VERDE | Suite completa: **446 aprobadas, 0 fallidas, 0 errores**. |
| Frontend | VERDE | `npm ci` y `npm run build` completaron correctamente. |
| Docker Compose | VERDE | `docker compose config --quiet` completó correctamente. |
| Dependencias frontend | AMARILLO/ROJO | `npm audit --omit=dev`: 1 crítica, 2 altas; afectan a Next.js/PostCSS/source-map-js. |
| Respaldo real | VERDE funcional / AMARILLO productivo | RPO ≤24 h y RTO ≤30 min acordados; la última restauración local en esquema 23 reportó 13,659 s / 7,815 s y cumple. Job diario aún pausado hasta configuración y habilitación; falta validar recuperación ante pérdida total en producción. |
| Privacidad / RNF-PRV-01 | PARCIAL / P0 | Job `ops_retencion` confirmado activo y ejecutado manualmente `ok` en entorno local (10-11-2026 00:18:52; 0 filas podadas). Falta verificar Log Analytics, documentar históricos y obtener aprobación de producción. |
| Producción con datos reales | ROJO | Sigue bloqueada por controles de privacidad/retención pendientes, infraestructura, roles reales y recuperación completa. |

## RF-AUD-01 — cambios administrativos — 10 de noviembre de 2026

Se amplió el registro de mutaciones para cambios de estado de empresas y
usuarios afectados, revocación de usuarios sin empresa, faenas/plantillas y
plataformas del catálogo, además de edición y ciclo de vida de contratos. Los
cambios auditados exponen valores anteriores/nuevos; las transiciones de
contrato conservan el motivo en metadata y descripción minimizada. La
revocación que afecta a una identidad sin empresa aparece como evento de
`Plataforma`. El borrado físico de contratos está deshabilitado y responde 410.

Validación manual reportada por el usuario en la vista de auditoría de la
instancia, el 10-11-2026: se observaron eventos de desactivación (01:44:31),
restauración (01:44:48 y 01:45:15), finalización (01:45:05 y 01:45:23) y
creación de contrato (01:46:42). Las filas muestran actor, empresa, tipo de
acción, módulo, entidad, motivo y descripción; también aparece la consulta de
auditoría global (01:45:30). Esto confirma la visibilidad operativa de esos
eventos en esa instancia, pero no es una verificación independiente ni cubre
todas las mutaciones administrativas. Los motivos son texto libre: deben
mantenerse pertinentes y no incluir secretos ni datos personales innecesarios.

Ampliación reportada por el usuario (10-11-2026, 01:50:37–01:53:01):
- Cambios de permisos de usuario (01:50:55 y 01:51:08) y eventos relacionados
  de estado de empresa/usuario (01:51:24).
- Acceso de plataforma: `None → solicitada` y `solicitada → activa`
  (01:52:00–01:52:01).
- Regeneración demo, con 8 contratos, 34 trabajadores y 18 equipos
  (01:52:34).
- Pausa de `ops_heartbeat` con motivo informado (01:52:59), y ejecuciones
  manuales de `ops_disponibilidad` y `ops_heartbeat` (01:52:50 y 01:53:01).

El usuario confirmó posteriormente, el 20-11-2026, que también revisó cambios
de rol/permisos, estados y pausa/reanudación, con valores anterior/nuevo y los
metadatos requeridos. RF-AUD-01 sube de **90% a 100% IV/P0** en el alcance
funcional. Retención, integridad, privacidad y preparación productiva siguen
pendientes en RF-AUD-02/03 y RNF-PRV-01.

Evidencia ejecutada desde `BASE/app/backend`:
- Regresión completa de `tests/test_ops.py` y `tests/test_contratos.py`:
  **71 aprobadas, 0 fallidas**, incluyendo cambios de estado de
  empresa/usuarios, catálogo, revocación de usuario sin empresa y ciclo de
  contrato.

El cierre funcional de RF-AUD-01 se basa en la confirmación manual reportada y
las 71 pruebas aprobadas; no cierra los requisitos distintos de privacidad,
retención ni integridad. El aviso de deprecación Starlette/httpx no afectó el
resultado automatizado.

La ejecución inicial completa tuvo una falla transitoria en datos demo. Al
aislar el caso, `test_demo_seed.py` pasó y una segunda ejecución completa de
446 pruebas terminó sin fallos ni errores. La compilación frontend quedó verde
después de restaurar dependencias con `npm ci`.

La auditoría frontend debe cerrar antes de producción: Next.js directo y los
paquetes transitivos PostCSS/source-map-js presentan 3 vulnerabilidades por
dependencias reportadas por npm, incluida una crítica.

Informe detallado: [Estado de salud general](ESTADO_SALUD_GENERAL.md).
Plan de cierre: [Cronograma simplificado de 2 semanas](CRONOGRAMA_CIERRE_PRODUCCION.md).

## RNF-PRV-01 — privacidad — 9 de noviembre de 2026

La persistencia de actividad minimiza texto libre antes de guardar descripciones
y metadatos. Las respuestas de auditoría y la exportación ADMIN también redactan
datos históricos; las consultas a ambas vistas de auditoría se registran. La
exportación ADMIN requiere motivo de al menos 12 caracteres y conserva ese
motivo en la auditoría de la acción.

Evidencia ejecutada:
- `tests/test_privacidad.py tests/test_esquema.py tests/test_admin_backups.py tests/test_admin_identidad.py`:
  **38 aprobadas**.
- `npm run build`: completado correctamente.

DEC-08 quedó acordada como política interna funcional el 09-11-2026: auditoría
por 12 meses, logs técnicos por 90 días, telemetría identificable por 90 días y
métricas agregadas no identificables por 12 meses. Se aplica hacia adelante;
la migración 16 limita la poda a registros desde la fecha efectiva y deja intactos
los anteriores para revisión. En la base consultada, `max(app_schema_migrations.version)`
es **16** y `privacy_retention_policy.effective_at` es
`2026-11-09 03:00:00+00`, equivalente a 2026-11-09 00:00:00 en UTC−03.
El usuario confirmó que `ops_retencion` está
registrado y activo en PostgreSQL y reportó una ejecución manual desde Sistemas
y procesos el 10-11-2026 a las 00:18:52, estado `ok`, con 0 filas podadas en
actividad, bitácora, ejecuciones, incidentes, disponibilidad y métricas, y 0
ejecuciones marcadas timeout. La migración 16 se reporta verificada el
09-11-2026 a las 23:33. La ejecución acredita que el job corrió sin error en
el entorno local reportado; los conteos cero no prueban por sí solos que todos
los plazos y fuentes estén correctamente configurados. La regla de 90 días de
Log Analytics no se verificó directamente y los registros auditables previos
al 09-11-2026 requieren inventario y revisión documentada.

RNF-PRV-01 permanece **PAR / P0**: CA-01 a CA-03 tienen evidencia técnica
focalizada. CA-04 cuenta con una ejecución local `ok` del job, pero requiere
verificar la retención de Log Analytics y documentar alcance, resultado e
integridad de la revisión histórica; CA-05 requiere aprobación del responsable
de producción. La política no equivale a aprobación legal. Producción con datos
reales sigue bloqueada hasta completar estos puntos.

## RF-CLI-09 — integraciones y notificaciones — 4 de noviembre de 2026

Crear, rotar y eliminar integraciones ahora almacena sus credenciales mediante
el backend de secretos configurado (`Azure Key Vault` o almacenamiento local
de desarrollo). La API ya no acepta una integración con credenciales vacías ni
persiste el secreto recibido en PostgreSQL.

El restablecimiento de contraseña usa SMTP cuando está configurado y genera el
enlace con la URL pública del frontend. Un fallo de entrega queda registrado
sin devolver ni registrar el token al cliente.

Evidencia ejecutada:
- Flujos focalizados de integraciones y restablecimiento: **7 aprobadas, 0 fallidas**.

RF-CLI-09 permanece parcial hasta acreditar conectores externos reales,
WhatsApp, sincronización distribuida, reintentos, idempotencia y credenciales
de producción.

### Cierre RF-CLI-09 — 19 de noviembre de 2026

El usuario acordó limitar el requisito a la gestión segura de credenciales y al
SMTP transaccional. Se difieren los conectores reales SIGA, WorkMate,
MetaContratas, Webcontrol y Google Drive, WhatsApp saliente y el despacho de
notificaciones por evento.

- Producción ahora rechaza `JWE_BACKEND=local` o una `AZURE_KEYVAULT_URL` vacía.
- La API no expone secretos; si falla su eliminación, responde 503 y conserva
  la integración para permitir un reintento.
- Las sincronizaciones cuyos conectores siguen siendo stubs se identifican como
  no disponibles y no se encolan.
- El usuario confirmó que el entorno productivo usa Key Vault y que la identidad
  de API puede escribir/rotar y eliminar credenciales. No se probaron aquí
  operaciones contra Azure ni conectores externos reales.
- Evidencia focalizada de esta revisión: `test_config_seguridad.py`,
  `test_integraciones.py` y `test_auth.py`: **70 aprobadas, 0 fallidas y 1
  warning** no bloqueante de Starlette/httpx, en 132,01 s. Se probó en
  PostgreSQL temporal; no se ejecutaron operaciones contra Azure.

RF-CLI-09 queda IV/100% únicamente para el alcance reducido aceptado; no implica
que estén implementados los conectores o notificaciones diferidos.

## RF-BUS-02 — permisos por información — 4 de noviembre de 2026

El buscador administrativo distingue categorías ordinarias de información
sensible. Las consultas directas de trabajadores y usuarios requieren
`X-Access-Grant` y verifican que la concesión pertenezca al ADMIN, esté activa,
no haya sido revocada y corresponda a `personal`, `usuario` o la categoría
solicitada. Las concesiones pueden acotar los resultados por empresa y recurso.

Evidencia ejecutada:
- `tests/test_admin_busqueda.py`: **27 aprobadas, 0 fallidas**.

RF-BUS-02 permanece parcial hasta aplicar esta matriz de permisos a vistas de
detalle, exportaciones y operaciones sensibles asociadas.

## RNF-PER-01 — rendimiento — 15 de noviembre de 2026

Se ejecutó `scripts/performance_baseline.py` contra la API local aislada en
`http://127.0.0.1:8000/api/v1`, con 100 solicitudes por ruta, concurrencia
máxima 10, autenticación válida y límite p95 de 800 ms. Los datos sintéticos
representaban 30 empresas, 66 contratos, 400 sujetos, 6.340 documentos y
97 usuarios. Se optimizaron los agregados por página de contratos, y se
agruparon los conteos de KPI y las series de actividad de `/admin/stats`.

| Ruta | Solicitudes | p95 (ms) | Máximo (ms) | Respuestas | Errores HTTP |
|---|---:|---:|---:|---:|---:|
| `/admin/clientes?page_size=50` | 100 | 252,0 | 263,3 | 100 × 200 | 0 |
| `/admin/stats` | 100 | 729,5 | 856,0 | 100 × 200 | 0 |
| `/contratos?page_size=50` | 100 | 366,7 | 438,3 | 100 × 200 | 0 |
| `/dashboard/cumplimiento-contratos?page_size=50` | 100 | 306,4 | 353,7 | 100 × 200 | 0 |
| `/dashboard/kpis` | 100 | 417,1 | 444,7 | 100 × 200 | 0 |
| `/dashboard/actividad?page_size=50` | 100 | 333,4 | 386,0 | 100 × 200 | 0 |
| `/dashboard/proximos-vencimientos?page_size=50` | 100 | 443,3 | 506,8 | 100 × 200 | 0 |

Evidencia ejecutada desde `BASE/app/backend`:

- Pruebas focalizadas de operaciones, estadísticas de contratos y listados:
  **6 aprobadas, 0 fallidas**.
- La ejecución presenta un warning no bloqueante de compatibilidad
  `starlette.testclient` + `httpx`.
- Las siete rutas cumplieron p95 ≤ 800 ms y cero errores; `/admin/stats` fue la
  ruta más lenta, con p95 729,5 ms.
- `/admin/stats` tuvo un máximo puntual de 856,0 ms. El límite acordado aplica
  al p95; el máximo no fue un criterio de rechazo.

RNF-PER-01 queda **IV/100% para el escenario local acordado**. Esta medición usa
datos sintéticos y una pila de desarrollo aislada; no es un SLA, una prueba de
producción ni aceptación integral del sistema.

## RF-SEG-02 — mínimo privilegio y acceso excepcional — 14 de noviembre de 2026

Se añadió el esquema v15 para concesiones excepcionales de ADMIN. Cada
concesión queda limitada por usuario ADMIN, empresa, tipo/id de recurso,
motivo de 12-240 caracteres y vigencia máxima de 24 horas. La creación y la
revocación generan actividad de auditoría. La integración cubre lecturas de
personal, documentos y expedientes, ficha de empresa vinculada, búsqueda ADMIN
y exportaciones cubiertas; los usos de concesión en los flujos protegidos
generan auditoría. El listado global `GET /admin/users` permanece bajo RF-USU.

La tabla tiene RLS reforzado, índices para sus claves de relación y permisos
SQL explícitos para el rol de aplicación. La autorización del backend valida
titular, categoría, expiración, revocación y alcance por empresa/recurso.

Evidencia ejecutada:
- `tests/test_documentos.py`, `tests/test_admin_busqueda.py`,
  `tests/test_admin_backups.py` y `tests/test_privacidad.py`:
  **88 aprobadas, 0 fallidas**.
- Pruebas sobre PostgreSQL temporal con el rol de aplicación `acredittia_app`.
- Warning no bloqueante de deprecación de Starlette/httpx.

RF-SEG-02 permanece parcial (95%). Se agregó el flujo de autoconcesión por
empresa: motivo obligatorio, acceso de lectura por una hora a personal y
documentos, y revocación al volver a la consola. El usuario confirmó que la
concesión no añade permisos de escritura y que conserva los permisos ADMIN
ordinarios; además, revisó el recorrido completo y confirmó que funciona y
queda auditado. Falta terminar la revisión de lecturas sensibles restantes y
validar credenciales/permisos reales del despliegue. Las pruebas locales no
acreditan el comportamiento de producción.

Actualización 16-11-2026: el usuario confirmó que la concesión desde la vista
de empresa funciona correctamente y revisó las superficies de personal y
documentos de empresa. También confirmó la generación manual de reportes ZIP
globales y limitados a una empresa, con auditoría correcta. La confirmación
cubre esos recorridos; no enumera todas las lecturas sensibles del sistema ni
valida credenciales/permisos de producción, por lo que RF-SEG-02 sigue PAR/95%.

La descarga CSV + JSON tiene una autoconcesión
separada, de tipo `exportacion`, creada para el ADMIN autenticado y limitada a
una hora. La UI la revoca tras recibir el ZIP. Se puede autorizar alcance global
o limitado a una empresa; el permiso no se reutiliza como concesión ordinaria
de lectura. `test_admin_backups.py` pasó **20/20** y `npm run build` pasó. La
regresión combinada de respaldos, búsqueda y privacidad pasó **59/59**.

## RF-AUD-02 — auditoría de autenticación — 4 de noviembre de 2026

Se implementó sobre la actividad global la emisión de:
`auth_login_ok`, `auth_login_failed`, `auth_logout`,
`auth_refresh_rotated`, `auth_refresh_failed` y `auth_session_revoked`.

Cada refresh conserva un identificador aleatorio de sesión para correlacionar
los eventos sin guardar el token en claro, su hash de autenticación ni la
contraseña. La consola ADMIN filtra los eventos por módulo y tipo. El modelo de
datos pasó a esquema v14.

Evidencia ejecutada:
- `tests/test_auth.py`: **36 aprobadas, 0 fallidas**.
- `tests/test_esquema.py`: **13 aprobadas, 0 fallidas**.

La implementación cubre ingreso, fallo, cierre, rotación y reutilización de una
sesión revocada. No se considera cerrado RF-AUD-02 hasta demostrar retención,
integridad, revocación administrativa, acceso autorizado y aislamiento de la
consulta conforme a DEC-08. Las pruebas no modifican por sí mismas las
decisiones legales o contractuales pendientes.

### Actualización de alcance — 25 de noviembre de 2026

La conclusión anterior corresponde al estado y evidencia del 4-11-2026. La
revisión estática posterior confirma que el código ahora implementa:

- Consulta global restringida a ADMIN, con traza de cada consulta.
- Retención técnica de 12 meses sobre `actividad`, mediante
  `ops_podar_privacidad()` y el job `ops_retencion`.
- Protección append-only contra UPDATE/DELETE ordinarios; la excepción queda
  limitada a la purga controlada por la función/rol de retención.
- Revocación administrativa mediante incremento de `auth_version` y revocación
  de refresh tokens activos. La acción se audita con actor y usuario afectado.

Se acuerda para el cierre funcional aceptar un evento por acción administrativa
en lugar de un evento `auth_session_revoked` por cada sesión, y aceptar
append-only con purga controlada sin exigir integridad criptográfica.

Validación focalizada ejecutada desde `BASE/app/backend` el 25-11-2026:

Se ejecutó `python -m pytest -q` con estos selectores:

- `tests/test_auth.py::test_login_audita_sesion_sin_guardar_credenciales`
- `tests/test_auth.py::test_login_credenciales_invalidas`
- `tests/test_auth.py::test_refresh_rota_el_token`
- `tests/test_auth.py::test_logout_revoca_el_refresh`
- `tests/test_privacidad.py`
- `tests/test_operacion.py::test_la_actividad_es_inmutable`
- `tests/test_ops.py::test_todo_el_router_exige_admin`
- `tests/test_ops.py::test_revocacion_admin_sin_empresa_audita_cambios`
- `tests/test_ops.py::test_revocacion_admin_invalida_sesion_y_refresh`

Resultado: **16 aprobadas, 0 fallidas**, con un warning de deprecación de
Starlette/httpx. La suite ejercita eventos/minimización, login fallido,
rotación/logout, redacción y traza de consulta, retención, append-only,
rechazo de la consulta global para usuarios no ADMIN, autorización ADMIN del
router, revocación administrativa (incluida invalidación del access token y
refresh token) y registro de la acción. La aprobación de producción, Log
Analytics y el tratamiento de históricos siguen sujetos a DEC-08/RNF-PRV-01.

## Regresiones focalizadas de salud operacional — 3 de noviembre de 2026, 19:40 -03:00

Se añadieron cinco regresiones a `tests/test_ops.py`: heartbeat vencido seguido
de recuperación; health check HTTP inaccesible; latencia p95 exactamente en el
umbral de 800 ms y sobre él; pérdida de conexión a Redis; ausencia de workers
Celery; y profundidad de cola en 500 (operativa) y 501 (degradada). Se comprobó
además que, con los workers activos, una API inaccesible se clasifica `caido`
sin marcar como caído al worker. Las cinco funciones se ejecutaron de forma
aislada en el contenedor backend y pasaron.

La suite estándar no pudo arrancar porque su `conftest` necesita lanzar
PostgreSQL mediante Docker desde dentro del contenedor, donde el cliente de
Docker no está disponible. Este resultado no representa una ejecución completa
de `test_ops.py`. No se inició ningún servicio de la pila; Compose permanece
detenido. Siguen pendientes las pruebas de pérdida de Redis/worker,
recuperación distribuida real, umbrales de riesgo de clientes y proveedores
externos.

## Despliegue local de procesos programados — 3 de noviembre de 2026

**Registro histórico — 3 de noviembre de 2026:** se aplicó en ese momento la
migración de esquema 12, que ajustaba el cron de `reportes_programados` a cada
minuto. El migrador confirmó versión 12 en ese entorno. Esta referencia describe
solo ese corte; el código vigente requiere esquema 26. La migración v26 y las
20 pruebas que fallaron en la suite completa inicial del 29-11 pasaron en una
ejecución focalizada sobre PostgreSQL temporal (20/20); después, la suite
completa se repitió y pasó 565/565. Ninguna de esas ejecuciones modificó la BD
Compose. La BD Compose de
desarrollo ya había reportado esquema 26 en una comprobación de solo lectura.
En esa ejecución se reconstruyeron y levantaron API, worker, Celery Beat y web;
PostgreSQL y Redis también quedaron activos durante la comprobación.

Evidencia de funcionamiento distribuido: API `/health` y la página
`/ops/sistemas` respondieron HTTP 200; Celery Beat despachó `ops-heartbeat` y
`ops-reportes_programados` por Redis y el worker los procesó. El historial de
`ops_job_runs` mostró como `ok` las corridas `4477` (heartbeat, 6 componentes
sondeados), `4476` y `4478` (reportes programados, 0 reportes pendientes).
La base expuso la programación esperada para los seis procesos operativos y
reportes cada minuto.

Validación del código asociada: 124 pruebas aprobadas en las suites de
operaciones, reportes, esquema, semillas demo y configuración/arranque; build
de producción del frontend exitoso; `docker compose config --quiet` válido.
Persistió una advertencia no bloqueante de deprecación de Starlette/httpx.

Tras la comprobación, a solicitud del usuario se ejecutó `docker compose stop`.
Al cierre de esta nota, API, worker, Beat, web, PostgreSQL y Redis están
detenidos; los contenedores y volúmenes de datos se conservaron. Los contenedores
antiguos de proxy y ngrok ya estaban detenidos y no se modificaron. Para
reactivar la pila local, ejecutar `docker compose up -d` desde `BASE/app`.

## Gestión de cuentas e impersonación ADMIN — 15 de octubre de 2026, 13:55:03 -03:00

Se añadió `/gestion-cuentas` al portal, con listado paginado de cuentas de la
empresa, búsqueda, cambio de alcance permitido y activación/desactivación. La
la invitación de cuentas nuevas y su activación están implementadas. El endpoint
crea el usuario dentro del mismo `company_id`, asigna `company` o
`contract_admin` y envía el enlace por SMTP cuando está configurado. `/reset`
permite establecer la contraseña mediante el token de un solo uso; si falla el
SMTP, la respuesta informa `email_enviado=false` sin exponer el token.
La transferencia de una cuenta existente entre empresas sigue pendiente.

Durante «Ver como empresa», ADMIN vuelve a ver el panel de responsables de
contrato y la entrada de perfil abre el perfil de la empresa, no el perfil
personal de ADMIN. El perfil permite editar razón social y correo; RUT y estado
son de solo lectura. Se restaura la conversión de cualquier cuenta `company`,
incluida la inicial, a `contract_admin` cuando queda al menos otro usuario
`company` activo. Se conserva `ULTIMO_ADMINISTRADOR` para evitar dejar la
empresa sin administrador. El selector ofrece cuentas `company` y
`contract_admin`, con confirmación doble al reducir el alcance; los encargados
existentes siguen pudiendo reasignarse entre contratos.

**Validación:** `npm run build` pasó y generó 25 rutas. Comando de regresión:
`python -m pytest tests/test_auth.py tests/test_tenants.py -q`; resultado
**71/71** en PostgreSQL temporal, incluida la conversión de la cuenta inicial
cuando queda otro administrador y el bloqueo cuando sería el último.
API y web se reconstruyeron con Docker Compose. En navegador ADMIN impersonando
se verificaron la
visibilidad del panel de responsables y el perfil de empresa. No se completó
una comprobación visual posterior a la restauración del filtro de candidatos.
La validación no acredita el flujo de invitación de cuentas
existentes ni cambia los requisitos legales/de seguridad de DEC-08. Persiste
un warning externo de compatibilidad `starlette.testclient` + `httpx`.

## Validación ejecutada — 14 de octubre de 2026

Se ejecutó la suite completa del backend con PostgreSQL temporal en Docker y
se obtuvo resultado verificado:

- Comando: `cd "BASE/app/backend"; python -m pytest -q`
- Resultado: **399 pruebas aprobadas, 0 fallidas**
- Warning residual: **1** de compatibilidad del stack `starlette.testclient` + `httpx`

Esto confirma que la infraestructura de pruebas, la migración del esquema y la
API siguen funcionando en conjunto, sin regresiones funcionales en la suite
backend actual. La advertencia residual no bloquea la ejecución, pero sí debe
revisarse en la evolución del stack cuando se actualice FastAPI/Starlette.

## Reportes en el portal de empresa — 14 de octubre de 2026

Se agregó `/reportes` y su entrada al menú del portal de empresa, usando las
APIs existentes de reportes, exportaciones y programaciones. La interfaz
incluye generación con filtro de contrato/período, historial paginado con
actualización de estados, descarga de reportes listos y gestión de reportes
programados. Los seis tipos disponibles, incluida la matriz de cumplimiento,
ofrecen PDF y CSV en generación, exportación y programación. Los PDF incluyen
marca, metadatos de empresa/contrato/período, recuento de registros, tabla
multipágina con encabezados repetidos y pie con número de página. Para
compatibilidad con el enum de base de datos, CSV se guarda usando el valor
histórico `excel` y se distingue con un parámetro; la API lo devuelve como CSV.
La entrada no se muestra a `contract_admin`, y la API también deniega el acceso
a sus reportes consolidados.

**Validación ejecutada:** `npm run build` en `BASE/app/frontend`, correcto;
Next.js generó la ruta `/reportes` y completó el chequeo de tipos. La suite
backend del mismo corte quedó validada con PostgreSQL temporal. La generación
PDF se probó a nivel de implementación y ejecución real de la API con los
requisitos del entorno; la advertencia residual que queda es de stack y no de
lógica de negocio. La implementación de interfaz no cierra por sí sola las
brechas generales de autorización, auditoría o minimización de exportaciones,
pero sí ya está integrada y verificada junto con la API principal.

## Revisión de cumplimiento ADMIN — 13 de octubre de 2026

Se revisaron la documentación y el código de las ocho prioridades ADMIN. La
estimación de avance funcional resultante es **67%**, como promedio simple y
con igual peso por prioridad: Dashboard global 75%; Gestión global de empresas
90%; Buscador global 55%; Métricas SaaS 60%; Alertas y salud de clientes 70%;
Usuarios, roles y permisos 70%; Auditoría y trazabilidad 50%; Seguridad y
aislamiento 62%.

Esta cifra es una estimación de cobertura funcional, no un porcentaje de
pruebas aprobadas, cumplimiento validado ni preparación para producción. No se
ejecutaron pruebas automatizadas, build ni recorrido visual como parte de esta
revisión. No se asigna porcentaje de preparación productiva: continúan abiertos
los bloqueos P0 de DEC-08, permisos granulares por categoría/recurso,
auditoría integral y demostración de aislamiento/mínimo privilegio en un
entorno equivalente a producción. El fundamento y los criterios pendientes se
detallan en `RESUMEN_REQUISITOS_ADMIN.md` y `GAP_ANALYSIS.md`.

## Mejoras de consola ADMIN — 13 de octubre de 2026

Se registran los siguientes cambios implementados desde el corte anterior:

- Empresas (cuentas) muestra industria y estado de cuenta (al día, en riesgo,
  moroso o no aplica); el detalle permite consultar perfiles y responsables de
  contrato.
- Salud de clientes reúne indicadores de uso/adopción, usuarios por plan e
  industria y riesgos en secciones plegables con explicación contextual.
- El buscador despliega sus resultados mediante un botón por categoría; se
  conservan filtros seleccionables y fichas.
- Los gráficos/indicadores tienen ayudas explicativas sobre cálculo y
  significado.
- Los cambios ADMIN de rol, empresa o contrato presentan consecuencias y
  requieren motivo; la auditoría registra actor, motivo y valores
  anteriores/nuevos, e invalida las sesiones del usuario.
- Durante la impersonación, la navegación ofrece «Volver a consola interna».
  No se implementó una sección general de Ajustes para precios o métricas
  financieras.

**Validación disponible:** el build del frontend pasó durante el cambio de
permisos; después de reconstruir los contenedores API/web, `/health` y
`/ops/accesos` respondieron HTTP 200. Esas comprobaciones acreditan compilación
y disponibilidad de las rutas, no la aceptación de todos los recorridos o
datos. Se añadieron pruebas backend para los cambios de identidad/permisos,
pero no se pudieron ejecutar entonces porque `pytest` no estaba disponible en
el entorno; por tanto, la auditoría y la invalidación deben verificarse con
esas pruebas antes de dar el flujo por cerrado. La regresión 247/247 descrita
abajo corresponde a contratos/esquema/documentos y no cubre por sí sola estas
mejoras recientes.

## Incidente — error de renderizado en Alertas — 8 de octubre de 2026

La consola del navegador reportó React #31 con un objeto que contiene los
campos completos de `Alerta`. El síntoma coincide con una respuesta antigua de
`GET /alertas/resumen` que devolvía una alerta en `activas` en lugar de un
contador numérico. El endpoint actual calcula `activas` con `COUNT`; la
regresión `test_resumen_de_alertas` verifica que la respuesta conserve los seis
contadores esperados y pase con datos de prueba.

La pantalla valida ahora en tiempo de ejecución el formato del resumen y
muestra un error recuperable si el servidor devuelve una estructura
incompatible, evitando que React intente renderizar el objeto. `npm run build`
completó correctamente. Para que la protección llegue al entorno que presenta
el error, se debe reconstruir y reiniciar/desplegar el frontend correspondiente;
si el API desplegado aún entrega el formato antiguo, también se debe actualizar
el backend.

## Décima entrega — ciclo de contratos y diálogos de confirmación — 8 de octubre de 2026

Se implementó la separación entre estado operacional del contrato y ciclo
`activo`/`desactivado`/`finalizado`; desactivación, finalización y restauración
exigen motivo y dejan actor, fecha y transición en actividad. El borrado físico
de contratos desde la API ordinaria queda deshabilitado. Se incorporaron vistas
Activos e Histórico, preservación de relaciones, exclusión del histórico de
conteos operacionales y alertas, bloqueo de cambios sobre expedientes históricos
y recálculo de vencimientos al restaurar. Una revisión IA en cola se cancela si
el contrato ya fue archivado.

Las acciones de alto impacto usan doble confirmación y las capturas de motivo,
errores, cambios de responsables, rechazo de empresas, revocación/reactivación,
eliminación de eventos y acceso a documentos usan diálogos con contexto claro.
No quedan llamadas a `window.confirm`, `window.prompt` o `window.alert` en las
pantallas frontend revisadas.

`npm run build`: **salida 0**, compilación optimizada, chequeo de tipos y 23
rutas completados. `python -m compileall -q app`: **salida 0**. La regresión
backend focalizada de ocho archivos pasó **247/247 pruebas**, incluido
`test_esquema.py`, en PostgreSQL efímero. Se verificaron transiciones y motivos,
auditoría con actor, lectura histórica acotada, denegación de mutaciones de
requisitos/plantillas/Carpeta de Arranque en contratos archivados, `contract_admin`
sin permiso de transición, ADMIN con `X-Company-Id`, y exclusión/recreación de
alertas vencidas al archivar/restaurar. La prueba de ciclo y el resumen de alertas
se repitieron tras los últimos cambios: **2/2 aprobadas**; este resultado se
superpone a la regresión de 247 y no se suma.

Durante la regresión se corrigió también `GET /alertas/resumen`: el campo
`activas` devolvía una fila de alerta en vez de un contador.

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest tests/test_contratos.py tests/test_esquema.py tests/test_documentos.py tests/test_sujetos.py tests/test_tenants.py tests/test_operacion.py tests/test_reportes.py tests/test_ops.py -q -p no:cacheprovider --tb=short
```

La ejecución usó la imagen existente `app-api` con Python 3.12, sin red, con el
código montado en solo lectura y base temporal; no se migró ni reinició la base
habitual. Persisten advertencias de clave JWT corta en fixtures, cliente de
pruebas obsoleto y `distinct()` en requisitos/reportes. No se ejecutó la suite
backend completa. RF-CLI-02 y DEC-12 quedan **implementados con validación
focalizada; aceptación integral pendiente**. Restan recorrido visual, pruebas
API→Redis/Celery distribuido, más casos de procesos asíncronos y validar la
migración 11 en el procedimiento de despliegue antes de usar la versión nueva
de API/worker con datos habituales.

## DEC-01/02 — permisos ADMIN y alcance del buscador — 7 de octubre de 2026

**DEC-01 acordada:** ADMIN realiza operaciones ordinarias y consulta agregados.
El acceso a datos sensibles requiere permiso específico, motivo y alcance
limitado por recurso/tiempo; deben auditarse concesión, uso y revocación. Se
impide desactivar, revocar o degradar al último ADMIN activo.

**DEC-02 confirmada:** el buscador conserva cinco categorías (empresas,
contratos, personas, equipos y usuarios), excluye administradores de plataforma
y usuarios sin empresa —gestionados desde sus vistas específicas— y no presenta
documentos ni contenido documental en las fichas.

Estas son decisiones funcionales; no prueban que la autorización granular, las
exclusiones en todas las rutas ni las guardas del último ADMIN estén
implementadas y validadas. Esas comprobaciones siguen pendientes en servidor.

## DEC-03 — universos de adopción y métricas — 7 de octubre de 2026

Se acordó separar solicitudes de registro (embudo, incluyendo pendientes y
rechazadas), empresas aprobadas en el período (adopción) y clientes activos
(empresa aprobada con suscripción activa o trial). La aprobación no equivale a
ser cliente pagador/activo. Las cuentas habilitadas deben distinguirse de
usuarios con actividad. Cada indicador debe mostrar definición, período,
universo, denominador cuando aplique y zona horaria; MRR y crecimiento
comercial quedan en Métricas SaaS.

Se precisó que DAU/WAU cuenta usuarios únicos de empresas con actividad humana,
excluye ADMIN de plataforma y eventos automáticos, y usa `America/Santiago`
para los límites de día y semana. El tratamiento de empresas con pagos
atrasados y otros estados no estándar de suscripción queda pendiente de
validación con el cliente. Los acuerdos de definición no validan los cálculos
actuales; se requieren pruebas con datos conocidos.

## DEC-04 — umbrales de riesgo e inactividad — 7 de octubre de 2026

Se acordaron como umbrales iniciales, revisables: acreditación bajo 70% para
empresas aprobadas con documentos obligatorios evaluables; tres o más
documentos requeridos faltantes/vencidos dentro de un mismo contrato; y 30 días
sin actividad humana registrada para una empresa aprobada que tenga usuarios
habilitados. Se excluyen eventos automáticos del cómputo de inactividad. Sin
usuarios, sin documentos evaluables o con datos insuficientes son estados
explícitos, no indicadores de salud ni riesgos con valor cero.

Los umbrales iniciales se implementaron y se validaron en RF-SAL-01 con casos
focalizados de límite y universo. El alcance aprobado resume las listas con
top 25 contratos y top 50 alertas, mostrando sus totales exactos y sin
paginación. La inactividad por eventos no equivale a duración real de uso; esta
se mide por separado mediante RF-MET-02 y su telemetría de sesión.

## DEC-05 — medición de tiempo activo — 7 de octubre de 2026

Se acordó emitir un heartbeat cada 60 segundos solo mientras la sesión esté
autenticada, la pestaña visible y haya interacción reciente. El tiempo debe
pausarse después de cinco minutos sin actividad. El intervalo reduce el costo
de señalización frente a intervalos más frecuentes sin tratar la señal como
medición continua exacta.

Se acordó guardar un registro por sesión lógica y agregados diarios por
empresa/usuario, sin almacenar cada heartbeat como evento individual. Los
registros de sesión y los agregados por usuario son identificables: retención
propuesta de 90 días; solo agregados no identificables por empresa podrían
conservarse hasta 12 meses, sujetos a revisión y aprobación de DEC-08.

Se decidió que la métrica principal sea minutos activos medidos divididos por
usuarios únicos con actividad medida en el período; no se añadirá duración
promedio por sesión. El período exacto y el tratamiento de sesiones simultáneas
siguen pendientes. La población de usuarios de empresas excluye ADMIN de
plataforma según DEC-03. La estimación actual no debe presentarse como
telemetría real.

## DEC-09 — contrato de error del motivo documental (cerrada) — 7 de octubre de 2026

Se decidió conservar el comportamiento actual por compatibilidad; no se cambia
la API ni se unifican las respuestas. El parámetro ausente o la longitud
original fuera de 12–240 caracteres se rechaza con HTTP 422. Si la longitud
inicial está dentro del rango, pero después de quitar espacios el motivo queda
bajo 12 caracteres, se rechaza con HTTP 400 y código `MOTIVO_REQUERIDO`.

La evidencia de la primera entrega documenta ambas ramas: motivo ausente/corto
rechazado por validación inicial y un motivo de doce espacios rechazado tras
normalizar. También se valida que la descarga cruzada con motivo válido llega
al control de pertenencia y responde 404. Se cierra la decisión de producto
para el contrato vigente; cualquier cambio futuro requiere decisión nueva y
pruebas de compatibilidad.

## DEC-10 — aislamiento contractual y RLS — 7 de octubre de 2026

Se acordó que la autorización del acceso por contrato en la API y las
credenciales de base de datos de mínimo privilegio son obligatorias. RLS
contractual podrá añadirse como defensa en profundidad si el contrato activo
puede establecerse en la base de forma confiable y se prueba correctamente con
API, workers, ADMIN, reportes agregados y conexiones reutilizadas. Si esa
propagación no puede hacerse de forma segura, no se debe activar RLS contractual
de manera parcial o con un contexto que el cliente pueda falsificar; los
controles de API siguen siendo obligatorios.

Esta es una decisión de diseño, no por sí misma evidencia de implementación.
El 14-11-2026 el usuario confirmó para RNF-SEG-01 la validación en el entorno
destino de roles separados, RLS efectivo con roles de runtime, denegaciones
entre empresas/contratos y secretos externos. También confirmó que RLS
contractual no se adoptó o, si se adoptó, sus pruebas SQL directas pasaron.
RNF-SEG-01 queda IV/100%; RF-SEG-01 conserva su validación parcial de la matriz
completa de operaciones.

## DEC-03 — clasificación comercial de clientes — 8 de octubre de 2026

Se acordó contar como cliente activo solo a una empresa aprobada con suscripción
activa o trial. `past_due` se muestra por separado como pago atrasado; estados
como pausada, incompleta, impaga, cancelada o desconocida se muestran como
«otro estado/no activo». Ninguno de esos estados cuenta como cliente activo.
La decisión funcional no valida los cálculos ni las fuentes comerciales.

## DEC-05 — período y sesiones concurrentes — 8 de octubre de 2026

El promedio de minutos activos por usuario único permite seleccionar día,
últimos 7 días, últimos 30 días o mes calendario, usando límites de días
calendario en `America/Santiago`: hoy; hoy y los 6 días previos; hoy y los 29
días previos; o el mes calendario local. Si una persona tiene sesiones
concurrentes, se suman sus minutos aunque superen el tiempo de reloj: una hora
activa simultánea en dos sesiones computa dos horas de actividad de sesión para
esa persona. El denominador continúa siendo usuarios únicos con actividad.
La definición se complementa con la aceptación posterior del usuario: cuentan
clic, teclado, toque y scroll; no cuentan movimiento del puntero ni foco por sí
solos. Se tolera un intervalo de heartbeat perdido, con un máximo de 120 segundos
acreditables; una brecha mayor no se reconstruye. El login crea una sesión, la
rotación de refresh conserva su ID, un login/dispositivo nuevo crea otro y las
pestañas que comparten sesión no duplican tiempo. En Salud de clientes se
presenta el promedio medido como única métrica de duración; se retiró la
duración promedio estimada por sesión. Sin usuarios medidos: N/A y 0 usuarios; con
usuarios medidos y cero segundos: 0 minutos.

### Implementación y validación focalizada — RF-MET-02

- La migración 20 agrega sesiones lógicas, agregados diarios identificables por
  usuario y agregados diarios no identificables por usuario para cada empresa,
  con RLS y los límites de retención conectados a `ops_retencion`.
- El JWT incluye `sid`; el heartbeat requiere usuario aprobado/activo y un
  refresh token vigente no revocado. La interfaz solo envía señales con la
  pestaña visible y dentro de cinco minutos desde interacción confiable; el
  backend deduplica señales de pestañas compartidas y acredita como máximo dos
  minutos.
- `GET /admin/stats/active-usage` devuelve únicamente agregados globales, con
  ventanas de hoy, 7 días, 30 días y mes calendario de Santiago. La respuesta
  usa una función SQL de agregación que no expone filas identificables a ADMIN,
  y distingue denominador cero (`null`, mostrado como N/A) de minutos cero con
  usuarios medidos.
- `tests/test_session_activity.py`, `tests/test_auth.py::test_refresh_rota_el_token`,
  `tests/test_esquema.py` y `tests/test_privacidad.py`: **28 aprobadas** en
  PostgreSQL temporal. Se cubren
  rotación, cierre/revocación, ADMIN excluido, pestañas/sesiones simultáneas,
  brechas de señal, períodos calendario, N/A/cero, retención y migración
  repetible.
- `npm run build` en el frontend: **aprobado**. Queda pendiente la revisión
  visual del nuevo indicador en Salud de clientes y aplicar/verificar la
  migración en el entorno destino antes de desplegar.

## DEC-11 — exportación de datos de negocio y archivos — 8 de octubre de 2026

Se precisó que la exportación ADMIN puede abarcar datos estructurados de una
empresa, contrato, persona o equipo e incluir los archivos documentales
asociados. Se acordó el formato ZIP con CSV y documentos organizados por
carpetas; las relaciones se incluyen por defecto y se pueden desmarcar
categorías. Toda exportación requiere motivo, debe entregarse para descarga
inmediata y no conservarse una vez transferida; las generaciones incompletas o
fallidas deben limpiarse. No se incluyen contraseñas, tokens, secretos ni
credenciales. Cada entidad/archivo debe respetar autorización y alcance; la
solicitud, generación, resultado y transferencia deben distinguirse y
auditarse.

No se fijan límites funcionales de filas ni tamaño: se intentará incluir todo
el alcance autorizado. Se acordó un CSV por tipo de entidad bajo `/datos` y
documentos bajo `/archivos/<tipo>/<id>/`, con nombre original saneado y ruta
registrada en el CSV correspondiente para evitar duplicar el mismo archivo.
Si la generación falla, se cancela completa, se elimina el paquete incompleto y
se informa el error; no hay reintento automático, pero el actor puede iniciar
uno nuevo. Falta validar viabilidad técnica ante volúmenes grandes, además de
probar autorización y transferencia. Esta decisión funcional no demuestra
implementación ni validación, y la exportación no sustituye los respaldos de
RNF-REC-01.

## RF-AUD-03 — implementación y evidencia — 18 de noviembre de 2026

Se agregó el flujo ADMIN independiente `POST /api/v1/admin/exports/data`.
Produce ZIP con CSV por categoría y documentos asociados, valida la pertenencia
del recurso a la empresa y aplica el alcance a filas y registros de actividad.
Incluye motivo obligatorio, saneamiento de nombres, exclusión de columnas
sensibles, lectura de blobs por fragmentos, soporte ZIP64 y eliminación del
temporal ante éxito/fallo. El respaldo administrativo DEC-14 no se reutiliza y
sigue excluyendo documentos.

La auditoría separa solicitud, generación y respuesta HTTP completada. Este
último resultado acredita que el servidor terminó de enviar la respuesta; no
demuestra que el usuario guardó el archivo. La API documental registra lectura
de metadatos permitida/denegada y emisión de URL SAS; emitir la URL tampoco
acredita la descarga del blob.

Pruebas focalizadas ejecutadas después de los cambios:

```powershell
python -m pytest -q tests\test_admin_exports.py tests\test_documentos.py
```

Resultado: **46 aprobadas, 0 fallidas**, con un warning no bloqueante de
Starlette/httpx. La regresión
`test_exporta_actividad_de_entidades_relacionadas_al_contrato` incluye la
actividad del requisito y de la plataforma global asociada al contrato, y
excluye la actividad de otro contrato de la misma empresa.

La comprobación sintética de volumen pasó **2/2**:

- archivo documental de **60 MiB**, leído en bloques sin usar la lectura
  completa del almacenamiento;
- exportación de **10.000 filas de actividad** con el conteo verificado en
  CSV y manifiesto.

La suite backend completa anterior (`python -m pytest -q`) tardó **20 min 44 s**:
**517 aprobadas y 3 fallidas**. Las tres fallas estaban en
`tests/test_esquema.py`: las rutas desde versiones 7, 8 y 11 omitían las
migraciones 21 y 22, y las pruebas simulaban esquemas antiguos conservando la
columna `password_reset_tokens.uso`.

La corrección añadió las migraciones 21 y 22 a esas rutas y ajustó las pruebas
para retirar el efecto de esas migraciones al simular una versión anterior.
Después del cambio, `python -m pytest tests\test_esquema.py -q` pasó **18/18**
en PostgreSQL temporal (91 s; un warning no bloqueante de Starlette/httpx).
La repetición completa del 29-11 pasó **565/565** después de esas correcciones;
el resultado histórico 517/3 no describe el estado validado actualmente. Sigue
pendiente validar las extensiones reales `citext`/`pg_trgm` y conservar
evidencia reproducible del entorno de entrega.

RF-AUD-03 queda **IV/100% para el alcance funcional local validado**. Esto no
certifica tamaños arbitrarios ni el entorno de producción. El fallback de
navegador sin File System Access API usa Blob y puede mantener el ZIP completo
en memoria. La respuesta HTTP completada no demuestra que el usuario guardó el
archivo; la emisión de URL SAS tampoco acredita la descarga del blob.

## DEC-12 — ciclo de vida de contratos — 8 de octubre de 2026

Se acordó reemplazar la eliminación física como acción ordinaria por estados
diferenciados: **desactivado** para una pausa temporal y **finalizado** para el
cierre del contrato. Ambos se conservan en una sección histórica de solo
lectura y pueden restaurarse al estado operativo, sin perder contrato,
trabajadores, equipos, documentos, requisitos ni historial. Las transiciones
deben registrar actor, fecha y estado anterior/nuevo.

Las fechas de vencimiento continúan avanzando mientras el contrato está en
histórico. Al restaurarlo, se recalcula el estado vigente y se generan solo las
alertas/notificaciones aún aplicables, sin reproducir individualmente avisos
atrasados. `company` puede gestionar sus contratos y ADMIN hacerlo
globalmente; `contract_admin` solo consulta el histórico dentro de su alcance.
Desactivación, finalización y restauración exigen motivo y deben auditar actor,
fecha, motivo y estado anterior/nuevo. Implementación y validación siguen
pendientes.

## DEC-13 — solicitud de vinculación de cuenta a otra empresa — 8 de octubre de 2026

**Propuesta pendiente de aprobación del cliente:** permitir que una cuenta
`company` o `contract_admin` solicite vinculación a otra empresa con una
justificación. La solicitud queda bloqueada hasta autorización explícita de
ADMIN; no cambia `company_id`, membresía ni permisos mientras espera. Deben
auditarse la solicitud, la justificación y la decisión.

**Alternativa recomendada, aún no aprobada por el cliente:** transferencia de
la cuenta, sin membresía simultánea. La persona titular debe aceptar primero;
después ADMIN revisa y decide. Ambas etapas deben completarse dentro de los 14
días desde el envío. Solo tras ambas aprobaciones se cambiaría la empresa; se
retiraría el acceso a la empresa de origen y no se heredarían permisos de
contratos en destino, que deberían asignarse expresamente. Hasta entonces no
cambia empresa ni permisos; un rechazo o expiración no transfiere la cuenta.
El esquema actual tiene un único `company_id` y `contrato_id` por usuario. La
propuesta no autoriza por sí misma el cambio ni acceso multiempresa. No se ha
implementado ni validado el flujo.

## Respaldos y exportaciones ADMIN — 3 de noviembre de 2026

Se incorporó `/ops/respaldos` para consultar la programación e historial,
solicitar un respaldo, descargar/verificarlo, confirmar una restauración y
exportar conjuntos administrativos. El backend usa paquetes cifrados de
PostgreSQL y almacenamiento local, retención de ocho copias, horario semanal
domingo 02:00 `America/Santiago`, verificación previa en una base aislada y
copia previa antes de sustituir la base. ZIP contiene CSV+JSON de tablas
allowlist; el PDF presenta un informe ejecutivo-operativo con KPI y tendencias
SaaS, dashboard de cumplimiento, salud de clientes, gráficos vectoriales y
tablas de usuarios, planes, contratos, disponibilidad, incidentes, procesos y
actividad. Incluye la fecha/hora ISO exacta con zona `America/Santiago`; la
generación real autenticada produjo un PDF de 16 páginas. No es una captura
estática de pantalla. Se excluyen secretos, credenciales, claves JWE/vault y
archivos/documentos. El job queda pausado
hasta configurar la clave externa; reanudarlo o ejecutarlo manualmente sin
configuración se rechaza. En producción la URL de mantenimiento para
restauración es distinta de la URL de lectura del backup y no se entrega al
worker.

Actualización RNF-REC-01 — 4 de noviembre de 2026:
- `test_admin_backups.py`: **11 aprobadas, 0 fallidas**.
- Se incorporó trazabilidad de inicio, éxito y fallo de restauración.
- La restauración devuelve `rpo_seconds` y `rto_seconds` medidos.
- La prueba de cálculo de RPO verificó el tiempo transcurrido desde la creación del respaldo.
- RNF-REC-01 pasa a 100% para el ciclo funcional local.
- Se acreditó creación cifrada, descarga `.acb`, eliminación, importación,
  verificación y restauración mediante Compose local.
- Pendientes productivos: objetivos RPO/RTO acordados, recuperación ante
  pérdida total, almacenamiento externo y pruebas periódicas.

Validación ejecutada: 54/54 pruebas aprobadas en
`test_admin_backups.py`, `test_esquema.py` y `test_ops.py`; se verificó control
ADMIN, confirmación exacta, exportación ZIP/PDF y columnas excluidas, cifrado y
detección de alteración, protección CSV contra fórmulas, migración/esquema y
registro de procesos. `npm run build`, compilación de módulos Python y
`docker compose config --quiet` finalizaron correctamente. En esta actualización histórica
se reconstruyeron y desplegaron los contenedores API y frontend; el build
frontend pasó, el esquema Compose informa versión 13 y la descarga autenticada
final del PDF retornó HTTP 200, 16 páginas y metadata con timestamp exacto
`2026-11-03T19:03:42-03:00` (`America/Santiago`). No se pudo ejecutar pytest
desde el Python del host porque no tiene SQLAlchemy instalado; la validación
focalizada del PDF se hizo contra el API activo.

Sí se ejecutó el ciclo real con PostgreSQL `pg_dump`/`pg_restore` y restauración
local. Aún faltan la recuperación ante pérdida total, objetivos RPO/RTO
aprobados y operación de almacenamiento externo. El esquema 13 ya está
aplicado y Compose local permanece levantado. No se configuró la clave de
cifrado, por lo que la programación se mantiene pausada y no se generó un
respaldo real. `STORAGE_BACKEND=azure` no es compatible con esta primera
implementación; antes de habilitarla en Azure hace falta un adaptador de
respaldo de Blob aprobado y validado.

## Autoconcesión para exportar CSV + JSON — 15 de noviembre de 2026

La pantalla `/ops/respaldos` permite elegir todas las empresas o una empresa
específica para el ZIP CSV + JSON. Al descargar, crea una autoconcesión de tipo
`exportacion` para el ADMIN autenticado, registra el motivo, envía el
`X-Access-Grant` en esa petición y solicita la revocación al terminar la
transferencia al navegador. La concesión expira en una hora como límite de
seguridad si la revocación falla; la interfaz informa el fallo. El motivo se
mantiene obligatorio (12–240 caracteres).

El alcance por empresa filtra `companies` y las tablas con `company_id`, e
incluye solamente los catálogos globales `planes` y `ops_componentes`; omite
tablas globales de métricas y procesos. El paquete contiene CSV y JSON por
tabla y `manifest.json`; siguen excluidos credenciales, columnas sensibles y
archivos/documentos. El PDF ejecutivo no usa esta concesión, permanece global
y agregado, y el selector de alcance no lo modifica.

Validación ejecutada:
- `tests/test_admin_backups.py`: **20 aprobadas, 0 fallidas**. Incluye
  autorización obligatoria, rechazo de concesión ordinaria, revocada y
  expirada, alcance global/empresa, exclusión de datos de otra empresa,
  salidas CSV/JSON y columnas sensibles.
- Regresión combinada `test_admin_backups.py`, `test_admin_busqueda.py` y
  `test_privacidad.py`: **59 aprobadas, 0 fallidas**.
- `npm run build`: compilación de producción y comprobación de tipos aprobadas.
- El usuario confirmó el recorrido manual global y por empresa y la auditoría
  correcta, así como la concesión en vista de empresa con acceso a personal y
  documentos. No se realizó una prueba del despliegue productivo; RF-SEG-02
  conserva su estado PAR/95% por los pendientes restantes.

> **BLOQUEO P0 — PRIVACIDAD ANTES DE PRODUCCIÓN CON DATOS REALES:** DEC-08 quedó acordada como política interna funcional el 09-11-2026. El usuario confirmó el 18-11-2026 que desarrollo/pruebas usan solo datos simulados, por lo que DEC-08 queda no aplicable a esos entornos. Para producción con datos reales siguen pendientes la evidencia operativa de retención (incluidos logs Azure), la revisión documentada de históricos y la validación contractual/legal por el responsable de Producción.

## Evidencia requerida para cerrar RNF-PRV-01 y evaluar el bloqueo

Registrar en esta validación (o enlazar evidencia):

- evidencia de la migración 16 aplicada (reportada por el usuario como verificada el 09-11-2026 a las 23:33);
- ejecución local `ok` de `ops_retencion` reportada el 10-11-2026 a las 00:18:52 (0 filas podadas; adjuntar o enlazar registro de ejecución);
- evidencia de la regla de retención de 90 días de Log Analytics, pendiente;
- inventario/revisión de registros anteriores a la fecha efectiva, con alcance, resultado e integridad, pendiente;
- validación de aplicabilidad contractual/legal por el responsable de Producción; la confirmación de datos simulados solo cubre desarrollo/pruebas;
- evaluación GO/NO-GO de producción separada, con fecha y responsables.

## Decisión de trazabilidad de incidentes (DEC-06) — 7 de octubre de 2026

Se acordó que los incidentes deben conservar contexto útil para investigar qué
ocurrió y dónde: componente/proceso, operación, momento, resultado/error e
identificador de correlación cuando estén disponibles. La incidencia se asocia
a una empresa solo con evidencia verificable; si no se conoce el alcance, se
presenta como global o indeterminado y no se infiere qué clientes fueron
afectados. La política de minimización, acceso y retención queda vinculada a
DEC-08. Esta es una decisión funcional, no una prueba de que el sistema actual
ya persista o correlacione todos esos campos; implementación y validación
operacional siguen pendientes.

## Antecedente histórico de DEC-08 — propuesta del 7 de octubre de 2026

Esta fue la propuesta inicial y queda reemplazada por la decisión funcional del
09-11-2026 registrada en el SRS. Se conserva aquí como historial documental,
no como política vigente.

La regla vigente es: auditoría 12 meses, logs técnicos 90 días, telemetría
identificable 90 días y métricas agregadas no identificables 12 meses; aplicar
hacia adelante y revisar históricos antes de producción. Una URL emitida no
demuestra que el archivo se haya transferido.

## Búsqueda global y catálogo de referencias — 7 de octubre de 2026

La barra admite varios términos parciales separados por espacios; todos deben
coincidir con campos de un mismo resultado o con el nombre de su empresa. Por
ejemplo, una búsqueda puede combinar marca, prefijo de patente, tipo de equipo
y empresa. El explorador plegable ofrece empresas, cargos, contratos, tipos y
marcas de equipo; sus valores se activan o desactivan y se muestran como chips
removibles en la barra, combinados con el texto libre. Se muestran hasta 100
valores por categoría dinámica. El usuario del proyecto confirmó que los
resultados revisados no muestran datos sensibles; el catálogo solo entrega
nombres/categorías de referencia, nunca RUT o correo.

`test_admin_busqueda.py`: **25 aprobadas, 0 fallidas**, incluyendo el catálogo y
la combinación de marca, patente, tipo y empresa en la misma búsqueda, además
de la forma no sensible de la respuesta del catálogo. El build frontend de
producción compiló y verificó tipos. No se hizo un recorrido visual manual de
la selección/deselección de chips; esa validación queda pendiente.

## Registro y aprobación de empresa — 7 de octubre de 2026

Según la verificación manual informada por el usuario del proyecto, el
formulario de registro crea la empresa y el usuario inicial en estado pendiente.
La cuenta espera la autorización de ADMIN; al aprobarla, la empresa y el usuario
quedan aprobados y el usuario conserva el rol `company`. Este flujo corresponde
a RF-EMP-02 del SRS v0.24.

El usuario también confirmó que la aprobación queda auditada como una
actualización, con la descripción exacta
`Cuenta approved por administrador , verificado por mi parte`.

La evidencia registrada cubre el camino normal de creación y aprobación,
incluida la categoría y descripción de ese evento. No documenta una prueba
manual del rechazo, motivo, aprobación/rechazo repetidos, ni una regresión
automatizada específica de estos casos; se mantienen como pendientes de
validación.

## Perfil personal de ADMIN en la consola interna — 4 de noviembre de 2026

Se añadió la ruta pública `/admin/perfil`, implementada internamente en
`app/ops/perfil/page.tsx`. La vista permite consultar y editar nombre/correo,
y cambiar la contraseña verificando la contraseña actual. Usa `GET /api/v1/auth/me`
y `PATCH /api/v1/auth/me`; el cliente compartido conserva el refresh token de la
sesión. El sidebar de la consola enlaza la sección y Next.js la resuelve mediante
el rewrite `/admin/perfil` → `/ops/perfil`.

Validación ejecutada: la imagen Docker del frontend se compiló con el constructor
clásico y completó el build, la comprobación de tipos y la generación de 27 rutas;
`/ops/perfil` apareció en la salida de Next. El contenedor fue recreado y
`GET http://localhost:3000/admin/perfil` respondió HTTP 200.

## Perfil bloqueado durante «Ver como empresa» — 5 de octubre de 2026

Cuando una sesión ADMIN mantiene el contexto de impersonación (`impersonar`),
la navegación oculta «Mi perfil». Si se abre `/perfil` directamente, la vista
no llama a `/auth/me`, informa que no está disponible y redirige a `/dashboard`
del contexto observado. Al salir de «Ver como empresa», el perfil propio vuelve
a estar accesible. Es una restricción de interfaz para evitar mezclar la
administración del perfil de ADMIN con el contexto de una empresa; no altera
los permisos del backend ni los flujos de gestión disponibles para cuentas
autenticadas de empresa.

La compilación de frontend verifica tipos y generación de la ruta. No se hizo
un recorrido manual de navegador de este caso.

## Nombre en registro y sección Mi perfil — 5 de octubre de 2026

El formulario de registro solicita ahora el nombre completo del usuario inicial,
separado de la razón social. El backend normaliza y persiste el dato en
`users.nombre`; no requiere migración. Se agregó la ruta autenticada `/perfil`
para actualizar nombre, correo y contraseña mediante `PATCH /auth/me`. El
cambio de contraseña requiere la clave actual y envía el refresh token vigente
para conservar la sesión elegida. La navegación incluye «Mi perfil».

`tests/test_auth.py`: **34 aprobadas, 0 fallidas**, incluyendo persistencia del
nombre, rechazo de nombre ausente/vacío y las pruebas existentes de edición de
perfil/cambio de contraseña. `docker compose build web` completó correctamente:
Next.js compiló y verificó tipos, generó 23 rutas incluyendo `/perfil`. Las
advertencias de dependencias y fixtures de pruebas permanecen en el entorno;
no se hizo recorrido manual del navegador.

## Último evento en el detalle global de empresa — 4 de octubre de 2026

La ficha expandible de empresa ahora muestra el evento más reciente con fecha,
tipo, módulo, tipo de entidad y nombre del actor; si no hay nombre, se usa un
identificador corto, y los eventos automáticos aparecen como Sistema. No se
devuelve email ni descripción libre. La prueba focalizada valida que se elige
el evento más reciente y que el actor corresponde; `tests/test_admin.py` pasó
20/20. `docker compose --progress quiet build web` pasó y el contenedor web se
recreó; Docker lo reportó `Up` y Next informó `Ready`. No se completó una
comprobación HTTP de `/admin/empresas` después de ese reinicio.

## Buscador global por categoría y RUT — 4 de octubre de 2026

`GET /admin/search` admite filtros de servidor por empresa, contrato,
trabajador/persona, equipo o usuario. Permite filtrar por empresa y estado;
personas por cargo y condición de conductor; equipos por tipo, patente, marca,
modelo y año; empresas por estado/demo; cuentas por rol y estado. La búsqueda
por RUT usa las columnas existentes de empresas y sujetos. Las cuentas de
acceso no tienen RUT propio; no se agregó una columna ni se requiere migración.
Se conserva el límite de resultados por categoría. Para bases que ya tienen el
marcador de esquema 10 y la columna nullable heredada `users.rut`, la API acepta
esa versión compatible sin consultar ni modificar la columna. Versiones futuras
o diferencias incompatibles continúan bloqueando el arranque.

En PostgreSQL temporal, `test_admin_busqueda.py` y `test_esquema.py`:
**34 aprobadas, 0 fallidas**. La regresión ampliada con `test_admin.py`,
`test_admin_identidad.py` y `test_admin_reactivacion.py` sumó **58 aprobadas,
0 fallidas**. Diagnósticos de los archivos
frontend modificados: sin errores. `npm run build` no se pudo ejecutar porque
Next.js no está instalado en las dependencias locales. `docker compose up --build`
completó con el build web en caché; el job informó esquema 10 sin cambios, la API
arrancó y `/health/esquema` respondió `{"status":"ok","schema_version":10}`.
El frontend respondió HTTP 200 en `http://localhost:3000`; no se recorrió el
navegador.

## Interfaz del buscador global — 4 de octubre de 2026

La revisión del código de `/admin/busqueda` confirma que los filtros de cargo
y tipo de equipo se obtienen de catálogos; la búsqueda puede ejecutarse con el
campo de texto vacío cuando hay filtros específicos y, de lo contrario,
requiere al menos dos caracteres. La ficha agregada se despliega en una fila
de resultado concreta, debajo de esa fila, con resumen y último evento/actor.
Solo puede quedar abierta una ficha a la vez. Cambiar la búsqueda, seleccionar
otra fila o cerrar la ficha invalida la solicitud en curso para no mostrar una
respuesta tardía.

Esta anotación documenta el comportamiento implementado a partir de la revisión
del código; no se ejecutaron pruebas automatizadas ni una validación visual de
navegador específica para estos cambios. La validación de interfaz queda
pendiente.

## Regresión completa y datos demo multiempresa — 1 de octubre de 2026

Se corrigieron las 23 fallas encontradas al ejecutar la suite backend completa:
compatibilidad de rutas `/api/v1/admin/ops` y `/api/v1/admin`, inclusión de
empresas aprobadas sin usuarios en el resumen de baja actividad, auditoría
consultable para la creación de faenas globales, atribución de impacto de Ops
solo cuando exista evidencia y fixtures de tendencias robustos en límites de
mes/trimestre.

La semilla demo ahora genera datos operacionales para las 16 empresas y conserva
idempotencia; se verifican contratos, trabajadores, equipos, documentos, alertas,
eventos, nombres no repetidos y patentes únicas. Los datos son sintéticos y se
usan exclusivamente para demostración.

**Suite backend completa: 363 aprobadas, 0 fallidas, 33.291 advertencias,
551,56 s.** Ejecutada con la imagen del backend, `modelo_datos` montado en
`/modelo_datos` y PostgreSQL temporal iniciado por los fixtures; no modifica la
base de datos habitual. Limitaciones: no instala las extensiones reales
`citext`/`pg_trgm`; permanecen advertencias de `datetime.utcnow()`, JWT corto
del fixture, cliente de pruebas y consultas `DISTINCT`. No es validación de
despliegue productivo ni de recorrido distribuido Celery.

`npm run build` en `BASE/app/frontend`: salida 0; compilación, chequeo de tipos,
lint y generación de 22 rutas completados. No se realizó recorrido manual de
navegador en esta validación.

Al corte de esta validación (01-10-2026), Compose local estaba en modo
demostración y el entorno temporal estaba en esquema 9. Esta ejecución de pruebas usó una base temporal
aislada y no aplicó migraciones ni modificaciones a la base habitual. El esquema
requerido por la API actual al 19-11-2026 es **v23**. Este registro histórico
no describe el estado actual de cada entorno. Estados de requisitos relacionados permanecen PAR/ISV cuando sus
criterios integrales siguen pendientes; ver SRS v0.15.

## Registros anteriores

## Octava entrega: identidad en gestión de usuarios — 30 de septiembre de 2026

PT-05-05 / RF-USU-01: la respuesta administrativa de usuarios devuelve correo real
para identificar al destinatario de cambios de permisos. La pantalla muestra nombre
y correo, o «Sin nombre registrado» con correo; confirma revocación/reactivación
con esa identidad y anuncia filtro por nombre o correo. El buscador global conserva
su respuesta anterior.

Regresión aislada: **21 aprobadas, 0 fallidas, 48 advertencias, 18,17 s** en
`test_admin_identidad.py`, `test_admin_reactivacion.py` y `test_admin_busqueda.py`.
Se verifica identificación por correo de cuentas ADMIN y empresa, filtro por correo,
rechazo de listado a empresa/sin sesión y ausencia de hash de contraseña/versión
de sesión en la respuesta. PostgreSQL efímero en contenedor sin red; permanecen
las limitaciones de extensiones del fixture y advertencias del entorno de pruebas.

`npm.cmd run build`: salida 0, tipos y generación de 22 páginas correctos.
No se recorrió navegador ni se reconstruyeron/reiniciaron los servicios habituales.
Esta corrección no requiere una nueva migración. RF-USU-01 sigue PAR.

## Séptima entrega: reactivación de usuarios — 30 de septiembre de 2026

PT-05-04 / RF-USU-01 añade Reactivar a las cuentas revocadas en Usuarios, con
confirmación y bloqueo del botón durante la petición. Usa PATCH con activo=true;
conserva rol y alcance, sin alterar la aprobación de la cuenta.

Esquema 9: `10_version_sesion.sql` añade users.auth_version con valor inicial 0.
Login y refresh emiten esa versión en el JWT; autenticación rechaza versiones
anteriores. Revocar por POST o cambiar activo por PATCH administrativo incrementa
la versión y revoca refresh tokens, también al reactivar cuentas antiguas. JWT
anteriores sin av se interpretan como versión 0 hasta la primera invalidación.
Login, refresh y mutaciones ADMIN bloquean la fila del usuario durante la operación;
refresh vuelve a comprobar revocación tras adquirir el bloqueo.

Primera ejecución: **65 aprobadas, 0 fallidas, 135,51 s**. Regresión final sobre
el código definitivo: **101 aprobadas, 0 fallidas, 169 advertencias, 164,39 s**,
incluyendo reactivación, autenticación, ADMIN, esquema y aislamiento. Se verifican
tokens antiguos rechazados después de reactivar, nuevo login/refresh válidos,
denegación sin ADMIN y migración 8→9 repetible. Las pruebas existentes desde 7
se actualizan para llegar a 9. No se realizó una prueba concurrente específica.

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest tests/test_admin_reactivacion.py tests/test_auth.py tests/test_admin.py tests/test_esquema.py tests/test_tenants.py -q -p no:cacheprovider --tb=short
```

Frontend: `npm.cmd run build` completó con salida 0, tipos y generación de páginas.
No se recorrió navegador. Backend probado sin red ni volúmenes habituales con
PostgreSQL efímero; permanecen límites citext/pg_trgm y advertencias JWT/cliente de
pruebas/runtime. No es suite completa ni se suman ejecuciones.

**Aplicación pendiente al entorno habitual:** migrar a esquema 9 y reconstruir
servicios según README antes de usar esta versión. No se migró ni reinició la base
habitual. Quedan altas globales, paginación, auditoría integral, navegador y
uniformar invalidación en otros mecanismos de desactivación/cambio de credenciales.
RF-USU-01 sigue PAR, conservando su porcentaje previo.

## Sexta entrega: guarda de roles PostgreSQL — 30 de septiembre de 2026

PT-03-02: API y Celery instalan un control sobre conexiones nuevas en producción.
Consulta pg_roles/pg_class y rechaza superusuario, BYPASSRLS, CREATEDB, CREATEROLE
y propiedad de tablas public; considera membresías tanto de session_user como
current_user. Descarta conexiones previas al instalar la guarda. El error no
incluye credenciales y wait_for_db lo propaga sin reintentos de disponibilidad.
El comando de migración no instala el listener de ejecución.

**70 aprobadas / 0 fallidas, 88 advertencias, 34,71 s** en las suites de roles,
configuración segura, tenants y esquema. Los siete casos nuevos prueban rol de
aplicación aceptado, superusuario rechazado, BYPASSRLS/CREATEROLE/CREATEDB rechazados,
propietario rechazado y bloqueo mediante evento de conexión en producción.
Se alteran y restauran exclusivamente roles/tablas de la BD efímera. No se
ejecutó un worker Celery distribuido ni se acreditó el despliegue completo.

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest tests/test_db_runtime_role.py tests/test_config_seguridad.py tests/test_tenants.py tests/test_esquema.py -q -p no:cacheprovider --tb=short
```

Misma imagen y límites citext/pg_trgm del fixture, sin red ni volúmenes habituales.
Advertencias de JWT de pruebas, cliente de pruebas y directorio runtime. No sumar
resultados a entregas anteriores ni presentarlos como suite completa. No se
cambiaron credenciales ni roles del entorno habitual; Compose sigue usando
superusuario en desarrollo. Aprovisionamiento y separación de credenciales siguen
pendientes. La guarda no demuestra que todas las políticas RLS sean correctas ni
vigila cambios de privilegios posteriores sobre conexiones ya abiertas.

## Quinta entrega: configuración segura — 30 de septiembre de 2026

PT-03-01 / RF-SEG-03 incorpora `APP_ENV` (development/test/production), con
rechazo de valores desconocidos. Producción rechaza secretos JWT dev-* o menores
de 32 bytes tras quitar espacios exteriores, semillas demo, exposición del token
de recuperación, RLS desactivado y migración al arranque. Los errores de validación
no imprimen los valores recibidos. La longitud no acredita aleatoriedad: el operador
debe generar un secreto propio y seguro.

`SEED_DEMO_ENABLED` y `AUTH_DEV_RESET_TOKEN_ENABLED` son false por defecto.
El arranque omite semillas salvo activación explícita fuera de producción, y
`seeds.run` rechaza invocaciones no autorizadas. El handler de recuperación
comprueba opción y entorno; ya no depende del prefijo del JWT. Compose local
activa semillas expresamente y mantiene desactivada la exposición de tokens.
Los fixtures habilitan ambas opciones para sus flujos controlados.

Primera ejecución focalizada: **46 aprobadas / 0 fallidas, 25,13 s**.
Tras ampliar casos de espacios en secretos, privacidad de errores y arranque:
**85 aprobadas / 0 fallidas, 134 advertencias, 55,14 s** en configuración,
autenticación y aislamiento. La prueba de arranque usa dependencias simuladas;
las pruebas HTTP de recuperación usan PostgreSQL efímero y comprueban respuesta
idéntica para cuenta existente/inexistente sin `_dev_token`.

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest tests/test_config_seguridad.py tests/test_auth.py tests/test_tenants.py -q -p no:cacheprovider --tb=short
```

Sin red ni volúmenes habituales, misma imagen app-api y límites del fixture
citext/pg_trgm. Persisten advertencias JWT del fixture, cliente de pruebas y
directorio runtime. No se repitió la suite completa ni se desplegó/reinició el
entorno. No sumar ejecuciones. Quedan roles BD reales, secretos/cuentas existentes,
aprovisionamiento inicial y correo de recuperación; RF-SEG-03 sigue PAR.
El Compose y ngrok siguen como demo. El modo producción exige configuración
explícita; no se detecta automáticamente que una instalación sea pública.

Actualización RF-SEG-03 — 4 de noviembre de 2026:
- `test_config_seguridad.py`: **19 aprobadas, 0 fallidas**.
- Se añadió aprovisionamiento separado del primer ADMIN mediante variables de entorno.
- El script exige contraseña fuerte, crea o reconoce un usuario sin sembrar datos demo y rechaza semillas demo en producción.
- RF-SEG-03 pasa de 50% a 65%.
- Quedan pendientes el aprovisionamiento y despliegue real, la separación de roles PostgreSQL y la validación de correo productivo.

## Cuarta entrega: límites visibles del buscador — 30 de septiembre de 2026

PT-05-03 / RF-BUS-01: la API consulta hasta `limite + 1` por categoría, devuelve
solo `limite` e informa `hay_mas` y `limite_por_categoria`. Ordena por nombre e
ID para obtener resultados estables. `total` sigue contando elementos devueltos
por compatibilidad; no es el total de todas las coincidencias.

La interfaz muestra «Resultados mostrados», la consulta enviada y el límite por
categoría; cuando existe recorte, pide refinar la búsqueda. Limpia los resultados
y el detalle al iniciar otra consulta y solo presenta «Sin resultados» tras una
respuesta vacía, no mientras se escribe por primera vez. Limita la entrada a 100
caracteres. No incorpora paginación ni nuevas capacidades de autorización.

**Backend: 35 aprobadas / 0 fallidas, 73 advertencias, 53,70 s**, suites
`test_admin_busqueda.py` y `test_admin.py`. Pruebas de recorte para empresas,
contratos, usuarios y trabajadores; límites 1/2/25, coincidencias exactamente
iguales al límite, orden y ausencia de resultados. Mismo comando y entorno
aislado de la tercera entrega, con los límites conocidos de citext/pg_trgm.
Persisten advertencias del fixture JWT, cliente de pruebas y directorio runtime.

**Frontend:** `npm.cmd run build` desde `BASE/app/frontend`, código de salida 0,
compilación, chequeo de tipos y generación de páginas completados con dependencias
locales existentes. No es una instalación limpia ni un recorrido en navegador.

No se repitió la suite completa, no se modificó la base habitual y no se aplicó
un despliegue. No sumar estos casos a ejecuciones anteriores. RF-BUS-01 sigue PAR
por validación visual; el alcance de DEC-02 se confirmó posteriormente el
07-10-2026. RF-BUS-02 conserva sus permisos granulares pendientes.

## Tercera entrega: entradas del buscador — 30 de septiembre de 2026

PT-05-02 / RF-BUS-01: la API normaliza espacios exteriores antes de comprobar
el mínimo de dos caracteres. Una consulta de solo espacios, tabulación/salto de
línea o una letra rodeada de espacios devuelve 422 / `BUSQUEDA_INVALIDA` antes
de consultar entidades. Se conserva el máximo de 100 caracteres del parámetro
original y el 422 de validación para ausencia, cadena vacía, corta o demasiado larga.

Diez nuevos casos verifican esas entradas y aceptación de 2/100 caracteres,
normalización y coincidencia de empresa. Antes del cambio: **10 aprobadas / 3
fallidas, 12,20 s** en la suite de buscador. Después: **32 aprobadas / 0 fallidas,
67 advertencias, 30,99 s** entre `test_admin_busqueda.py` y `test_admin.py`.

Mismo contenedor aislado `app-api`, sin red, BASE de solo lectura y PostgreSQL
efímero; no se usaron volúmenes habituales. Comando de la segunda entrega con
la selección `tests/test_admin_busqueda.py tests/test_admin.py`. Advertencias
de JWT corto del fixture, cliente de pruebas y directorio runtime. No se ejecutó
suite completa ni navegador; se conservan los límites de extensiones del fixture.
No sumar resultados a entregas anteriores. RF-BUS-01 sigue PAR: presentación de
límites, alcance de usuarios y permisos granulares permanecen pendientes.

## Segunda entrega: clasificación del buscador — 30 de septiembre de 2026

PT-05-01 / RF-BUS-01: `admin.py` filtra sujetos de tipo trabajador en SQL antes
del límite de resultados. Los equipos ya no aparecen en esa categoría; se
conservan las coincidencias por nombre/cargo y la empresa asociada.

La nueva suite `tests/test_admin_busqueda.py` crea un equipo coincidente y
trabajadores de dos empresas, verifica límites 1/25, búsqueda sin distinción de
mayúsculas, categoría, empresa y destino del detalle. También comprueba rechazo
401 sin sesión y 403 para una cuenta de empresa.

- Antes de corregir: **1 aprobada / 2 fallidas, 5,54 s**; ambos casos detectaron
  el equipo presentado como trabajador.
- Después: **86 aprobadas / 0 fallidas, 181 advertencias, 132,92 s** en
  `test_admin_busqueda.py`, `test_admin.py`, `test_sujetos.py` y `test_tenants.py`.

Ejecución con imagen `app-api`, montaje BASE de solo lectura, sin red, PostgreSQL
efímero del fixture y sin volúmenes habituales. Las advertencias corresponden a
clave JWT corta del fixture, cliente de pruebas obsoleto y directorio runtime.
Se mantienen los límites de citext/pg_trgm de la primera entrega.

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest tests/test_admin_busqueda.py tests/test_admin.py tests/test_sujetos.py tests/test_tenants.py -q -p no:cacheprovider --tb=short
```

No se repitió la suite completa ni el navegador, ni se reinició/migró el entorno
habitual. No sumar estos 86 casos a los 295 de la entrega anterior. RF-BUS-01
pasa de COR a PAR, conservando su estimación: quedan validación de entradas y
límites y permisos granulares (RF-BUS-02). El alcance de usuarios sin empresa
figuraba pendiente en esta validación del 30-09; DEC-02 lo confirma
posteriormente el 07-10-2026. AT-05 permanece parcial.

## Revisión documental de brechas — 30 de septiembre de 2026

SRS v0.7 precisa hallazgos de lectura de código: auditoría de creación de faenas mediante logger, eliminación de contrato registrada como actualización, emails en descripciones, lectura de metadatos sin motivo/evento en el handler, exclusión de empresas con cero usuarios habilitados y ausencia de RLS contractual independiente en los scripts revisados. No se demostró fuga de datos a actores no autorizados. La pantalla de salud declara impacto global, sin mapeo individual de empresas. La ubicación exclusiva de MRR/crecimiento comercial en Métricas SaaS es un criterio de producto incorporado, no una nueva prueba de interfaz.

Esta actualización no cambia código, no vuelve a ejecutar pruebas ni modifica el resultado registrado de 295 casos aprobados. Las nuevas condiciones de aceptación requieren sus propias comprobaciones.

## Primera entrega de requisitos — 30 de septiembre de 2026

Se modificó código funcional y pruebas para PT-01/PT-02. Los apartados posteriores
son históricos; sus fallos no describen por sí solos el estado de esta entrega.

Cambios comprobados:

- RF-MET-03: conversión explícita de UF a `numeric` al consultar detalle comercial.
  La prueba verifica el MRR exacto de una suscripción mensual de 12,5 UF y el 404
  de empresa inexistente; ya no se limita a comprobar un importe positivo.
- RF-SAL-03: `main.py` importa `worker.ops_tasks`, registrando la tarea manual y
  sus runners también con `QUEUE_BACKEND=inproc`.
- Descargas: se conserva el comportamiento de API. Motivo ausente/corto se
  rechaza con 422; doce espacios pasan la longitud inicial pero se rechazan con
  400/MOTIVO_REQUERIDO tras normalizar. La descarga cruzada envía motivo válido
  y verifica 404, llegando al control de pertenencia.
- Esquema 8: migración `09_indices_consola.sql` añade índices sobre
  `ops_jobs.componente`, `ops_jobs.pausado_por`, `ops_job_runs.actor_user_id`,
  `ops_incidentes.creado_por` y `metricas_mensuales_plan.plan_id`.
  `app_schema_migrations` registra la versión; API y worker tienen permiso de
  lectura del registro. Se actualizan detección, selección de scripts y fixtures.

Ejecuciones de esta entrega (no sumar entre sí):

| Ejecución | Resultado | Alcance |
|---|---|---|
| Reproducción antes de corregir | 19 aprobadas / 9 fallidas, 18,04 s | ADMIN + esquema: seis fallos ADMIN y tres de esquema. |
| Después de corregir backend y parámetros, antes de migración 09 | 29 aprobadas / 1 fallida, 19,78 s | ADMIN 19/19; descargas corregidas pasan; solo falta índice de FK. |
| Esquema final | 10 aprobadas / 0 fallidas, 4,93 s | Instalación completa, actualización desde versión 7 y segunda ejecución sin cambios; catálogo de jobs conservado. |

**Regresión completa final: 295 aprobadas, 0 fallidas, 568 advertencias,
484,26 segundos (8 min 4 s).** Incluye los 19 casos ADMIN y los 10 de esquema;
no se suman a estos últimos. El total aumenta de 294 a 295 por la nueva prueba
de migración desde versión 7. No se omitieron casos para obtener este resultado.
Las advertencias incluyen clave JWT corta del fixture, deprecación del cliente
de pruebas y uso de `distinct()` en consultas de requisitos/reportes.

**Entorno:** imagen existente `app-api`, Python 3.12.14, código del workspace
montado de solo lectura, contenedor temporal sin red y sin volúmenes de datos
habituales. PostgreSQL efímero creado por `pgserver`; mismos límites del fixture
respecto de `citext` y `pg_trgm`. Las dependencias son las de esa imagen, no una
nueva resolución ni un build de despliegue.

Comando reproducible desde la raíz, en PowerShell, con la imagen disponible:

```powershell
$basePruebas = (Resolve-Path BASE).Path
docker run --rm --network none --mount "type=bind,source=$basePruebas,target=/workspace/BASE,readonly" -w /workspace/BASE/app/backend -e PYTHONDONTWRITEBYTECODE=1 app-api python -m pytest -q -p no:cacheprovider --tb=short
```

**Límites:** no se migró ni reinició el entorno habitual, no se repitió el recorrido
en navegador y no se comprobó API→Redis→worker Celery en ejecución distribuida.
Pasan los casos inproc; esto no cierra todo RF-SAL-03. Fecha/fuente UF y casos
comerciales adicionales siguen pendientes en RF-MET-03. Permanecen las advertencias
de librerías y la clave JWT corta del fixture; no se presenta esto como validación
productiva ni como cierre de seguridad. La guía de actualización está en README.md.

## Histórico — ajuste de pruebas ADMIN del 29-09-2026

La suite administrativa se renombró de `test_ops.py` a `test_admin.py` y
sus peticiones usan ahora `/api/v1/admin`. Se retiraron las referencias a
la antigua consola separada de la suite y se actualizó el comando de pruebas
en `README_ops_Back.md`.

También se corrigió el fixture: `TRUNCATE users CASCADE` vaciaba el catálogo
de procesos por la FK `pausado_por`, aunque el catálogo estuviera excluido
de la limpieza. Ahora se restaura su estado inicial entre casos.

Validación focalizada en un contenedor temporal sin red ni datos actuales:
**13 pruebas aprobadas y 6 fallidas**, en 15,93 segundos. Las rutas antiguas
ya no causan los fallos. Permanecen dos causas funcionales del backend:

- El detalle comercial de cliente pasa UF como `double precision` a una
  función SQL que espera `numeric` (1 caso).
- La ejecución manual con `QUEUE_BACKEND=inproc` no tiene registrada la
  tarea `ops_ejecutar_run`; los procesos quedan en `queued` (5 casos).

Se conservaron las aserciones que detectan esos errores. Los nombres internos
de tablas, servicios y tareas todavía usados por la aplicación se mantienen;
el cambio elimina la ruta pública antigua y el nombre antiguo de la suite.
No se volvió a ejecutar la suite completa: los resultados siguientes son
el registro histórico previo a esta actualización.

## Resultado histórico — antes de las correcciones

La aplicación funciona para la navegación y las consultas comprobadas, pero la suite no está completamente aprobada: **270 pruebas pasan y 24 fallan**, de 294 casos ejecutados en 467,70 segundos.

No se modificó código funcional ni se corrigieron pruebas durante esta revisión.

## Entorno y alcance

- Servicios existentes: API, web, PostgreSQL, Redis, worker y Beat levantados. API, PostgreSQL y Redis reportaron healthy.
- Backend probado con el código del workspace montado de solo lectura en un contenedor temporal basado en `app-api`, sin red ni volúmenes de datos actuales. La suite creó su PostgreSQL efímero con el rol `acredittia_app`.
- El fixture sustituye citext por un dominio text y omite índices de pg_trgm: la suite no valida esas extensiones reales.
- Frontend: dependencias instaladas con `npm.cmd ci --no-audit --no-fund`; `npm.cmd run build` terminó con código 0, chequeo de tipos y generación de páginas. Hubo advertencias de caché de webpack.
- Navegador: Chrome sin ventana, con un perfil temporal separado que se cerró y eliminó al terminar. Se comprobaron DOM, navegación y errores de JavaScript/red; no se realizó una auditoría visual responsive exhaustiva.
- Las consultas al sistema actual se hicieron con las cuentas demo existentes. Los logins actualizaron el último acceso y crearon sesiones que se cerraron mediante logout. No se aprobaron empresas, cambiaron permisos ni eliminaron datos actuales.

## Funcionalidades comprobadas

| Funcionalidad | Resultado y límite |
|---|---|
| API y esquema | `/health` y `/health/esquema`: 200; esquema 7. |
| Login ADMIN | Inicio de sesión desde el formulario real; redirección a `/admin/dashboard`. |
| Dashboard | Renderiza contadores, acreditación, pendientes/vencidos y actividad. |
| Empresas | Carga 36 empresas; el botón Detalle abre la ficha agregada. |
| Buscador | Búsqueda de `demo` devuelve resultados; defecto confirmado: vehículos aparecen bajo el tipo trabajador. |
| Métricas | Carga indicadores, series y desglose por plan. Las sesiones siguen siendo estimaciones. |
| Salud | Carga riesgos y alertas; presenta estado global degradado, sin error de carga. No se determinó aquí la causa exacta de la degradación. |
| Usuarios | Carga el listado y los controles de roles/alcance. No se cambiaron permisos en los datos actuales. |
| Sistemas | Carga componentes, procesos e incidentes. No se ejecutaron ni pausaron procesos manualmente en el entorno actual. |
| Auditoría | Carga la tabla. Esto no certifica que se registren todas las acciones requeridas. |
| Acceso sin sesión | Navegar a `/admin/dashboard` redirige a `/login`. |
| Restricción de empresa | Cuenta demo de empresa recibe 403 en stats, usuarios y búsqueda administrativos. |
| Portal de empresa | Consultas de perfil, contratos, personal, equipos, documentos, alertas, resumen, KPI y usuarios responden 200. |

Las ocho rutas administrativas se cargaron en navegador; las comprobaciones realizadas no detectaron errores de JavaScript o respuestas HTTP fallidas en su carga. También respondieron 200 los endpoints actuales de procesos, incidentes, resumen de usuarios, distribución por plan/industria, actividad mensual y series de indicadores.

## Fallos históricos de la suite — corregidos en la primera entrega

| Casos | Causa observada | Acción necesaria |
|---|---|---|
| 19 | `tests/test_ops.py` consulta `/api/v1/admin/ops/...`, eliminado al unificar la API. | Actualizar las rutas de las pruebas y volver a ejecutar. No se puede afirmar que los casos pasen después de ese ajuste sin correrlos. |
| 2 | `test_version_de_esquema` y `test_health_esquema` esperan versión 6; la implementación usa 7. | Alinear expectativas con la migración vigente. |
| 1 | `test_descarga_documental_exige_motivo` espera 400 para un motivo corto; FastAPI devuelve 422 por `min_length=12`. | Definir el contrato de error y alinear API y prueba. El acceso con motivo corto sí es rechazado. |
| 1 | `test_documento_de_a_no_se_descarga_desde_b` omite el motivo obligatorio; recibe 422 antes del 404 esperado. | Enviar un motivo válido y volver a comprobar el rechazo entre empresas. Este fallo no demuestra una fuga de datos. |
| 1 | `test_foreign_keys_con_indice` identifica cinco claves foráneas sin índice de soporte según su consulta; entre ellas `ops_jobs_componente_fkey`. | Revisar las cinco relaciones y agregar los índices necesarios mediante migración. |

El resto de los casos pasó, incluyendo pruebas de autenticación, contratos, sujetos, operaciones, reportes, credenciales y aislamiento. No equivale a una garantía de cobertura total. Las pruebas usan un rol distinto al superusuario configurado actualmente en Docker.

## Hallazgos adicionales

1. **Buscador:** el defecto de clasificación se reprodujo en navegador: `Toyota Hilux` figura como trabajador porque la consulta de sujetos no filtra su tipo.
2. **Métricas:** se observó duración media superior a 1.600 minutos y crecimiento mensual de usuarios negativo. Deben revisarse las definiciones y la coherencia de las semillas/snapshots; estas observaciones no bastan para afirmar un error del cálculo. La interfaz identifica la duración como estimada.
3. **Datos demo:** el desglose comercial muestra planes separados `Básico` y `Basico`; conviene normalizar el catálogo.
4. **Dependencias:** npm emitió una advertencia de seguridad para Next.js 14.2.5 durante la instalación. No se realizó en esta revisión un análisis de vulnerabilidades ni se determinó su explotabilidad en esta aplicación.
5. **Seguridad de despliegue:** siguen pendientes los roles PostgreSQL sin superusuario, credenciales de desarrollo, mínimo privilegio de ADMIN y auditoría completa identificados en la revisión anterior.

## Siguiente entrega recomendada

PT-01 está completado en su alcance; no repetir como pendientes las correcciones de esquema, índices o parámetros ya aprobadas. La clasificación del buscador (PT-05-01) ya está corregida y probada. Continuar con Celery distribuido (PT-02), aislamiento/configuración (PT-03), permisos y auditoría (PT-04) y los restantes flujos de usuarios/buscador (PT-05). Incorporar las precisiones del SRS sobre catálogos, eliminaciones, metadatos sensibles, PII y clientes sin usuarios habilitados. Mantener las pruebas de mutación fuera de los datos actuales.
