# Resumen de requisitos ADMIN

**Corte ADMIN:** 29 de noviembre de 2026  
**Base documental:** SRS versión 1.32, GAP, `VALIDACION_ACTUAL.md` y el [cronograma de cierre de 2 semanas](CRONOGRAMA_CIERRE_PRODUCCION.md).
**Propósito:** resumir el estado técnico de las ocho prioridades ADMIN, distinguir lo implementado de lo validado y describir el alcance y las brechas restantes.

Este documento es una guía de revisión, no una aceptación contractual ni una certificación de producción. Los estados reflejan los requisitos y la evidencia descritos en el [SRS](SRS.md) y en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md). `IV` significa implementado y validado dentro del alcance probado; `ISV`, implementado sin validación completa; `PAR`, parcial; `COR`, requiere corrección; y `PEN`, pendiente. Los porcentajes estimados del SRS no equivalen a porcentaje de cumplimiento validado.

La actualización del 29-11-2026 cierra RF-CLI-01 en IV/100% dentro del alcance
funcional local/ngrok acordado, con las pruebas focalizadas y confirmación
manual registradas en `VALIDACION_ACTUAL.md`; SMTP productivo y entregabilidad
quedan como preparación de despliegue. La suite backend completa posterior a
las correcciones pasó 565/565, 0 fallidas y código de salida 0 en PostgreSQL
temporal. Finalizó aproximadamente a las 16:00 hora local, tras 8923,53 s
(2 h 28 min 43 s), con 1 warning no bloqueante de compatibilidad/deprecación
Starlette/httpx. La suma vigente de las 37 fichas es 3.528/37 (95,4%) y quedan
13 requisitos bajo 100%.

La actualización del 13-10-2026 registra mejoras de interfaz y auditoría
descritas abajo y una revisión de código/documentación de las ocho prioridades.
La actualización del 03-11-2026 incorpora pruebas de ejecución distribuida
Celery, sondas locales, el módulo inicial de respaldos/exportaciones ADMIN y
cinco regresiones focalizadas de sondas y umbrales. El corte del 10-11-2026
registra RF-BUS-01 al 100% (IV) por confirmación manual del usuario y RF-BUS-02
al 100% (IV/P0) tras 83 pruebas focalizadas de autorización, alcance, ficha y
exportación. El corte del 12-11-2026 reevalúa RF-CLI-01 a 80% y RF-SAL-03 a
95%, con pruebas focalizadas de autenticación/esquema y operaciones/esquema,
respectivamente, y build frontend aprobado. El 14-11-2026 RF-DAS-01 queda en 100% (IV) con universo documental unificado,
salida N/A para denominador cero, 2 pruebas focalizadas aprobadas, build
frontend y revisión visual confirmada por el usuario. El 14-11-2026 RF-SEG-02 subió de 55% a 90% tras integrar las concesiones en la API y añadir
el botón ADMIN de autoconcesión por empresa; 88 pruebas focalizadas y el build
frontend pasaron. El usuario confirmó el recorrido UI/API completo y que queda
auditado, por lo que RF-SEG-02 sube a 95%; revisar otras lecturas sensibles y
las credenciales del despliegue sigue pendiente. En ese corte, el promedio de
las ocho prioridades ADMIN era **89,7% (90%
redondeado)** y la cobertura media de los 37 requisitos SRS es **87,9% (88%
redondeado)**, tras la verificación manual de auditoría. RNF-SEG-01 alcanza
IV/100% según la confirmación de roles, denegaciones y secretos en el entorno
destino. RNF-REC-01 alcanza 100% para su ciclo funcional local. Ninguna cifra
mide preparación productiva.

El 20-11-2026 el usuario confirmó el recorrido multiempresa, la auditoría de
cambios de permisos/roles, estados y pausa/reanudación, además de reintentos y
alertas. RF-AUD-01 sube de 90% a 100%; Auditoría pasa de 86,7% a 90,0% y el
promedio ADMIN de 89,3% a **89,7%**. La suma de las 37 fichas aumenta de 3.243 a
3.253 puntos (**87,9%**). Los porcentajes de RF-SAL-02/03 no se recalculan
hasta detallar los escenarios/umbrales de las verificaciones operativas.

**Actualización 28-11-2026 — RF-SAL-02:** queda IV/100% para monitoreo
operacional funcional local Compose. Seis pruebas focalizadas actuales de
`test_ops.py` aprobaron; la ejecución manual local del 20-11 documentó caída y
recuperación separada de API, worker, Redis y PostgreSQL. Los thresholds se
registran como defaults locales, no como SLA. No cambia RF-SAL-03, cuya brecha
de trazabilidad de incidentes permanece abierta. El avance de las 37 fichas
pasa a **3.508/37 (94,8%)**, 14 bajo 100%; Alertas y salud queda en **98,3%**,
ADMIN en **96,5%** y P0/P1/P2 en **95,0% / 95,4% / 92,5%**. No representa
preparación productiva.

**Actualización 25-11-2026 — RF-SEG-03:** el usuario acepta ngrok público para
la demo temporal con datos sintéticos y confirmó que el túnel funciona. La
evidencia manual registrada verificó `/login` y el rechazo anónimo de una ruta
protegida de API. RF-SEG-03 queda IV/100% dentro de este alcance; Seguridad y
aislamiento en 98,8%, ADMIN en 90,8% y la suma SRS en 3.288/37 (88,9%).
P0/P1/P2: 95,0% / 86,3% / 89,2%. No acredita preparación productiva.

**Actualización 25-11-2026 — RF-AUD-02:** la revisión estática confirma en el
código minimización y correlación de eventos de autenticación, consulta global
ADMIN auditada, retención técnica de 12 meses, revocación administrativa
registrada por acción y protección append-only con purga controlada. Se acepta
no exigir un evento por cada sesión ni una cadena criptográfica. RF-AUD-02 queda
IV/100% para el alcance funcional actual; pasaron 16 pruebas focalizadas, con
un warning no bloqueante. Auditoría y trazabilidad sube a 100,0%, el promedio ADMIN a 92,0% y
la cobertura SRS a 3.318/37 (89,7%); P0/P1/P2: 95,0% / 87,7% / 89,2%. Esto no
cierra la aprobación de DEC-08/RNF-PRV-01 para producción con datos reales.

**Adición 23-11-2026 — planes y servicios:** ADMIN ahora ve una columna
informativa con el plan de la empresa en cada cuenta de Usuarios, roles y
permisos, ordenable por ese dato. La nueva página de empresa permite ver
catálogo, suscripción/estado e iniciar trial o cambiar/reactivar plan. La
prueba focalizada de usuarios ADMIN
pasó 7/7 y el build frontend pasó; falta un recorrido manual/end-to-end de la
página. Esta funcionalidad no forma parte de los criterios de RF-USU-01 ni de
las 37 fichas; no modificó directamente el promedio de Usuarios y permisos
(**77,5%**). En ese corte, el promedio ADMIN era 89,7% y el avance global SRS
87,9%.

La ampliación de Reportes del portal documentada el 14-10-2026 no forma parte
de la estimación de las prioridades ADMIN.

La sección `/ops/respaldos` incorpora creación, descarga `.acb`,
eliminación, importación, verificación, duplicados y restauración controlada,
además de exportación de consola en PDF/ZIP con resúmenes generales agregados.
La exportación de negocio y documentos por alcance es independiente. El ciclo
de respaldo completo fue acreditado en Compose local. Los objetivos funcionales
acordados son RPO ≤24 h y RTO ≤30 min; la última restauración local en esquema
23 reportó RPO 13,659 s y RTO 7,815 s (`status=restored`). La aceptación
productiva, almacenamiento externo y recuperación ante pérdida total siguen
pendientes. Véase
DEC-14 en el SRS y los límites en GAP/VALIDACION_ACTUAL.

La actualización del 15-10-2026 registra cambios del portal de empresa:
`/gestion-cuentas`, perfil de empresa y responsables visibles para ADMIN en
«Ver como empresa». La conversión `company` → `contract_admin` está permitida
si queda otro `company` activo; la protección del último administrador se
mantiene. Estos cambios no modifican las estimaciones ADMIN históricas del corte
13-10. La invitación/aceptación de cuentas existentes y la validación visual
final siguen pendientes; evidencia en `VALIDACION_ACTUAL.md`.

El corte del 10-11-2026 añade la regresión de 71 pruebas y la confirmación del
usuario de que las mutaciones acordadas están revisadas y aparecen en auditoría.
RF-AUD-01 se fija en 90%, PAR/P0, con un único pendiente: revisar valores
anterior/nuevo para permisos/estados y pausa de procesos cuando corresponda.
Ese pendiente se cerró con la confirmación manual del 20-11-2026, que elevó
RF-AUD-01 a 100% IV/P0.

RF-BUS-02 se cierra IV/P0 al 100% para búsqueda, ficha vinculada y
exportaciones probadas: 83 pruebas focalizadas aprobaron y el build frontend
pasó. El listado administrativo independiente de usuarios continúa en RF-USU
y no queda incluido en este cierre. No se realizó recorrido manual de navegador.

El corte del 12-11-2026 eleva RF-CLI-01 de 75% a 80% por el cambio de correo
confirmado y RF-SAL-03 de 90% a 95% por el seguimiento persistido y la
actualización automática de procesos. La interfaz sin salto se contabiliza
dentro de RF-SAL-03 y no se puntúa dos veces. SMTP real, recuperación completa
de contraseña, trazabilidad integral y recuperación distribuida siguen
pendientes. Las cifras son estimaciones de cobertura, no preparación para
producción.

## Resumen ejecutivo

| # | Prioridad | Avance estimado | Estado actual | En síntesis |
|---|---|---:|---|---|
| 1 | Dashboard global | **90%** | **RF-DAS-01 IV (100%); RF-DAS-02 PAR (80%)** | RF-DAS-01 validado con universos y estados de documentos alineados, N/A sin denominador, pruebas y revisión visual confirmada. RF-DAS-02 aún requiere sus series de adopción. |
| 2 | Gestión global de empresas | **90%** | **IV en alcance verificado; rechazo/casos límite pendientes** — RF-EMP-01/02 | Tabla «Empresas (cuentas)» con industria y estado de cuenta; detalle de perfiles y responsables por contrato. Flujo normal de registro/aprobación verificado; falta validar rechazo y transiciones repetidas. |
| 3 | Buscador global | **100%** | **RF-BUS-01 IV (100%); RF-BUS-02 IV/P0 (100%)** | Autorización por categoría, detalle directo y exportación ZIP con concesiones y alcance validados por pruebas focalizadas. El listado administrativo independiente de usuarios queda en RF-USU. |
| 4 | Métricas SaaS | **95,0%** | **Mixto** — RF-MET-01 **IV/100%**, RF-MET-02 **100%**, RF-MET-03 **PAR/85%** | RF-MET-01 validado con pruebas focalizadas de definiciones, UF/periodos, snapshots, series, revisiones IA, agrupamiento visual y NRR; la suite backend completa posterior pasó 565/565 el 29-11. Quedan pendientes propios de RF-MET-03 y la preparación productiva. |
| 5 | Alertas y salud de clientes | **98,3%** | **Mixto:** RF-SAL-01 **IV/100% en alcance resumido**; RF-SAL-02 **IV/100% local**; RF-SAL-03 **ISV/95%** | RF-SAL-02 valida sondas, heartbeat y thresholds locales con seis pruebas focalizadas y evidencia de recuperación Compose. La trazabilidad correlacionada de incidentes sigue pendiente en RF-SAL-03; Azure Blob y SLA productivo no están acreditados. |
| 6 | Usuarios, roles y permisos | **90,0%** | **Mixto:** RF-USU-01 **IV/100%**; RF-USU-02 **PAR/80%** | Invitación por el flujo de empresa; consola ADMIN paginada, revocación/reactivación y transferencia directa a empresa aprobada con motivo/auditoría. La matriz exhaustiva y el aislamiento de RF-USU-02 siguen pendientes. |
| 7 | Auditoría y trazabilidad | **100,0%** | **RF-AUD-01/02/03 al 100% funcional en sus alcances acordados** | RF-AUD-02 cuenta con revisión de eventos, retención, acceso ADMIN auditado, revocación administrativa por acción y protección append-only; 16 pruebas focalizadas pasaron, con un warning no bloqueante. Producción y revisión de históricos permanecen bajo RNF-PRV-01/DEC-08. |
| 8 | Seguridad y aislamiento | **98,8%** | **RF-SEG-01 IV (100%)**; RF-SEG-02 PAR (95%); RF-SEG-03 IV (100%, demo pública temporal); RNF-SEG-01 IV (100%) | El túnel público funciona y la evidencia registrada cubre `/login` y el rechazo anónimo de API; RF-SEG-02 conserva el inventario de otras lecturas sensibles. |

### Estimación global del corte

**Avance funcional ADMIN estimado: 96,5% (97% redondeado)**. Incluye la
actualización de RF-BUS-01 y RF-BUS-02 al 100%, RF-SEG-03 al 100% en el alcance
de desarrollo con ngrok y los
avances documentados de salud, auditoría, privacidad, respaldos e integraciones. No hay
ponderaciones acordadas por criticidad o esfuerzo. No es porcentaje de pruebas
aprobadas, aceptación contractual ni preparación para producción.

La cobertura estimada actual de los 37 requisitos (29 funcionales y 8 no
funcionales) es **95,4% (95% redondeado)** (`3528 / 37`) tras los cierres
funcionales documentados al 29-11, incluido RF-CLI-01 en alcance local/ngrok.
La cifra es la suma de las estimaciones vigentes de cada ficha; no incorpora
ponderación aprobada por esfuerzo ni convierte criterios pendientes en
completados. No se asigna un porcentaje de «listo para producción con datos
sensibles»: siguen abiertos DEC-08, permisos por categoría/recurso, revisión de
históricos y evidencia de aislamiento/mínimo privilegio en un entorno equivalente
a producción.

La nueva cifra combina estimaciones documentadas por requisito con evidencia
de pruebas y ejecución local hasta el 14-11-2026; no es una medición de líneas de
código ni una aceptación de extremo a extremo. Los porcentajes anteriores del
GAP (75–80% general y 55–65% para producción) son históricos y no deben
presentarse como estimación vigente.

## 1. Dashboard global

**Estado:** PAR — RF-DAS-01 y RF-DAS-02.

**Lo que hace hoy**

- Muestra cantidades de empresas, contratos, trabajadores y usuarios; distingue empresas aprobadas, trabajadores acreditados y usuarios con cuenta habilitada.
- Calcula acreditación ponderada por número de documentos obligatorios correctos de empresas aprobadas. También existe un promedio simple por empresa en la respuesta del backend, pero la pantalla presenta el porcentaje global ponderado.
- Muestra documentos pendientes, por vencer y vencidos.
- Presenta una serie mensual y un total de actividad expresados como eventos. No equivale a nuevas empresas, nuevos usuarios ni tiempo efectivo de uso.
- Empresas incluye todos los estados y distingue aprobadas; contratos activos e históricos se separan; trabajadores/equipos excluyen bajas; usuarios excluye ADMIN y muestra habilitados aparte. El porcentaje y los estados documentales usan documentos obligatorios no EMSIPOR de empresas aprobadas. Sin datos evaluables, el porcentaje es N/A.

**Sugerencias y criterios a considerar**

1. Universos del RF-DAS-01 definidos y visibles; revisión visual confirmada por el usuario.
2. Etiquetar la acreditación como porcentaje ponderado por documentos y mostrar numerador/denominador o una explicación accesible.
3. Mantener actividad por eventos separada de crecimiento de adopción.
4. Propuesta de crecimiento: presentar empresas nuevas y usuarios nuevos por mes, con períodos y universos visibles; validar por separado la definición de alta de empresa/usuario y el tratamiento de registros desactivados.
5. Se cubren con datos controlados los estados documentales, exclusiones y denominador cero; revisión visual de RF-DAS-01 confirmada. Los casos de actividad/adopción de RF-DAS-02 siguen pendientes.
6. No presentar métricas comerciales en el Dashboard; mantener MRR y crecimiento comercial en Métricas SaaS.

**Para considerar el punto validado:** definiciones acordadas y visibles, cálculos reproducibles con datos controlados, meses vacíos representados correctamente y ausencia de información personal/documental innecesaria. La propuesta de crecimiento requiere confirmación funcional antes de tratarla como alcance aprobado.

## 2. Gestión global de empresas

**Estado:** RF-EMP-01 **IV** para lectura; RF-EMP-02 **IV** para el flujo normal de registro y aprobación; rechazo y casos límite pendientes de validación.

**Lo que hace hoy**

- El listado recupera las páginas de empresas y presenta industria, estado de cuenta, estado operacional, contratos, trabajadores, actividad y acceso a la ficha agregada.
- Los trabajadores dados de baja no cuentan; el conteo de contratos no filtra por estado.
- El nivel de uso se calcula como cuentas con actividad registrada en los últimos 30 días dividido por las cuentas de la empresa. No representa duración ni necesariamente la proporción de cuentas habilitadas.
- La última actividad es el evento más reciente registrado y puede ser automático, no solo una acción humana.
- La ficha operativa presenta datos agregados, cuentas/perfiles, responsables por contrato y último evento/actor. No muestra RUT, email ni contenido documental en la vista revisada.
- La respuesta de detalle incluye `rejection_reason`, que la pantalla no utiliza; su necesidad para esta vista merece revisión.
- El registro crea empresa y primer usuario en estado pendiente; la aprobación manual de ADMIN cambia la empresa y el usuario a estado aprobado y mantiene el rol `company`. Se confirmó manualmente el 07-10-2026 que la aprobación genera una actualización auditada con la descripción `Cuenta approved por administrador , verificado por mi parte`. El endpoint de rechazo está implementado, pero no se informó una prueba manual de ese recorrido; transiciones repetidas y la validación de auditoría para otros resultados siguen pendientes.

**Sugerencias y criterios a considerar**

1. Conservar los conteos actuales solo si se aprueban expresamente las reglas de inclusión de contratos y trabajadores.
2. Etiquetar el porcentaje como “uso de cuentas con actividad en últimos 30 días” y mostrar su numerador/denominador; no llamarlo tiempo de uso.
3. Etiquetar “última actividad” como evento más reciente y aclarar que puede ser automático.
4. Retirar `rejection_reason` de esta respuesta si no existe una necesidad funcional de mostrarlo aquí; si se necesita, devolverlo solo en la vista/flujo autorizado que lo utiliza.
5. Validar el rechazo con motivo, las transiciones repetidas y el registro de actor/fecha/resultado; comprobar que una solicitud aprobada no se procesa de nuevo sin una regla definida.
6. Probar empresa sin usuarios, sin plan, sin eventos, sin contratos y sin documentos, además de paginación completa.

**Para considerar el punto validado:** lectura completa comprobada; etiquetas coincidentes con las fórmulas; datos sensibles minimizados; ficha correspondiente a la empresa elegida; y aprobación/rechazo con reglas y auditoría verificadas por pruebas y recorrido de interfaz. La aprobación normal y su evento de auditoría están verificados manualmente; el rechazo, las transiciones fuera del flujo normal y su auditoría continúan pendientes.

**Ciclo de contratos (DEC-12, acordado):** la operación ordinaria no debe eliminar físicamente contratos. Se distinguen desactivación temporal y finalización; ambos estados quedan en una sección histórica de solo lectura, se excluyen de totales y alertas operacionales, y no generan nuevas alertas/notificaciones. Las fechas originales siguen corriendo; al restaurar se recalcula el estado y se emiten solo avisos vigentes, sin reproducir los atrasados. `company` gestiona contratos propios, ADMIN globalmente y `contract_admin` solo consulta el histórico dentro de su alcance. Cada transición exige motivo. La implementación inicial está en código; falta validación integral (ver `VALIDACION_ACTUAL.md`).

## 3. Buscador global

**Estado:** RF-BUS-01 **IV (100%)**; RF-BUS-02 **IV/P0 (100%)**.

**Lo que hace hoy**

- Busca empresas, contratos, trabajadores/personas, equipos y usuarios. Cada término parcial separado por espacios debe coincidir con datos del mismo resultado o su empresa asociada.
- Incluye búsqueda por RUT para empresas y sujetos; no asigna RUT propio a las cuentas de acceso ni devuelve el RUT en los resultados.
- Los botones por categoría despliegan las listas de resultados; el panel de referencias permite activar/desactivar empresas, cargos, contratos, tipos y marcas de equipo. Los filtros activos se muestran como chips removibles y se combinan con texto libre. El catálogo limita a 100 los valores dinámicos por categoría e indica si hay más; no muestra datos personales.
- La ficha agregada se abre debajo de la fila concreta elegida; solo se mantiene una abierta y se descartan respuestas tardías al cambiar búsqueda/fila o cerrar.
- El alcance de DEC-02 ya está acordado: cinco categorías, sin administradores de plataforma ni usuarios sin empresa, y fichas sin documentos. El usuario confirmó el funcionamiento de RF-BUS-01 y que la búsqueda no revela tokens ni información sensible. RF-BUS-02 quedó validado en servidor para permisos por categoría, concesiones (titular, vigencia, revocación y alcance), ficha directa y exportación ZIP filtrada. Las pruebas focalizadas aprobaron 83/83 y el build frontend pasó. El listado independiente `GET /admin/users` continúa bajo RF-USU; no se realizó recorrido manual de navegador.

**Sugerencias y criterios a considerar**

1. Validar la matriz actor × categoría × operación (búsqueda, ficha y campos visibles) en servidor en cada solicitud.
2. Verificar que se mantenga la exclusión acordada en DEC-02 de administradores globales y usuarios sin empresa; gestionar estos últimos en sus vistas específicas.
3. Completar pruebas directas de la API y detalles con actores/concesiones válidos e inválidos, y validar alcance, expiración y revocación.
4. Probar exportaciones y confirmar que aplican las mismas restricciones de acceso.
5. Mantener la minimización: sin RUT, documentos, tokens ni campos personales que no sean necesarios para identificar el resultado.

**Para considerar el punto validado:** autorización efectiva y negativa por API para cada categoría y detalle, resultados correctos y minimizados, y recorrido de interfaz probado para filtros, límites y apertura/cierre.

## 4. Métricas SaaS

**Estado:** RF-MET-01 **IV/100%**; RF-MET-02 **100%**; RF-MET-03 **PAR/85%**. La prioridad Métricas SaaS promedia **95,0%**.

**Lo que hace hoy**

- Hay indicadores de clientes activos, usuarios habilitados, DAU/WAU, actividad, revisiones de IA y series comerciales.
- Se cuentan sesiones vigentes usando refresh tokens.
- RF-MET-02 ya mide minutos activos por usuario único mediante heartbeat de sesión autenticada, pestaña visible e interacción reciente; pausa tras cinco minutos inactivo. La duración promedio estimada por sesión ya no se muestra en la interfaz.
- Hay documentos procesados y series mensuales; la API identifica la unidad como revisiones IA y no afirma contar documentos únicos.
- Salud de clientes presenta uso/adopción, usuarios por plan e industria, la condición formal sin actividad (DEC-04) y la señal descriptiva de baja actividad; las categorías se pueden desplegar por separado.
- MRR/ARR se valida con 12,5 UF mensuales y CLP anuales; el resumen expone valor, unidad, fuente y fecha de vigencia de la configuración UF.

**Cierre funcional RF-MET-01 — 28-11-2026:** se validaron definiciones y
fuentes/unidades visibles, valores MRR/ARR conocidos para UF mensual y CLP
anual, ausencia de snapshot frente a cero, revisiones IA frente a documentos
únicos, límites locales y series completas DAU/WAU, agrupamiento visual
`Básico`/`Basico` con IDs preservados, y NRR consolidado con historial de
términos. Siete pruebas focalizadas únicas pasaron en PostgreSQL temporal;
`npm run build` y la comprobación runtime de agrupamiento también pasaron. La
base Compose de desarrollo ya reportaba esquema 26; no se aplicó migración en
esta validación. RF-MET-01 queda IV/100% en el alcance funcional acordado; la
suite backend completa posterior pasó 565/565 el 29-11. Esto no sustituye los
pendientes específicos de RF-MET-03 ni la aceptación productiva.

**Actualización al 13-10-2026:** los indicadores de uso/adopción, usuarios por
plan/industria y clientes de baja actividad se encuentran en Salud de clientes,
con secciones de detalle plegables y ayudas informativas. El tiempo de uso
seguía siendo estimado y la telemetría acordada aún no estaba implementada. El
endpoint global entrega un diccionario de definiciones. El panel etiqueta la
duración como estimada y denomina “revisiones IA procesadas” a la métrica
documental, sin presentarla como cantidad de documentos únicos. La
clasificación sigue visible en la consola, ahora dentro de Salud. DEC-03 define
DAU/WAU como usuarios únicos de empresas con actividad humana, sin ADMIN de
plataforma ni eventos automáticos, usando `America/Santiago`. `past_due` se
muestra aparte como pago atrasado y otros estados no activos/trial como «otro
estado/no activo»; ninguno cuenta como cliente activo. El requisito seguía PAR
por la telemetría pendiente y la fuente/fecha de UF en cada respuesta.

**Actualización RF-MET-02:** se implementó en la tarjeta Tiempo activo medido de
Salud de clientes, con períodos calendario en `America/Santiago`, fechas,
denominador visible y N/A cuando no existen usuarios medidos. Las sesiones
concurrentes se suman; los pings de pestañas compartidas se deduplican. El
backend solo acredita hasta 120 segundos por señal, exige un refresh vigente y
excluye ADMIN. La retención se conecta a DEC-08. Pasaron 28 pruebas focalizadas
y el build frontend. Falta revisión visual de la tarjeta y despliegue de la
migración 20 en el entorno destino. RF-MET-03 sigue parcial; la prioridad
Métricas SaaS promedia 95,0%.

**Sugerencias y criterios a considerar**

1. El diccionario de RF-MET-01 quedó implementado y validado dentro del alcance acordado: nombre, definición, fuente, ventana, unidad y universo.
2. Diferenciar “cuentas habilitadas”, “usuarios con actividad”, DAU/WAU y “sesiones vigentes”; no usarlos como equivalentes.
3. Usar el tiempo activo medido como única métrica de duración visible; no presentar la duración estimada por sesión como sustituto.
4. RF-MET-01 define documentos procesados como revisiones IA, separa sus estados y no los presenta como documentos únicos.
5. Mantener visibles el umbral descriptivo <50%, la ventana temporal y los casos separados sin usuarios/sin actividad; DEC-04 define riesgo formal por cero actividad humana en 30 días.
6. RF-MET-01 expone fuente/vigencia UF y valida MRR/ARR conocido en UF mensual y CLP anual. Mantener el acceso ADMIN y las demás conversiones cubiertas por RF-MET-03.

**Para considerar RF-MET-01 validado:** diccionario acordado, cifras contrastadas con fixtures, ausencia de snapshot diferenciada de cero y etiquetas/unidades/ventanas visibles y coherentes. El requisito queda IV/100% en ese alcance; no implica suite completa ni preparación productiva.

## 5. Alertas y salud de clientes

**Estado:** RF-SAL-01 **IV/100% en alcance resumido**; RF-SAL-02 **IV/100% en alcance funcional local**; RF-SAL-03 **ISV/95%**.

**Lo que hace hoy**

- Calcula empresas con acreditación bajo 70%, contratos con al menos tres documentos requeridos faltantes/vencidos, clientes con baja actividad, vencidos por empresa, morosidad y alertas activas.
- Distingue empresas sin cuentas elegibles y sin documentos evaluables. La ausencia de actividad humana durante 30 días es el criterio formal DEC-04; menos de 50% de cuentas elegibles con actividad se muestra como señal descriptiva, no como riesgo formal por sí sola.
- Los contratos muestran los 25 casos más prioritarios y las alertas las 50 más recientes, con total global exacto. La paginación completa no forma parte del alcance resumido aprobado.
- Salud de clientes presenta uso/adopción, distribución de usuarios por plan e industria y detalles de riesgos por categoría. RF-SAL-01 se validó con cuatro pruebas focalizadas y build frontend.
- En Compose local se verificaron sondas de API, PostgreSQL, Redis/workers y Storage local, además de heartbeat operativo. RF-SAL-02 cuenta con seis pruebas focalizadas actuales aprobadas y recuperación documentada de API, worker, Redis y PostgreSQL. Azure Blob no se probó para evitar operaciones facturables; IA simulada no acredita salud SaaS externa.
- Procesos e incidentes tienen catálogo y acciones; se verificó ejecución distribuida con Celery/Beat. Los defaults operativos de RF-SAL-02 están documentados localmente y no representan SLA; RF-SAL-03 conserva pendiente la trazabilidad correlacionada del incidente.

**Sugerencias y criterios a considerar**

1. Los umbrales formales de RF-SAL-01 están acordados y sus límites se probaron; cualquier cambio requiere actualizar DEC-04. El indicador <50% es descriptivo.
2. Mantener las categorías explícitas de empresa sin usuarios, sin actividad y sin documentos evaluables.
3. Mantener visible que las listas son top-25/top-50 y el total indicado no es el número de filas mostradas.
4. Mantener el límite del cierre local de RF-SAL-02: no inferir disponibilidad de un worker por una cola vacía ni presentar defaults como SLA; no se acredita Azure Blob ni redelivery de tareas en curso.
5. Completar trazabilidad de incidentes con actor, resultado, tiempos y correlación consultables; asociar empresas solo con evidencia verificable.

**Cierre RF-SAL-01:** IV/100% en el alcance resumido aprobado, con cuatro pruebas focalizadas y build frontend. Es independiente del cierre local IV/100% de RF-SAL-02 y no cierra RF-SAL-03 ni implica preparación productiva.

## 6. Usuarios, roles y permisos

**Estado:** Mixto — RF-USU-01 IV/100% en alcance simplificado; RF-USU-02 PAR/80%.

**Lo que hace hoy**

- Existen roles `admin`, `company` y `contract_admin`, alcance por empresa/contrato, listado y cambios administrativos de estado.
- El esquema actual vincula cada usuario a un único `company_id` y un único `contrato_id`; no permite membresías multiempresa ni varios contratos por cuenta `contract_admin`.
- La invitación y activación se realizan en el flujo existente de la empresa: `/gestion-cuentas` crea una cuenta con rol/contrato y envía el enlace; no se añade una invitación global ADMIN.
- En el portal, el registro solicita el nombre del usuario inicial y el perfil personal permite editar nombre, correo y contraseña. En «Ver como empresa», `/perfil` muestra el perfil de la empresa (nombre/correo editables; RUT/estado de solo lectura), no la identidad personal de ADMIN.
- `/gestion-cuentas` lista, busca, pagina y administra cuentas del tenant. En `/contratos`, ADMIN impersonando puede ver y gestionar responsables. Se puede asignar una cuenta `company` a un contrato con confirmación doble; el API conserva `ULTIMO_ADMINISTRADOR` si sería el último usuario `company` activo. Cuentas `contract_admin` existentes pueden reasignarse entre contratos.
- La regresión `tests/test_auth.py` + `tests/test_tenants.py` pasó 71/71 el 15-10-2026. El 18-11-2026 se completó la invitación de cuentas nuevas: `/company/usuarios` crea la cuenta dentro del `company_id`, asigna el rol y el contrato de acceso, entrega el enlace de activación por SMTP y `/reset` crea la contraseña. La transferencia directa ADMIN está aprobada; el flujo de solicitud iniciado por una cuenta de empresa queda fuera del alcance.
- La reactivación de cuentas e invalidación de sesiones anteriores está implementada y probada: cuentas revocadas no conservan acceso API ni refresh token; reactivar exige nuevo login. La API exige esquema v26; no se afirma que cada entorno destino esté ya migrado.
- El listado ADMIN muestra 25 cuentas por página, con búsqueda, ordenamiento, totales y navegación. La regresión acotada crea 10 cuentas y recorre cuatro páginas (`page_size=3`), comprobando que no hay omisiones ni duplicados.
- Backend valida que el contrato pertenezca a la empresa; la interfaz puede enviar combinaciones inválidas que backend rechaza.
- El último acceso se conserva en `last_login_at`, pero no sustituye un historial de autenticación.
- Desde la consola ADMIN, cambios de rol, empresa o contrato requieren confirmación contextual y motivo de al menos 12 caracteres. La transferencia reemplaza la empresa, se limita a destinos aprobados, no hereda contratos, queda auditada e invalida sesiones. DEC-13 se actualiza a transferencia directa ADMIN, aprobada por el usuario el 28-11-2026.

**Sugerencias y criterios a considerar**

1. Completar la matriz de roles y permisos por empresa/contrato, incluyendo ADMIN y cuentas sin empresa; esto continúa en RF-USU-02.
2. Probar en profundidad que cambiar cuerpo, URL o identificadores nunca permita acceder a otra empresa/contrato.
3. Mantener la validación atómica de rol, empresa y contrato y las pruebas de aislamiento bajo RF-USU-02.
4. Transferir directamente solo a empresas aprobadas; asignar explícitamente cualquier contrato de destino. La operación requiere motivo, queda auditada e invalida sesiones, según DEC-13 actualizado.
5. La invitación global ADMIN no se implementa en este alcance: las nuevas cuentas se invitan desde el portal de empresa y ADMIN las gestiona después.
6. La validación productiva/migración de cada entorno y el historial de autenticación no forman parte del cierre funcional RF-USU-01; revisar el primero antes de operar en destino y seguir el segundo en RF-AUD-02.

**Para considerar el punto validado:** matriz probada contra API, aislamiento empresa/contrato, ciclo completo de usuario y navegación sin omisiones; ninguna cuenta revocada conserva acceso o refresh válido.

## 7. Auditoría y trazabilidad

**Estado:** 100% funcional en los alcances acordados — RF-AUD-01/02/03.

**Lo que hace hoy**

- `auth.py` persiste ingresos exitosos/fallidos, cierres, rotaciones y reutilización de refresh revocado, correlacionados por sesión y sin guardar contraseñas ni tokens.
- `/admin/audit` permite filtrar el historial global y está restringido a ADMIN; la consulta también deja una traza de auditoría.
- La revocación administrativa invalida las sesiones mediante `auth_version` y revoca refresh tokens activos. Se acepta un evento por acción con actor y usuario afectado; no se exige un evento separado por sesión.
- `ops_retencion` aplica 12 meses a `actividad`. La base impide UPDATE/DELETE ordinarios; la purga de retención está limitada a una función/rol controlado. No se exige una cadena criptográfica.
- Los cambios administrativos registran actor, motivo y valores anteriores/nuevos en los campos acordados. La exportación de negocio se mantiene bajo RF-AUD-03/DEC-11.
- DEC-11 acuerda exportación ZIP con un CSV por tipo de entidad en `/datos` y archivos en `/archivos/<tipo>/<id>/`, con nombre saneado y ruta en el CSV; incluye relaciones por defecto con opción de excluir categorías, motivo obligatorio y descarga inmediata sin conservar el paquete después de transferirlo. No hay topes funcionales; si falla, se cancela y borra el paquete incompleto, sin reintento automático, con opción de iniciar uno manual. Debe excluir secretos y auditarse por recurso. Viabilidad ante grandes volúmenes y pruebas de autorización/transferencia pendientes.

**Pendiente fuera del cierre funcional**

- Obtener aprobación de aplicabilidad de DEC-08 antes de datos reales y verificar fuentes externas como Log Analytics.
- Inventariar y documentar el tratamiento de históricos antes del go-live. Esto permanece en RNF-PRV-01 y no invalida el cierre funcional de RF-AUD-02.
- Se ejecutaron 16 pruebas focalizadas (0 fallidas; un warning no bloqueante) en `tests/test_auth.py`, `tests/test_privacidad.py`, `tests/test_operacion.py` y `tests/test_ops.py`; el comando y los casos están en `VALIDACION_ACTUAL.md`.

**Criterio de cierre funcional:** historial persistente y minimizado; consulta global autorizada y auditada; retención de 12 meses; protección append-only con purga controlada; revocación administrativa por acción con actor y usuario afectado. Este cierre no representa aprobación legal ni preparación productiva.

## 8. Seguridad y aislamiento de datos

**Estado:** RF-SEG-01 IV/100%; RF-SEG-02 PAR/95%; RF-SEG-03 IV/100% para
demo pública temporal con datos sintéticos;
RNF-SEG-01 IV/100%.

**Lo que hace hoy**

- Hay filtros de autorización en la aplicación, dependencias y políticas RLS empresariales definidas.
- Las pruebas focalizadas incluyen aislamiento. El usuario confirmó en el entorno destino roles separados y denegaciones; la configuración Compose de desarrollo aún usa superusuario PostgreSQL y no prueba ese entorno.
- El alcance contractual se comprueba en la API según DEC-10; no se adopta una política RLS contractual independiente.
- ADMIN conserva privilegio global; no hay flujo completo de acceso excepcional temporal/limitado a documentos sensibles.
- RNF-SEG-01 está validado para el entorno destino. RF-SEG-01 queda cerrado;
  RF-SEG-02 conserva el inventario de lecturas sensibles pendiente. RF-SEG-03
  cubre la demo pública temporal ngrok con datos sintéticos; el usuario
  confirmó que el túnel funciona y la evidencia manual registrada verificó
  `/login` y el rechazo anónimo de una ruta protegida de API. La preparación
  productiva queda fuera de este requisito.
- Emisión de URL documental requiere motivo y controles de pertenencia, pero la auditoría de toda lectura sensible/exportación sigue parcial.

**Sugerencias y criterios a considerar**

1. Probar con empresas A/B y dos contratos de A: lectura, listado, modificación, eliminación, archivos y exportaciones; comprobar denegación cruzada.
2. Ejecutar pruebas con credenciales equivalentes a producción: API/worker sin superusuario, `BYPASSRLS` ni propiedad de tablas.
3. Aplicar DEC-10: exigir autorización de API y credenciales de mínimo privilegio; evaluar RLS contractual como defensa adicional solo si la propagación confiable del contexto y las pruebas para API, workers, ADMIN y agregados son viables. No presentarlo como implementado antes de validarlo.
4. Definir mínimo privilegio para ADMIN y acceso excepcional por capacidad, recurso y duración; selección de empresa no debe equivaler a acceso ilimitado.
5. Exigir actor, cuándo, recurso y motivo en accesos excepcionales; probar autorización/denegación por API.
6. Revisar dashboards, logs, respuestas, reportes y exportaciones para retirar RUT, documentos y PII que no sean necesarios.
7. Validar secretos, recuperación de cuenta, semillas demo y migraciones en configuración de producción aislada.
8. RF-SEG-03 se cerró en el alcance acordado con login y rechazo de API
   anónima verificados; mantener solo datos sintéticos y detener el túnel al
   terminar.

**Criterio RNF-SEG-01:** el usuario confirmó roles de mínimo privilegio separados, RLS efectivo bajo roles reales, denegaciones multiempresa/contrato en el entorno destino, secretos fuera de código/configuración pública, y cumplimiento de la condición DEC-10 (RLS contractual no adoptado o validado con pruebas SQL directas). Este RNF queda IV/100%; los pendientes de acceso sensible, auditoría y revisión de privacidad corresponden a otros requisitos.

## Orden sugerido de revisión

1. Confirmar definiciones de métricas y universos (puntos 1 y 4).
2. Cerrar matriz de roles/alcances y seguridad (puntos 6 y 8), prerrequisito para permisos del buscador y accesos sensibles.
3. Completar auditoría de operaciones y lecturas (punto 7).
4. Cerrar buscador, gestión de empresas y salud con esas reglas aplicadas (puntos 2, 3 y 5).
5. Ejecutar regresión integral y recorridos de navegador; registrar evidencia, límites y decisiones aprobadas.

La secuencia es una propuesta de trabajo, no un cambio automático de alcance. Cada requisito conserva su estado del SRS hasta que exista evidencia de sus criterios de aceptación o una decisión explícita sobre alcance.
