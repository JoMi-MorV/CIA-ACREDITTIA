# SRS — Acredittia

Especificación de requisitos de software · versión 1.33 · 02-12-2026

**Estado documental:** evidencia acumulada de pruebas focalizadas y suite backend completa ejecutada el 29-11-2026 en PostgreSQL temporal (**565/565 aprobadas, 0 fallidas, código de salida 0 y 1 warning** de compatibilidad/deprecación Starlette/httpx; **8923,53 s / 2 h 28 min 43 s**, finalizada aproximadamente a las 16:00 hora local). RF-MET-01, RF-SAL-01/02, RF-USU-01, RF-CLI-01/04/08 y RNF-OPE-01 quedan validados funcionalmente en sus alcances acordados. RNF-UX-01 alcanza 95% para la línea base funcional de teclado, etiquetas y estados; la validación responsive en dispositivos permanece pendiente. El 28-11 se ejecutaron pruebas focalizadas del seed demo NRR/LTV (1 aprobada) y de RF-SAL-02 (6 aprobadas); el 29-11 RF-CLI-01 se cierra documentalmente en alcance funcional local/ngrok con pruebas focalizadas existentes y confirmación manual reportada. La ejecución completa no sustituye la validación de extensiones reales, la aceptación integral ni la preparación productiva. DEC-08 queda acordada como política interna funcional; esto no constituye aprobación legal ni certificación de producción.

> **Adición funcional de límites operacionales por plan — 01-12-2026:** se aplican los límites del plan vigente en invitaciones/reactivaciones de usuarios y en la asociación de faenas distintas a contratos activos; restaurar un contrato también revalida el cupo. El cómputo y sus exclusiones están descritos en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md). Las pruebas automatizadas focalizadas quedaron **pendientes**: se retiraron por solicitud del usuario luego de que la ejecución se bloqueara. La revisión manual del código no se presenta como aprobación de pruebas ni como certificación productiva.

> **Ajuste de interfaz de procesos ADMIN — 02-12-2026 (versión 1.33):** en la tabla de procesos críticos y programados se mantiene visible el estado resumido de la última ejecución, pero se oculta su descripción/mensaje. El mensaje y el detalle del error continúan disponibles en el historial expandible del proceso. No cambia la persistencia, la API, ni la ejecución de los procesos.

> **Actualización de regresión completa — 29-11-2026 (versión 1.32):** tras validar focalizadamente las 20 pruebas que fallaron en la corrida inicial, la suite backend completa se repitió y pasó **565/565**, con **0 fallidas y código de salida 0**, en **8923,53 s (2 h 28 min 43 s)**. Finalizó aproximadamente a las **16:00 hora local**. Se reportó **1 warning no bloqueante de compatibilidad/deprecación entre Starlette y httpx**. Usó PostgreSQL temporal; el fixture sustituye `citext` y neutraliza `pg_trgm`. Evidencia y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Cierre funcional RF-SAL-02 — 28-11-2026:** se reconoce IV/100% para monitoreo operacional funcional en Compose local. Las seis pruebas focalizadas actuales pasan y la recuperación local de API, worker, Redis y PostgreSQL está registrada; los umbrales se documentan como defaults locales, no como SLA. Al cierre del 28-11 no se había repetido la suite completa; la ejecución general posterior del 29-11 pasó 565/565 (código 0, un warning no bloqueante Starlette/httpx, finalizada aproximadamente a las 16:00). Azure Blob, disponibilidad/SLA productivo, pérdida total y redelivery end-to-end de tareas en curso permanecen fuera del cierre; las brechas de trazabilidad de incidentes pertenecen a RF-SAL-03.

> **Cierre funcional RF-CLI-01 — 29-11-2026:** queda **IV/100% en el alcance funcional local/ngrok acordado**. Registro, login, recuperación, perfil y cambio seguro de correo quedan cubiertos por el comportamiento actual y la evidencia focalizada existente; el usuario confirmó el funcionamiento local de autenticación y recuperación mediante ngrok. La entrega productiva del correo, el remitente corporativo, la URL HTTPS definitiva y la reputación/entregabilidad son preparación de despliegue, no brechas funcionales de este cierre. No se afirma una prueba real de entrega de recuperación o cambio de correo en producción.

> **Reconciliación vigente — 29-11-2026:** al subir RF-CLI-01 de 80% a 100% en su alcance acordado, el avance de las 37 fichas queda en **3.528/37 (95,4%)**, con **13 requisitos bajo 100%**. El promedio ADMIN se mantiene en **96,5%**; Alertas y salud, **98,3%**; P0/P1/P2: **95,0% / 96,3% / 92,5%**. Son promedios documentales y no modifican el NO-GO productivo.

> **Cierre funcional RF-SAL-01 (28-11-2026, versión 1.23):** RF-SAL-01 queda **IV/100% dentro del alcance resumido acordado**. Se conservan los criterios DEC-04: acreditación bajo 70% con documentos obligatorios evaluables; tres o más documentos requeridos faltantes/vencidos por contrato; y riesgo por ausencia de actividad humana durante 30 días en empresas aprobadas con al menos una cuenta elegible (aprobada, activa y no ADMIN). El umbral de menos de 50% de cuentas elegibles con actividad se mantiene como señal descriptiva, no como criterio formal de riesgo. Las empresas aprobadas sin cuentas elegibles o sin documentos evaluables se identifican aparte. El umbral contractual solo cuenta documentos obligatorios. Contratos y alertas informan el total exacto y presentan, respectivamente, los 25 contratos más prioritarios y las 50 alertas más recientes, sin paginación, según el alcance aprobado. Pasaron 4 pruebas focalizadas en PostgreSQL temporal y `npm run build`; hubo un warning no bloqueante de Starlette/httpx. La suite backend completa posterior pasó 565/565 el 29-11. Este resultado no acredita preparación productiva.

> **Cierre funcional RF-USU-01 (28-11-2026, versión 1.24):** RF-USU-01 queda **IV/100% en alcance simplificado**. Las nuevas cuentas se invitan desde el flujo existente de la empresa; no se agrega invitación global ADMIN. La consola gestiona cuentas existentes, con paginación, revocación/reactivación y transferencia directa a empresa aprobada según DEC-13. La matriz exhaustiva y el aislamiento por combinación rol/empresa/contrato permanecen en RF-USU-02. La evidencia focalizada y sus límites están en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md); esto no acredita preparación productiva ni migración de cada entorno.

> **Cierre funcional RF-CLI-08 (28-11-2026, versión 1.25):** RF-CLI-08 queda **IV/100% en el alcance funcional reducido acordado por el usuario**. Comprende perfil personal, administración de cuentas de la empresa desde `/gestion-cuentas`, invitación/activación, roles `company`/`contract_admin`, asignación de un contrato, baja/reactivación, protección del último administrador activo y aislamiento por tenant/contrato. No exige invitación global ADMIN, membresía multiempresa ni solicitudes de transferencia entre empresas iniciadas por usuarios. La evidencia y exclusiones quedan en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md). El remitente/dominio productivo y el acceso desde un dispositivo externo son preparación de despliegue, no brechas funcionales de esta ficha.

> **Cierre funcional RF-CLI-04 (28-11-2026, versión 1.27):** RF-CLI-04 queda **IV/100% en el alcance local con revisión IA simulada**, alcance aceptado por el usuario. Incluye la carga directa a almacenamiento mediante URL firmada, validación de extensiones y tamaño, confirmación del archivo, descarga auditada y revisión asíncrona que aplica resultados y alertas. La simulación es el comportamiento acordado; sus resultados son demostrativos y no constituyen una validación real del documento. No se exige integrar ni validar un proveedor IA real ni acreditar preparación productiva. El panel de Sistemas identifica el backend como simulado; el usuario acepta la presentación actual del resultado en el expediente. La evidencia y los límites quedan en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Reconciliación tras RF-CLI-04 — 28-11-2026:** al actualizar RF-CLI-04 de 75% a 100% en el alcance aceptado, la suma estimada de las 37 fichas pasa de 3.418 a **3.443/37 (93,1%)**. Quedan **16 fichas bajo 100%**. El promedio P1 pasa de 92,2% a **93,3%**; P0 se mantiene en 95,0%, P2 en 89,2% y el promedio de las ocho áreas ADMIN en 95,7%. Son promedios aritméticos documentales: no ponderan esfuerzo ni cambian el estado NO-GO productivo.

> **Cierre funcional RNF-OPE-01 (28-11-2026, versión 1.28):** RNF-OPE-01 queda **IV/100% para observabilidad y recuperación funcional en el entorno local Compose**. Se aceptan `/health` como liveness y `/health/esquema` como readiness; la caída de PostgreSQL observada devuelve 500 en readiness (no 2xx), mientras una versión de esquema incompatible devuelve 503. El heartbeat y las sondas distinguen API, PostgreSQL, Redis/workers, Storage y servicios monitorizados; registran degradación/caída y recuperación con los umbrales de configuración actuales. El 20-11 se detuvieron y recuperaron por separado API, worker, Redis y PostgreSQL; todos volvieron a estado operativo. Las pruebas focalizadas cubren sondas y thresholds, expiración de heartbeat y reintentos de ejecuciones operativas. No se afirma una garantía end-to-end de redelivery de trabajos en curso tras matar un worker, ni un SLA, uptime objetivo o readiness productivo. Azure Blob se presenta como no verificado; respaldo/recuperación ante pérdida total e investigación correlacionada de incidentes pertenecen a RNF-REC-01/RF-SAL-03. Evidencia y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Reconciliación tras RNF-OPE-01 — 28-11-2026:** al actualizar RNF-OPE-01 de 75% a 100% en el alcance local acordado, la suma estimada de las 37 fichas pasa de 3.443 a **3.468/37 (93,7%)**. Quedan **15 fichas bajo 100%**. El promedio P1 pasa de 93,3% a **94,5%**; P0 se mantiene en 95,0%, P2 en 89,2% y el promedio de las ocho áreas ADMIN en 95,7%. Son promedios aritméticos documentales: no ponderan esfuerzo ni cambian el estado NO-GO productivo.

> **Cierre parcial RNF-UX-01 (28-11-2026, versión 1.29):** avance **95%** para la línea base funcional de escritorio: nombres de controles, foco visible, navegación y confinamiento de foco en diálogos, y anuncio de estados de error/carga/vacío. Se deja expresamente pendiente el 5% asociado a validación responsive en dispositivos; la existencia de CSS adaptable no se presenta como prueba en teléfonos/tabletas. No se declara conformidad WCAG ni compatibilidad exhaustiva de navegadores. Alcance y evidencia en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Reconciliación tras RNF-UX-01 — 28-11-2026:** al subir RNF-UX-01 de 75% a 95% en el alcance solicitado, la suma estimada de las 37 fichas pasa de 3.468 a **3.488/37 (94,3%)**. Permanecen **15 fichas bajo 100%**. P0 se mantiene en 95,0%, P1 en 94,5% y P2 pasa de 89,2% a **92,5%**; el promedio de las ocho áreas ADMIN permanece en 95,7%. Son promedios aritméticos documentales; no ponderan esfuerzo ni cambian el estado NO-GO productivo.

> **Datos demo para NRR y LTV/CAC — 28-11-2026 (versión 1.26):** la semilla idempotente crea una cohorte histórica explícitamente sintética para dos cuentas demo. En la base local de desarrollo, la API calculó NRR **110,00%** para noviembre; los supuestos CAC **$500.000 CLP** y margen bruto **80%**, guardados por el endpoint auditado, produjeron LTV/CAC **365,9×**. No son resultados comerciales reales ni datos de producción. La prueba focalizada `tests/test_demo_seed.py` pasó (1 aprobada); la suite backend completa posterior pasó 565/565 el 29-11. Evidencia y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Corte intermedio tras RF-USU-01 y previo a RF-CLI-08 — 28-11-2026:** al cerrar RF-USU-01 en alcance simplificado, la suma estimada de las 37 fichas pasa de 3.368 a **3.393/37 (91,7%)**. El promedio de ocho áreas ADMIN queda en **95,7%**; Usuarios, roles y permisos en **90,0%**. Los promedios P0/P1/P2 son **95,0% / 91,0% / 89,2%**. Son estimaciones documentales, no ponderación por esfuerzo ni preparación productiva.

> **Reconciliación tras RF-CLI-08 — 28-11-2026:** al actualizar RF-CLI-08 de 75% a 100% en el alcance reducido, la suma estimada pasa a **3.418/37 (92,4%)**. El promedio P1 pasa de 91,0% a **92,2%**; P0 se mantiene en 95,0%, P2 en 89,2% y el promedio de las ocho áreas ADMIN en 95,7%. Promedios aritméticos documentales: no ponderan esfuerzo ni cambian el estado NO-GO productivo.

> **Cierre funcional RF-MET-01 (28-11-2026, versión 1.21):** RF-MET-01 queda **IV/100% dentro del alcance funcional acordado**. Se validaron definiciones y unidades visibles; la configuración UF informa valor, fuente y fecha de vigencia; MRR/ARR tiene casos conocidos para UF mensual y CLP anual. DAU/WAU usa ventanas calendario `America/Santiago`, excluye ADMIN y eventos sin usuario, y publica series completas de 30 días/12 semanas; las cuentas habilitadas requieren estar aprobadas y activas. La serie MRR distingue un snapshot histórico ausente de un snapshot explícito en cero, y las revisiones IA no se presentan como documentos únicos. El alias visual `Básico`/`Basico` conserva los IDs comerciales; el NRR continúa consolidado, con historial de términos y períodos pre-migración sin dato. Se ejecutaron 7 pruebas focalizadas únicas en PostgreSQL temporal (0 fallidas; dos ejecuciones mostraron un warning no bloqueante de Starlette/httpx), pasó `npm run build` y una comprobación runtime del agrupamiento con datos sintéticos. La BD Compose de desarrollo ya reportaba esquema 26; no se ejecutó una migración durante esta validación. La suite backend completa posterior pasó 565/565 el 29-11; esto no representa aceptación de producción.

> **Notificaciones y eliminación de solicitudes de empresa — 25-11-2026 (versión 1.19):** el registro de empresa queda pendiente de ADMIN. Al aprobar una solicitud pendiente se envía un correo de bienvenida; al rechazarla se notifica el motivo. Si falla SMTP, la decisión permanece guardada y el panel advierte del fallo; una respuesta positiva de SMTP no garantiza entrega final. ADMIN puede eliminar permanentemente desde Empresas solo cuentas rechazadas sin datos operacionales, liberando RUT/correo. Los eventos de auditoría append-only se conservan sin modificarlos ni eliminarlos, con el UUID histórico de empresa; la migración v25 retira la FK que impedía esta conservación. La validación focalizada pasó **7/7 pruebas**, incluida la migración de respaldo v22 a v25, con un warning deprecado de Starlette/httpx; el build frontend pasó. No se ejecutó la suite completa ni se desplegó la migración en Docker. Esta adición queda fuera de las 37 fichas y no modifica los porcentajes de avance. Detalle en [README_CLIENTE.md](../README_CLIENTE.md#112-gestion-global-de-empresas).

> **Cancelación autogestionada del servicio — 25-11-2026 (versión 1.18):** se agrega en **Planes y servicios** la opción para que una cuenta `company` programe la cancelación sin autorización ADMIN. La suscripción conserva su registro y los datos de la empresa; el acceso sigue completo hasta el fin del periodo vigente y luego pasa a solo lectura. La API bloquea escrituras de cuentas `company` y `contract_admin` tras ese vencimiento, pero mantiene lectura, reactivación y solicitudes de cambio de plan. No hay cobros en línea ni baja/eliminación de la empresa. Las pruebas focalizadas de cancelación, lectura y reactivación pasaron **2/2**, y el build frontend pasó; no se ejecutó la suite completa. Esta adición sigue fuera de las 37 fichas y no modifica los porcentajes de avance.

> **Confirmación del flujo de autorizaciones de planes — 25-11-2026 (versión 1.17):** el usuario confirma que el flujo funciona bien. Las solicitudes de cambio de plan y regularización se presentan a ADMIN en una notificación sobre la tabla de empresas, con empresa, solicitud, motivo y fecha, y se pueden aprobar o rechazar desde esa bandeja o desde el detalle de la empresa; ambas decisiones registran el motivo. Aprobar un cambio aplica el plan solicitado y conserva estado y período, sin cobrar. Aprobar una regularización aplica el override auditado a `al_dia` sin cambiar ni marcar facturas como pagadas. Es una adición fuera de las 37 fichas de la línea base; no se asigna requisito ni se modifican los porcentajes de avance. Detalle funcional en [README_CLIENTE.md](../README_CLIENTE.md#58-planes-suscripciones-y-facturas).

> **Cierre RF-SEG-03 — 25-11-2026 (versión 1.14):** el usuario acepta el túnel ngrok público para la demo temporal y confirmó que ya funciona. La evidencia manual del 20-11 verificó la carga de `/login` y el rechazo anónimo de una ruta protegida de API; el overlay solo expone el frontend y usa datos sintéticos. RF-SEG-03 queda **IV/100% dentro del alcance de desarrollo acordado**. Esto no declara que la URL sea privada ni que exista preparación productiva. El avance estimado global es **3.288/37 (88,9%)**; ADMIN **90,8%**; P0/P1/P2 **95,0% / 86,3% / 89,2%**.

> **Cierre funcional RF-AUD-02 — 25-11-2026 (versión 1.15):** la revisión de código confirma eventos de autenticación minimizados y correlacionados, consulta global restringida y auditada para ADMIN, retención técnica de 12 meses y protección append-only con purga controlada. Se acepta que la revocación administrativa deje un evento por acción con actor y usuario afectado, sin exigir un evento separado por cada sesión; se acepta integridad append-only sin cadena criptográfica. RF-AUD-02 queda **IV/100% en el alcance funcional actual**. El cierre no elimina el bloqueo P0 de DEC-08/RNF-PRV-01 para producción con datos reales. El avance estimado global queda en **3.318/37 (89,7%)**; ADMIN **92,0%**; P0/P1/P2 **95,0% / 87,7% / 89,2%**.

> **Validación focalizada RF-AUD-02 — 25-11-2026 (versión 1.16):** se ejecutaron 16 pruebas focalizadas sobre autenticación, minimización, consulta auditada, retención, append-only, acceso ADMIN y revocación administrativa: **16 aprobadas, 0 fallidas**. Quedó un warning de deprecación Starlette/httpx, no bloqueante. No se validó producción ni la aprobación legal/contractual de DEC-08.

> **Adición funcional de planes y servicios — 23-11-2026 (versión 1.11):** se incorporan al portal de empresa la consulta del catálogo y la suscripción vigente, la contratación inicial con trial de 30 días y el cambio/reactivación de plan sin cobro en línea; ADMIN ve el plan asociado a la empresa como dato informativo en Usuarios, roles y permisos. El plan pertenece a la empresa y no a cada usuario. Esta funcionalidad no estaba expresada por un requisito de las 37 fichas: `RF-MET-03` cubre detalle comercial/MRR/UF de ADMIN, y `RF-USU-01` el ciclo de vida de usuarios, no la contratación de servicios. Se registra como adición fuera de la línea base, sin asignar un identificador, prioridad ni puntuación. La brecha de interfaz identificada por el usuario queda cubierta en implementación; no se considera cerrada la validación de extremo a extremo. No hay pasarela de pago y la interfaz actual no ofrece cancelación ni historial de facturas. **Al registrarse esta adición el 23-11, los límites del catálogo aún no se aplicaban; la actualización del 01-12 incorpora su validación operacional.** Evidencia y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md); descripción funcional en [README_CLIENTE.md](../README_CLIENTE.md).

> **Actualización por recorrido manual — 20-11-2026 (versión 1.10):** el usuario confirmó aislamiento entre empresas A/B en listados, detalles, cambios, archivos y exportaciones; alcance de `contract_admin`; concesión ADMIN con motivo, alcance y revocación; y auditoría de cambios de permisos/roles, estados y pausa/reanudación, con valores anterior/nuevo, actor, fecha, objeto, resultado y motivo, sin secretos/PII innecesaria. RF-AUD-01 sube de **90% a 100% (IV)** en su alcance funcional. El área ADMIN Auditoría sube de **86,7% a 90,0%** y el promedio de ocho áreas ADMIN de **89,3% a 89,7%**. La suma de las 37 fichas sube de **3.243 a 3.253 puntos**, de **87,6% a 87,9%**; P0 pasa de **90,0% a 91,1%** (9 fichas), mientras P1 y P2 permanecen en 86,3% y 89,2%. RF-SEG-01 y RNF-SEG-01 ya estaban al 100%; RF-SEG-02 permanece en 95% por lecturas sensibles no inventariadas y validación de despliegue. El usuario también reportó verificados manualmente reintentos y alertas, pero no se detallaron escenarios ni umbrales; RF-SAL-02/03 conservan por ahora sus porcentajes de 80%/95%. Esta evidencia reportada no certifica producción ni cambia el NO-GO.

> **Cierre RNF-REP-01 — 19-11-2026 (versión 1.08):** se añadieron locks de ejecución y pruebas para Python con versiones exactas y hashes, y Docker instala el lock de ejecución con `--require-hashes`. Frontend usa `npm ci` en Docker. Los locks se compilaron en Python 3.12/Linux para resolver también dependencias específicas de despliegue, y la instalación del lock de pruebas se validó en un entorno virtual Windows. La regresión con ese lock pasó **532 pruebas, 0 fallidas y 1 warning** no bloqueante en 1297.33 s; los builds de frontend y las imágenes frontend/backend finalizaron correctamente. RNF-REP-01 queda **IV/100% para el control reproducible de dependencias de aplicación**. La suma de las 37 fichas sube a **3.243/37 (87,6%)** y P1 a **86,3%**; ADMIN permanece en 81,8%, P0 en 90,0% y P2 en 89,2%. Se conservan las etiquetas actuales de imágenes base; no se incluyen digest, paquetes APT ni auditoría de vulnerabilidades. `npm ci` reportó 4 avisos de auditoría, que requieren seguimiento separado y no se consideran resueltos por este cierre.

> **Reconciliación de avance ADMIN — 19-11-2026 (versión 1.09):** se recalcularon las ocho áreas ADMIN como promedio simple de las estimaciones de sus fichas SRS asociadas, sin ponderarlas por tamaño del área: Dashboard 90,0%; Gestión de empresas 100,0%; Buscador 100,0%; Métricas SaaS 86,7%; Alertas y salud 83,3%; Usuarios y permisos 77,5%; Auditoría 86,7%; Seguridad y aislamiento 90,0% (incluye RF-SEG-01/02/03 y RNF-SEG-01). El promedio de las ocho áreas era **89,3%**. La media global de las 37 fichas era **3.243/37 (87,6%)** y los promedios P0/P1/P2 eran **90,0% / 86,3% / 89,2%**. Estos valores son estimaciones, no aceptación ni preparación para producción; las fichas que conservan etiquetas de propuesta inicial requieren revisión de vigencia. El 100% de RF-EMP-02 se refiere al flujo normal de aprobación y no cierra el rechazo ni los casos límite.

> **Objetivos de recuperación — 19-11-2026 (versión 1.05):** se acuerdan RPO ≤24 horas y RTO ≤30 minutos. La última restauración local informó RPO 13,659 s, RTO 7,815 s, estado `restored` y esquema 23; cumple ambos objetivos para esa ejecución. Se descarta una prueba separada en staging para cerrar el alcance funcional local. Para sostener el RPO, el job se programa diariamente a las 02:00 `America/Santiago`; permanece pausado hasta configurar y habilitar el respaldo, y requiere monitoreo. La medición local no certifica el cumplimiento en producción ni una recuperación ante pérdida total del entorno.

> **Suite backend completa — 19-11-2026 (versión 1.06):** `python -m pytest -q` desde `BASE/app/backend` pasó **526 pruebas, 0 fallidas y 1 warning** no bloqueante de Starlette/httpx en **1200.50 s**. Se ejecutó tras las correcciones de migraciones y respaldos, usando PostgreSQL temporal. El fixture sustituye `citext` y neutraliza `pg_trgm`; el resultado acredita la regresión ejecutada, pero no valida esas extensiones reales ni certifica producción.

> **Cierre RF-CLI-09 en alcance reducido — 19-11-2026 (versión 1.07):** por decisión del usuario, el requisito cubre la gestión segura de credenciales de integración y el SMTP transaccional. Se difieren las sincronizaciones externas de SIGA, WorkMate, MetaContratas, Webcontrol y Google Drive, WhatsApp saliente y el despacho de notificaciones por evento; no se consideran entregables de este alcance. El usuario confirmó que producción usa Key Vault y que la identidad de API puede escribir/rotar y eliminar credenciales. La regresión focalizada pasó **70 pruebas, 0 fallidas y 1 warning** no bloqueante. RF-CLI-09 queda IV/100% solo para el alcance reducido, no como certificación de conectores externos.

> **Actualización DEC-14 — 18-11-2026 (versión 1.03):** la exportación de consola ADMIN se limita a resúmenes globales agregados y datos generales de salud/procesos. PDF y ZIP CSV+JSON ya no contienen filas identificables de empresas, usuarios, contratos, documentos o actividad individual; la exportación de negocio con alcance por empresa/contrato/persona/equipo y archivos permanece separada bajo RF-AUD-03/DEC-11.

> **Cierre funcional RF-AUD-03 — 18-11-2026 (versión 1.02):** `/api/v1/admin/exports/data` genera ZIP de CSV y archivos por alcance empresa/contrato/persona/equipo, exige motivo, filtra filas y actividad relacionada, limpia fallos y audita solicitud, generación y respuesta HTTP. También se auditan lecturas de metadatos documentales y emisión de URL. Las pruebas focalizadas pasaron **46/46**; las pruebas sintéticas de volumen pasaron para un archivo de **60 MiB** y **10.000 filas**. RF-AUD-03 queda **IV/100% para el alcance funcional local validado**. `respuesta_http_completada` acredita que el servidor terminó la respuesta, no que el usuario guardó el archivo; `url_emitida` tampoco acredita la descarga del SAS. DEC-14 permanece separada y excluye archivos. La ejecución completa anterior pasó 517 y falló 3 pruebas de migración/esquema; la corrección posterior de las rutas a versión 22 y de la simulación de esquemas antiguos pasó `tests/test_esquema.py` **18/18**. La suite completa aún no se ha repetido, por lo que RNF-VAL-01 permanece pendiente de validación completa. El promedio de las 37 fichas queda en **84,8% (3.138/37)**; P0 **86,1%**, P1 **84,7%**, P2 **83,3%** y ocho prioridades ADMIN **82,7%**. No cambia el NO-GO de producción.

> **Correcciones de auditoría de código — 17-11-2026 (versión 0.98):** se corrigió la clasificación de estados de pago para que `unpaid`, estados desconocidos o contradictorios no marquen facturas como pagadas; los webhooks limitan el cuerpo a 1 MiB. Las subidas locales y la importación multipart de respaldos aplican límites durante la recepción; la importación conserva el máximo de 2 GiB. La contención de rutas locales se valida con `realpath` y `commonpath`. La regresión focalizada posterior pasó **14/14** en PostgreSQL temporal, con un warning no bloqueante de Starlette/httpx. La suite completa 492/492 registrada el 16-11 no se volvió a ejecutar después de estos cambios; no se modifican los porcentajes de requisitos ni el estado NO-GO.

> **Actualización de concesiones ADMIN — 16-11-2026 (versión 0.96):** el usuario confirmó que la concesión al acceder a la vista de empresa funciona correctamente y revisó las superficies de personal y documentos de empresa, además de otras vistas dentro del recorrido. También confirmó la descarga CSV+JSON global y por empresa y su auditoría correcta. La suite combinada de respaldos, búsqueda y privacidad pasó **59/59** y `npm run build` pasó. RF-SEG-02 permanece PAR/95% mientras se completa el inventario de otras lecturas sensibles no enumeradas y se validan credenciales/permisos del despliegue real.

> **Prueba general — 16-11-2026 (versión 0.97):** `python -m pytest -q` en `BASE/app/backend` pasó **492 pruebas, 0 fallidas**, usando PostgreSQL temporal; quedó un warning no bloqueante de deprecación de Starlette/httpx. `npm run build` y `docker compose config --quiet` también finalizaron correctamente. El fixture de pruebas neutraliza `citext` y `pg_trgm` por limitaciones del entorno; no se interpreta como validación productiva ni cambia por sí sola el estado NO-GO. RNF-VAL-01 sigue PAR mientras falta ejecución reproducible con extensiones reales y evidencia final del entorno de entrega.

> **Evidencia de operación (03-11-2026):** las suites focalizadas de operaciones, reportes, esquema, semillas demo y arranque/configuración obtuvieron 124 aprobadas, 0 fallidas. El build de producción del frontend y `docker compose config --quiet` finalizaron correctamente. En Compose local, con esquema 12, se comprobó API `/health` y `/ops/sistemas` con HTTP 200; Celery Beat envió por Redis los ticks de reportes y heartbeat, el worker los procesó y el historial registró corridas `ok` 4476, 4477 y 4478. El heartbeat sondeó seis componentes. No se ejecutó la suite backend completa; permanece un warning no bloqueante de deprecación de Starlette/httpx.

> **Evidencia de respaldos/exportaciones (03-11-2026):** 54 pruebas focalizadas previas aprobaron backup, migración/esquema y procesos operativos; se verificaron los builds de frontend/backend y se aplicó/verificó esquema 13 en Compose local. La ruta ADMIN de respaldos y exportaciones quedó desplegada. El PDF integral incluye KPI/series SaaS, dashboard de cumplimiento, salud de clientes, gráficos vectoriales y tablas de usuarios, contratos, disponibilidad, incidentes, procesos y actividad; una descarga autenticada real produjo HTTP 200, 16 páginas y timestamp ISO exacto en `America/Santiago` (UTC−03:00). No se ejecutó `pg_dump` ni restauración real: falta `BACKUP_ENCRYPTION_KEY`, por lo que la programación continúa pausada y la creación/restauración de respaldos está bloqueada.

> **BLOQUEO P0 — PRIVACIDAD ANTES DE PRODUCCIÓN CON DATOS REALES.** DEC-08 quedó acordada como política interna funcional el 09-11-2026. Esto cierra la decisión de producto, pero no RNF-PRV-01 ni el go-live: antes de usar datos reales se debe verificar y documentar que la política es aplicable al contrato/entorno, asignar responsables y demostrar los controles técnicos y la retención. No se afirma cumplimiento legal por esta decisión.

> **Actualización DEC-08 — 18-11-2026 (versión 0.99):** el usuario confirma que desarrollo y pruebas utilizan solo datos simulados; DEC-08 queda cerrada como no aplicable a esos entornos. Esto no autoriza datos reales ni cierra el P0 de producción. Se designa al responsable de Producción para revisar la aplicabilidad contractual/legal; el usuario indica 90 días como plazo y dispone restringir y auditar los históricos sin borrarlos hasta aprobar su disposición. Antes del go-live deben demostrarse los controles y retenciones por categoría; el plazo debe reconciliarse con la política DEC-08 ya acordada.

> **Decisiones de alcance P0 — 18-11-2026 (versión 1.00):** el usuario aclara que producción tendrá clientes reales y que solo el seed inicial será simulado; por tanto, DEC-08/RNF-PRV-01 sigue siendo bloqueo previo al uso de datos reales. Para la primera salida se mantiene una empresa por cuenta y se difiere la transferencia entre empresas. Se confirman como alcance de validación las superficies de usuarios/roles, aislamiento empresa/contrato, documentos/descargas, búsqueda/fichas, exportaciones y demás lecturas ADMIN sensibles. El criterio de auditoría incluye actor, fecha, objeto, acción, motivo, resultado y valores anterior/nuevo en mutaciones; las exportaciones incluyen CSV/JSON y documentos autorizados. No hay URL de staging ni remitente/buzón de prueba disponibles; las validaciones externas siguen pendientes.

> **Actualización 09-11-2026 — DEC-08:** se simplifica la política a metadatos mínimos, acceso ADMIN autorizado con consulta auditada, retención definida y tratamiento prospectivo de registros históricos. El detalle acordado y el trabajo técnico que sigue pendiente están en la decisión DEC-08 y en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

> **Actualización 10-11-2026 — controles RNF-PRV-01:** se implementaron la redacción en respuestas y exportaciones ADMIN, la auditoría de consultas de auditoría y el motivo obligatorio para exportar. PostgreSQL reporta `max(app_schema_migrations.version)=16` y `privacy_retention_policy.effective_at=2026-11-09 03:00:00+00` (2026-11-09 00:00:00, hora local UTC−03), lo que confirma el esquema y la fecha efectiva en la base consultada. El usuario confirmó que `ops_retencion` está registrado y activo (`30 3 * * 0`) y reportó una ejecución manual desde Sistemas y procesos el 10-11-2026 a las 00:18:52, estado `ok`, con 0 filas podadas en actividad, bitácora, ejecuciones, incidentes, disponibilidad y métricas, y 0 ejecuciones marcadas timeout. La corrida acredita ejecución sin error en el entorno local reportado, pero no demuestra por sí sola el cumplimiento efectivo de todos los plazos, la retención de Log Analytics ni una revisión documentada de los registros históricos. La aprobación de aplicabilidad de DEC-08 por el responsable de producción sigue pendiente; RNF-PRV-01 permanece PAR/P0.

> **Actualización de respaldo/restauración — 19-11-2026:** se acuerdan RPO ≤24 horas y RTO ≤30 minutos, con respaldo diario. La última restauración local reportada (RPO 13,659 s; RTO 7,815 s; `status=restored`; esquema 23) cumple ambos objetivos en esa ejecución. No se requiere prueba separada en staging para cerrar el alcance funcional local. La configuración, activación y monitoreo del job siguen siendo operativos; la medición no certifica producción ni pérdida total del entorno.

> **Actualización RF-AUD-01 — 10-11-2026:** se completó la revisión manual reportada por el usuario de las mutaciones administrativas acordadas: contratos, usuarios/empresas, acceso a plataformas, procesos, datos demo, concesiones de acceso, aprobación/rechazo de empresas y plantillas. Junto con las 71 pruebas de `test_ops.py` y `test_contratos.py`, esta evidencia permite cerrar el alcance funcional al 90%. Queda pendiente únicamente comprobar que los registros de cambios de permisos/estados y pausa de procesos muestran los valores anterior/nuevo cuando corresponda. RF-AUD-01 queda al 90%, PAR/P0 por ese pendiente. El borrado físico de contratos sigue deshabilitado (HTTP 410).

> **Corte previo RF-BUS-01/02 — 10-11-2026 (versión 0.74):** el usuario confirmó haber probado y verificado el funcionamiento de RF-BUS-01; se cierra al 100% (IV) en el alcance funcional del buscador. Para RF-BUS-02, confirmó que la búsqueda no revela tokens ni información sensible. Esta verificación cubría la salida observada, pero todavía no acreditaba autorización granular, acceso directo a detalles/API, alcance, vencimiento o revocación de concesiones ni exportaciones; RF-BUS-02 permanecía en 65%, PAR/P0 antes de las pruebas documentadas en la versión 0.75.

> **Cierre técnico RF-BUS-02 — 10-11-2026:** se implementó autorización de servidor por categoría para trabajadores y usuarios; las concesiones se validan por titular, categoría, vencimiento, revocación, empresa y recurso. La ficha directa de empresa redacta identidades sin concesión y limita filas/actores al alcance autorizado. La exportación ZIP exige concesión de usuarios y limita usuarios/actividad; el PDF es agregado. La regresión focalizada de buscador, administración, respaldos y privacidad pasó **83/83**, y el build frontend pasó. RF-BUS-02 queda **IV (100%)** para `GET /admin/search`, la ficha vinculada `GET /admin/companies/{id}` y las exportaciones cubiertas. El listado administrativo independiente `GET /admin/users` permanece bajo RF-USU y no se considera validado por este cierre; tampoco se realizó un recorrido manual de navegador en esta verificación.

> **Reevaluación de avance — 12-11-2026 (versión 0.85):** RF-CLI-01 sube de 75% a 80% por el flujo de cambio de correo confirmado, probado con dobles SMTP y pruebas de autenticación/esquema; no cierra la recuperación real de contraseña ni acredita SMTP real. RF-SAL-03 sube de 90% a 95% por el progreso/etapa persistidos cuando son medibles, el sondeo automático y el historial inline sin salto visual; pruebas focalizadas de operaciones/esquema (54) y build frontend aprobados. Los pendientes de trazabilidad y recuperación distribuida permanecen. La suma de las 37 estimaciones individuales es 2.918/37 = **78,9%**; antes de estos cambios era 2.908/37 = 78,6%, por lo que su efecto es +0,3 puntos porcentuales. La cifra anterior 2.888/37 no coincidía con la suma de las fichas y se corrige. Las ocho prioridades ADMIN quedan en 77,3%; Salud, en 83,3%; y, recalculadas por prioridad técnica desde las fichas, P0 en 72,2%, P1 en 84,2% y P2 en 69,2%. Son estimaciones de cobertura, no aceptación integral ni preparación productiva.

> **Cierre RF-DAS-01 — 14-11-2026 (versión 0.86):** se acordaron los universos de los KPI, se unificó el filtro de documentos obligatorios no EMSIPOR de empresas aprobadas para el porcentaje y sus estados, y la ausencia de documentos evaluables ahora se representa como `null` en API y “N/A” en la interfaz. Dos pruebas focalizadas pasaron y el build frontend compiló y validó tipos. El usuario confirmó la revisión visual y que las métricas se ven bien en general. RF-DAS-01 queda **IV (100%)**. La suma de las 37 fichas es 2.928/37 = **79,1%**; el promedio de las ocho prioridades ADMIN es **79,2%**; P1 es 84,7%, P0 72,2% y P2 69,2%. Son estimaciones de cobertura, no aceptación integral ni preparación productiva.

> **Actualización RF-SEG-02 — 14-11-2026 (versión 0.90):** además de los controles de API, la vista ADMIN de empresas incorpora “Autorizar lectura y ver (1 h)”. El botón solicita y registra el motivo, crea concesiones del ADMIN actual limitadas a esa empresa para personal y documentos, y el cliente envía sus identificadores solo en lecturas del contexto impersonado. Al volver a la consola se revocan ambas concesiones. El usuario confirmó que el alcance de solo lectura aplica a la concesión: no concede permisos de escritura ni bloquea permisos ADMIN ordinarios independientes. Las suites focalizadas de documentos, búsqueda ADMIN, respaldos y privacidad pasaron **88/88** con PostgreSQL temporal y el rol `acredittia_app`; el build frontend pasó y se observó el diálogo del botón. RF-SEG-02 sube de 85% a **90%**, pero permanece PAR: falta revisar el flujo completo contra el backend integrado, el listado global `/admin/users` sigue en RF-USU y no se validaron credenciales del despliegue. El promedio de ocho prioridades ADMIN pasa a **80,3%**, la cobertura estimada de 37 requisitos a **80,1%** y P0 a **76,1%**; no equivalen a aceptación integral ni a preparación para producción.

> **Confirmación RF-SEG-02 — 14-11-2026 (versión 0.91):** el usuario confirmó que revisó el recorrido completo de autorización, acceso a personal/documentos y retorno, que funciona correctamente y queda auditado. RF-SEG-02 sube de 90% a **95%** y permanece PAR mientras se completa la revisión de otras lecturas sensibles y se validan credenciales/permisos del despliegue real. El alcance confirmado sigue siendo el de la concesión: no agrega escrituras ni bloquea permisos ADMIN ordinarios independientes. El promedio de las ocho prioridades ADMIN se recalcula a **80,5%**, la cobertura estimada de las 37 fichas a **80,2%** y P0 a **76,7%**; el listado global `/admin/users` continúa bajo RF-USU.

> **Cierre RNF-SEG-01 — 14-11-2026 (versión 0.92):** el usuario confirmó que en el entorno destino están separados y validados los roles de migración/API/worker; RLS está activo y fue comprobado con los roles reales de API/worker; las denegaciones entre empresas/contratos fueron probadas; y los secretos se gestionan fuera del código/configuración pública. También confirmó la condición de DEC-10: no se adoptó RLS contractual o, si se adoptó, pasaron sus pruebas SQL directas. La suite focalizada `test_db_runtime_role.py`, `test_config_seguridad.py`, `test_tenants.py` y `test_esquema.py` pasó **76/76**, con un warning no bloqueante de Starlette/httpx. RNF-SEG-01 queda **IV (100%)** para ese entorno. Compose local de desarrollo conserva el rol elevado y no forma parte de esa validación. La suma de los 37 requisitos es **3.013/37 (81,4%)**, P0 **81,7%**, la prioridad Seguridad **81,3%** y el promedio de ocho prioridades ADMIN **81,0%**. Esto no cierra RF-SEG-01/02/03 ni cambia el NO-GO general de producción.

> **Cierre RNF-PER-01 — 15-11-2026 (versión 0.93):** con el volumen sintético acordado (30 empresas, 66 contratos, 400 sujetos, 6.340 documentos y 97 usuarios), se ejecutaron 100 solicitudes por ruta y concurrencia máxima 10. Las siete rutas medidas obtuvieron p95 de 252,0–729,5 ms y cero errores HTTP; las pruebas focalizadas relacionadas pasaron **6/6**. Se redujeron consultas por fila en contratos y se agruparon consultas de KPI/actividad en `/admin/stats`. El máximo puntual de esa ruta fue 856,0 ms; el criterio acordado aplica al p95, no al máximo. RNF-PER-01 queda **IV (100%)** para el criterio de carga local acordado. No es SLA ni certificación de producción. La suma recalculada directamente desde las 37 fichas es **3.098/37 (83,7%)**; P0 81,7%, P1 84,7% y P2 83,3%. Este cálculo corrige el total 3.013/37 del corte anterior, que no coincidía con las estimaciones vigentes de las fichas. El promedio de ocho prioridades ADMIN permanece en 81,0%. La validación no cambia el NO-GO general de producción.

> **Implementación RF-MET-02 — versión 0.87:** se agregó telemetría autenticada con sesión lógica, agregados diarios y ventanas `America/Santiago`; la estimación anterior permanece separada. Pasaron 28 pruebas focalizadas de telemetría, retención, autenticación, privacidad y migración, y el build de producción frontend. La implementación funcional queda al 100%; la revisión visual de la nueva tarjeta en Salud de clientes queda pendiente de confirmación del usuario.

> **Ajuste RF-MET-02 — versión 0.88:** se retiró de “Uso y adopción” la duración promedio estimada por sesión para evitar duplicar/confundir la métrica. Salud de clientes presenta el tiempo activo medido por usuario como la única métrica de duración. El campo legado del endpoint se conserva por compatibilidad y no se muestra en la interfaz. El build de producción frontend pasó.

> **Ajustes de negocio — 10-11-2026 (versión 0.76):** se agrega a la consola ADMIN la edición persistente del valor UF y su fecha/fuente de vigencia, CAC, margen bruto y objetivo de churn. Solo ADMIN puede leer o modificar; cada actualización requiere motivo y queda auditada con valores anteriores/nuevos. La migración 17 crea `ops_ajustes_negocio`; los cálculos en vivo y próximos snapshots usan los valores guardados, sin recalcular snapshots históricos. La fuente UF se ingresa manualmente; no hay integración automática con SII/CMF.

> **Datos demo ampliados — 10-11-2026 (versión 0.78):** la semilla idempotente agrega 14 empresas sintéticas para un total mínimo de 30, todas marcadas como demo y con usuario, contratos, trabajadores/equipos, documentos, alertas, eventos de calendario y variedad comercial. Incluye una suscripción demo cancelada durante el mes de siembra, asociada a un plan con MRR, para que las métricas de ingresos/churn y LTV/CAC puedan demostrarse junto con un CAC configurado. La prueba `tests/test_demo_seed.py` lo ejecutó y validó únicamente en PostgreSQL temporal; **no se aplicó a la base local del usuario ni a un entorno compartido**. Para poblar un entorno no productivo debe activarse explícitamente `SEED_DEMO_ENABLED` y reiniciarse la aplicación. La semilla está bloqueada en producción. Los datos no son clientes reales ni una proyección comercial.

> **Ajustes de negocio — mejora UX (12-11-2026, versión 0.79):** se reorganizó la pantalla en bloques de valor UF y supuestos de rentabilidad, con ayudas informativas por campo y sección que explican propósito, impacto y límites de cada valor. Se aclara que CAC/margen/churn son supuestos y que estos ajustes no modifican contratos ni facturación. En navegación ADMIN, Ajustes de negocio queda al final, inmediatamente después de Mi perfil. Se añadió soporte de textos en español, inglés y portugués.

> **Mi perfil — mejora UX (12-11-2026, versión 0.80):** se reorganizó la vista administrativa con encabezado de identidad, estado de acceso, secciones separadas para datos personales y seguridad, y ayudas para rol/estado y cambio de contraseña. Se mantienen las operaciones y validaciones existentes de edición de nombre/correo y actualización opcional de contraseña. Se añadieron textos para español, inglés y portugués.

> **Mi perfil — ajustes visuales (12-11-2026, versión 0.81):** se aplica al botón Guardar el estilo base compartido de botones de ADMIN, con bordes redondeados consistentes, y se evita recortar los tooltips al retirar el overflow de la tarjeta exterior. El build de producción del frontend volvió a pasar.

> **Mi perfil — cambio seguro de correo (12-11-2026, versión 0.82):** cambiar el nombre continúa sin requerir contraseña; solicitar un correo nuevo exige la contraseña actual y no reemplaza el correo de acceso hasta confirmar un enlace de un solo uso enviado por SMTP. El token se almacena como hash, queda protegido por RLS por usuario y expira a las 24 horas. Si SMTP no está configurado o falla la entrega, la solicitud se bloquea y el correo vigente no cambia. El enlace muestra una acción explícita de confirmación para evitar que un escáner de enlaces lo consuma automáticamente; la confirmación queda registrada en actividad. Migración de esquema 18.

> **Procesos críticos — progreso y actualización automática (12-11-2026, versión 0.83):** el historial incluye inmediatamente las corridas en cola y se actualiza sin recargar la página; el estado no se sirve desde caché. Los runners instrumentados reportan etapas/porcentaje persistido, mostrado en el panel y el historial mientras ejecutan. Para tareas que no exponen un avance medible se muestra progreso indeterminado en lugar de un porcentaje estimado. La migración 19 agrega los campos de progreso a `ops_job_runs`.

> **Procesos críticos — actualización sin salto visual (12-11-2026, versión 0.84):** las recargas periódicas conservan los datos visibles y el indicador de carga se reserva para la carga inicial, evitando reemplazar el panel por una pantalla de carga en cada sondeo. El historial expandido se presenta inmediatamente debajo de la fila del proceso correspondiente.

## 1. Propósito y alcance

Definir qué debe cumplir Acredittia, qué existe actualmente, qué evidencia lo respalda y qué falta para cerrar cada requisito. Este documento es la referencia funcional; [PLAN_DE_TRABAJO.md](PLAN_DE_TRABAJO.md) organiza su implementación y [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md) conserva la evidencia de ejecución.

El alcance inicial comprende la plataforma multiempresa de acreditación documental y, con mayor detalle, las ocho prioridades de ADMIN. La consola se centraliza en `http://localhost:3000/admin/dashboard`. Las rutas públicas administrativas de API utilizan `/api/v1/admin`.

Se incluyen autenticación, administración de empresas y usuarios, contratos, personal, equipos, documentos, alertas, calendario, reportes y operación técnica. La evaluación detallada del portal de empresa es preliminar: no se considera validado por completo porque existan sus endpoints.

No se incluyen como compromisos de esta versión nuevos proveedores de IA, conectores externos específicos, facturación real, aplicaciones móviles ni una migración completa de los nombres internos históricos. Su existencia en código o en una demo no demuestra integración productiva.

## 2. Convenciones y control del documento

### 2.1 Estados de requisitos

| Estado | Significado |
|---|---|
| IV — Implementado y validado | Cumple el comportamiento descrito dentro del alcance probado; no implica cobertura universal. |
| ISV — Implementado sin validación completa | Hay código o interfaz, pero falta evidencia suficiente del flujo completo. |
| PAR — Parcial | Una parte existe y otra está pendiente. |
| COR — Requiere corrección | Se identificó un defecto o una divergencia respecto al comportamiento esperado. |
| PEN — Pendiente | No se identificó implementación del comportamiento propuesto. |

Los estados describen el requisito completo: una comprobación HTTP 200 no basta para clasificar un CRUD o un control de seguridad como IV. Los cambios de estado deben citar una prueba o revisión y su fecha.

### 2.2 Prioridades

- **P0:** condición para exponer el sistema con datos reales; seguridad y aislamiento.
- **P1:** necesaria para cerrar la funcionalidad o contar con validación fiable.
- **P2:** mejora necesaria para completar seguimiento, métricas o experiencia.

Los criterios de aceptación expresan el objetivo a verificar. Cuando dependen de una decisión de producto, se indica `DEC-*`; hasta resolverla, la definición es propuesta y no un compromiso aprobado.

### 2.3 Identificadores y trazabilidad

`RF-*` identifica requisitos funcionales; `RNF-*`, requisitos no funcionales; `DEC-*`, decisiones pendientes; `PT-*`, paquetes de trabajo. Cada paquete del plan remite a requisitos. Los identificadores se conservan aunque cambie el nombre de una pantalla.

La versión 0.1 se basa en la revisión y validación del 29-09-2026. La versión 0.2 incorpora el cronograma proporcionado por el equipo, observaciones a sus actividades declaradas al 100% y un resumen general. No declara conformidad certificada con una norma externa. La versión 0.5 incorpora fichas uniformes y estimaciones individuales propuestas, conservando los porcentajes originales del cronograma. La versión 0.6 registra la primera entrega de código: conversión UF, registro de tareas inproc, pruebas documentales e índices mediante esquema 8. Los porcentajes se conservan hasta revisar su estimación; los estados se actualizan según la evidencia nueva. La versión 0.7 precisa las brechas de permisos, auditoría, metadatos, salud y separación de métricas mediante revisión de código; no incorpora nuevas pruebas ni cambios funcionales. Markdown es el formato maestro; PDF puede utilizarse como copia de revisión indicando versión y fecha.

### 2.4 Avance declarado, validación y origen del alcance

La versión 0.8 registra la corrección de clasificación del buscador y sus pruebas de regresión del 30-09-2026. RF-BUS-01 pasa de COR a PAR; conserva la estimación previa y las decisiones pendientes. Evidencia en EV-01.

La versión 0.9 incorpora la validación de longitud del buscador tras quitar espacios exteriores. Regresión focalizada: 32 aprobadas, 0 fallidas, 30-09-2026 (EV-01). Se conservan estados y porcentajes.

La versión 0.10 incorpora indicadores de recorte y límite por categoría en el buscador, con presentación explícita en interfaz. Evidencia de esta entrega en EV-01; RF-BUS-01 sigue PAR y conserva su estimación.

La versión 0.11 registra PT-03-01: configuración explícita de producción, semillas opt-in y bloqueo de tokens de recuperación en respuestas productivas. No acredita despliegue ni roles PostgreSQL efectivos. Estados y porcentajes conservados; EV-01.

La versión 0.12 registra PT-03-02: guarda de conexiones PostgreSQL nuevas de API/Celery en producción contra roles administrativos y propietarios de tablas. Pruebas con roles reales en BD efímera en EV-01. No cambia roles del Compose ni del entorno habitual; RF-SEG-01/RNF-SEG-01 continúan PAR.

La versión 0.13 incorpora reactivación desde Usuarios e invalidación de sesiones al revocar/cambiar estado desde ADMIN. Esquema 9 añade versión de sesión por usuario. RF-USU-01 continúa PAR; porcentajes conservados y evidencia en EV-01.

La versión 0.14 corrige la identificación de cuentas en Usuarios: ADMIN recibe nombre y correo real para gestionar permisos; la interfaz identifica por correo las cuentas sin nombre y las confirmaciones de revocación/reactivación. Evidencia en EV-01; estados y porcentajes conservados.

La versión 0.15 registra la ampliación de datos demo operacionales para las 16 empresas, la compatibilidad de rutas Ops bajo `/admin` y `/admin/ops`, la inclusión de empresas aprobadas sin usuarios en el resumen de baja actividad, la auditoría global de creación de faenas y el criterio de impacto indeterminado cuando no existe vínculo verificable con una empresa. La suite completa backend pasó 363/363 el 01-10-2026 en PostgreSQL temporal. Los requisitos relacionados continúan PAR/ISV donde aún quedan criterios de aceptación; no se cambian porcentajes ni se declara aceptación productiva.

La versión 0.16 registra la nueva sección de asignación de responsables integrada en la página de Contratos del portal de empresa. Una cuenta `company` puede elegir una cuenta existente de su misma empresa para asignarla como `contract_admin` de un contrato; la interfaz advierte que la cuenta pierde el alcance general o se mueve desde otro contrato. Se elimina la página independiente de responsables. El frontend compila con 22 rutas. No se validaron mutaciones en navegador ni se implementaron invitación completa y activación por correo; RF-CLI-08 sigue PAR y la asignación no acredita la identidad real del encargado. Evidencia EV-10.

La versión 0.17 incorpora filtro servidor por tipo y filtros específicos por categoría en el buscador global. Empresas y personas se pueden buscar por su RUT existente; las cuentas de acceso no tienen RUT propio. Los resultados no devuelven el RUT y no se requiere una migración de esquema. Se mantiene compatibilidad acotada con bases en versión 10 que conservan la columna nullable `users.rut` de la migración retirada. Pruebas focalizadas y arranque Compose registrados en EV-01; no se declara recorrido de navegador.

La versión 0.18 añade al detalle global expandible de cada empresa el evento más reciente y su actor, mostrando fecha, acción/módulo y entidad, sin email ni descripción libre. Se probó el endpoint con dos eventos y actor identificado; el frontend compiló en Docker. El contenedor web se recreó y Next informó estado `Ready`; no se completó una comprobación HTTP de la ruta tras ese reinicio.

La versión 0.19 documenta las mejoras de interfaz del buscador global: filtros de cargo y tipo de equipo cargados desde catálogos; búsqueda por filtros específicos aunque el texto esté vacío (sin filtro específico se requieren al menos dos caracteres); y ficha agregada expandible debajo de la fila seleccionada. La ficha se identifica por resultado, solo se mantiene una abierta y las respuestas tardías se descartan al cambiar la búsqueda, abrir otra fila o cerrar la ficha. La evidencia de esta actualización es la revisión del código frontend; no se registran pruebas ni recorrido de navegador nuevos.

La versión 0.20 agrega el nombre completo del usuario inicial al registro de empresa y una sección autenticada «Mi perfil» para actualizar nombre, correo y contraseña usando el endpoint existente `/auth/me`. El nombre se almacena en `users.nombre`, separado de la razón social; cambiar contraseña exige la actual y conserva la sesión indicada. No requiere migración de esquema. La cobertura automatizada y compilación quedan registradas en VALIDACION_ACTUAL.md.

La versión 0.21 oculta el acceso «Mi perfil» y bloquea la ruta `/perfil` cuando ADMIN utiliza «Ver como empresa»; el acceso directo se redirige al dashboard del contexto observado y no solicita ni modifica datos de perfil. Al salir de esa vista, el perfil propio de ADMIN vuelve a estar disponible. No cambia autorización ni contenido de los flujos propios de empresa para sus cuentas autenticadas.

La versión 0.22 precisa RF-EMP-02 como aprobación/rechazo de solicitudes de registro de empresas. Se registra como IV el flujo de registro pendiente y aprobación manual por ADMIN, tras el cual la empresa y su primer usuario quedan aprobados y el usuario conserva el rol `company`, según verificación manual informada el 07-10-2026. La validación del rechazo y de transiciones fuera del flujo normal queda identificada por separado; no se presume cubierta por esa verificación.

La versión 0.23 amplía RF-BUS-01: la búsqueda acepta varios términos parciales y exige que cada uno coincida con campos del mismo resultado o de su empresa asociada. Añade un panel plegable de referencias seleccionables para empresas, cargos, contratos, tipos y marcas de equipo, sin exponer datos personales. La regresión backend y el build web se documentan en VALIDACION_ACTUAL.md; la revisión visual en navegador queda pendiente.

La versión 0.24 hace del explorador la forma principal de armar la búsqueda: se retiran los selectores desplegables de categoría de resultado y tipo de equipo. Las referencias del explorador se activan o desactivan, se muestran como chips dentro de la barra y se combinan con texto libre; todos los términos activos se aplican a la vez. Se registra además la confirmación del usuario del proyecto de que los resultados revisados no muestran datos sensibles. La validación visual de esta interacción queda pendiente.

La versión 0.25 registra la decisión de incorporar telemetría real de tiempo activo para RF-MET-02, por su importancia para la administración del negocio y el cálculo de duración promedio. El criterio funcional acordado cuenta actividad solo con sesión autenticada, pestaña visible e interacción reciente; pausa después de cinco minutos sin actividad. La implementación, diseño de persistencia, frecuencia de señal, retención y definición del denominador de la duración promedio quedan pendientes; no se presenta la métrica actual como telemetría real.

La versión 0.26 registra DEC-06 como acordada: las incidencias deben aportar trazabilidad útil para investigar qué ocurrió y dónde, incluyendo componente/proceso, operación, momento, resultado/error e identificador de correlación cuando estén disponibles. La afectación se asocia a una empresa solo con evidencia verificable; si se desconoce, se presenta como global o indeterminada, sin atribución inferida. La minimización, acceso y retención de esos datos siguen sujetos a DEC-08. La implementación y validación del recorrido operacional permanecen pendientes.

La versión 0.27 registra para DEC-07 la decisión de medir primero una línea base de carga, latencia, disponibilidad, detección de fallos y recuperación. No se fija aún un porcentaje de disponibilidad objetivo ni se declara un SLA; ambos se propondrán y aprobarán después de revisar mediciones representativas y capacidad de operación.

La versión 0.28 registra la propuesta acordada para DEC-08: minimizar los datos de auditoría, restringir y auditar su consulta, exigir motivo solo para operaciones sensibles, y aplicar retenciones iniciales diferenciadas de 12 meses para auditoría, 90 días para logs técnicos y 90 días para telemetría identificable, conservando agregados hasta 12 meses. Se excluyen secretos, URLs firmadas y contenidos documentales. Una URL emitida no prueba una transferencia completada. Los plazos quedan sujetos a revisión legal/contractual antes de producción; implementación y tratamiento histórico siguen pendientes.

La versión 0.29 eleva la revisión legal y contractual de DEC-08 a bloqueo P0 de go-live con datos reales. Se requiere evidencia de revisión, aprobaciones, responsables, decisión final de retención e implementación/validación de los controles; la propuesta de plazos no cuenta como aprobación.

La versión 0.30 cierra DEC-09: se conserva el comportamiento vigente de validación del motivo documental por compatibilidad. La falta del parámetro o la longitud original fuera de 12–240 responde HTTP 422; si la longitud inicial pasa, pero al quitar espacios el motivo queda bajo 12 caracteres, responde HTTP 400 con `MOTIVO_REQUERIDO`. No se unifican los errores ni se cambia la API en esta decisión.

La versión 0.31 registra DEC-10: la autorización y el aislamiento en la API, junto con credenciales PostgreSQL de mínimo privilegio, son obligatorios. RLS por contrato se considera una defensa adicional condicionada a que el contexto contractual se propague de forma confiable y sus políticas puedan probarse; no es un requisito automático separado de la decisión técnica. La implementación y validación de controles siguen pendientes.

La versión 0.32 cierra DEC-01 y DEC-02. ADMIN mantiene operaciones ordinarias y acceso agregado; datos sensibles requieren permiso específico, motivo, alcance temporal/recurso y auditoría de concesión, uso y revocación. No se puede desactivar, revocar ni degradar al último ADMIN activo. El buscador conserva cinco categorías, excluye administradores de plataforma y usuarios sin empresa —que se gestionan en sus vistas específicas— y no muestra documentos ni contenido documental en las fichas. La aplicación y validación de permisos en servidor siguen pendientes.

La versión 0.33 registra el criterio acordado para DEC-03: separar solicitudes de registro como embudo, empresas aprobadas como adopción y clientes activos como empresas aprobadas con suscripción activa o trial; distinguir además cuentas habilitadas de usuarios con actividad. Cada indicador debe exponer definición, período, universo, denominador cuando aplique y zona horaria. MRR y crecimiento comercial permanecen en Métricas SaaS. Aún debe detallarse la semántica de DAU/WAU, inclusión de actividad ADMIN/automática y tratamientos de estados comerciales menos comunes.

La versión 0.34 registra DEC-04: umbrales iniciales y revisables de acreditación bajo 70%, al menos tres documentos requeridos faltantes/vencidos por contrato e inactividad humana registrada durante 30 días en empresas aprobadas con usuarios habilitados. Empresas sin usuarios, sin documentos evaluables o con datos insuficientes se clasifican explícitamente como tales y no como sanas ni con riesgo cero. Estos eventos no miden duración de uso; la telemetría sigue sujeta a DEC-05.

La versión 0.35 registra para DEC-05 una señal de actividad cada 60 segundos, enviada solo mientras se cumplan las condiciones acordadas de sesión autenticada, pestaña visible e interacción reciente. Se mantiene la pausa tras cinco minutos sin actividad. Persistencia/agregación, denominador y ventana del promedio, tratamiento de sesiones simultáneas e implementación siguen pendientes.

La versión 0.36 acuerda persistir un registro por sesión lógica y agregados diarios por empresa/usuario, sin almacenar cada heartbeat como evento individual. Los registros de sesión y agregados por usuario son identificables y siguen la retención propuesta de 90 días; solo los agregados no identificables por empresa podrían conservarse hasta 12 meses, sujeto a la revisión P0 de DEC-08. La implementación, denominador/ventana del promedio y tratamiento de sesiones simultáneas siguen pendientes.

La versión 0.37 acuerda como métrica principal de tiempo el promedio de minutos activos por usuario único con actividad medida en el período (minutos activos acumulados ÷ usuarios únicos activos). No se añade duración promedio por sesión. El período exacto y la forma de resolver sesiones simultáneas siguen pendientes; la métrica heredada basada en refresh tokens permanece identificada como estimación y no sustituye esta medida.

La versión 0.38 precisa DEC-03: DAU/WAU cuenta usuarios únicos de empresas con actividad humana, excluye ADMIN de plataforma y eventos automáticos, y usa `America/Santiago` para los límites de día y semana. El tratamiento de empresas con pagos atrasados para el indicador de clientes activos queda pendiente de validación con el cliente; no se registra como decisión aprobada.

La versión 0.39 precisa el alcance de las exportaciones ADMIN: pueden abarcar datos estructurados de empresas, contratos, personas y equipos, e incluir los archivos documentales asociados, sujetos a autorización, alcance y auditoría; formato, composición y reglas de selección siguen pendientes. También acuerda reemplazar la eliminación normal de contratos por estados diferenciados de desactivación temporal y finalización. Ambos se conservan en una sección histórica de solo lectura y pueden restaurarse a operativos, manteniendo datos, relaciones e historial. Implementación y validación pendientes.

La versión 0.40 incorpora como propuesta pendiente de aprobación del cliente el flujo para solicitar la vinculación de una cuenta existente a otra empresa. La solicitud debe incluir justificación de `company` o `contract_admin` y quedar bloqueada sin cambiar membresía, `company_id` ni permisos hasta autorización explícita de ADMIN; toda decisión debe auditarse. La estructura actual admite un solo `company_id` y un solo `contrato_id` por usuario, por lo que falta que el cliente defina si la aprobación autorizaría una transferencia de empresa o si se requiere soportar membresías múltiples; no se habilitará acceso multiempresa por esta propuesta sin esa definición y el correspondiente diseño/validación.

La versión 0.41 concreta DEC-11: exportación como ZIP con archivos CSV para datos estructurados y documentos asociados organizados por carpetas. Al exportar una empresa, contrato, persona o equipo, se incluyen por defecto las relaciones asociadas y se permite desmarcar categorías. Toda exportación exige motivo. El ZIP se ofrece para descarga inmediata y no se conserva después de una transferencia completada; las generaciones fallidas o incompletas deben limpiarse, y un nuevo intento requiere generar nuevamente. No se exportan contraseñas, tokens, secretos ni credenciales. Autorización por recurso, auditoría de solicitud/generación/resultado y comprobación de transferencia siguen sujetas a implementación y validación.

La versión 0.42 precisa DEC-12: contratos desactivados o finalizados se conservan en el histórico de solo lectura, excluidos de totales y alertas operacionales actuales, y no generan nuevas alertas/notificaciones mientras estén allí. Al restaurarlos explícitamente a operativo, se reanuda el seguimiento correspondiente. Sus datos, relaciones e historial se preservan. Implementación y validación pendientes.

La versión 0.43 registra para DEC-13 la alternativa recomendada, aún pendiente de aprobación del cliente: transferencia de la cuenta, sin membresía simultánea. Tras autorización ADMIN, se retiraría el acceso a la empresa de origen y no se heredarían permisos de contratos en destino; estos requerirían asignación explícita. La solicitud no cambia empresa ni permisos mientras espera. Implementación y validación pendientes.

La versión 0.44 precisa DEC-13: además de la autorización de ADMIN, la persona titular de la cuenta debe aceptar la invitación; puede rechazarla. La transferencia solo se ejecutaría después de ambas aprobaciones, sin cambiar empresa, membresía ni permisos mientras falte alguna. Un rechazo no transfiere la cuenta. Esta propuesta sigue pendiente de aprobación del cliente; implementación y validación pendientes.

La versión 0.45 fija en 14 días la vigencia de la invitación de transferencia DEC-13. Si al cumplirse el plazo falta la aceptación de la persona titular o la autorización de ADMIN, la invitación expira y no se transfiere la cuenta ni cambian sus permisos. La propuesta sigue pendiente de aprobación del cliente; implementación y validación pendientes.

La versión 0.46 precisa DEC-11: no se fijan límites funcionales de filas ni tamaño; se intentará exportar todo el alcance autorizado. Si una exportación falla, se cancela completa y se elimina el paquete incompleto; no hay reintento automático, pero se ofrece iniciar uno nuevo manualmente. El flujo aún requiere definir la estructura detallada del ZIP y validar su viabilidad técnica ante volúmenes grandes.

La versión 0.47 aclara DEC-03: `past_due` y los estados comerciales restantes se muestran por separado y no cuentan como clientes activos; solo suscripciones activas o trial califican. DEC-05 permite seleccionar día, últimos 7 días, últimos 30 días o mes calendario; los minutos de sesiones simultáneas se suman, aunque superen el tiempo de reloj, y el denominador sigue siendo usuarios únicos. DEC-12 conserva corriendo las fechas históricas y, al restaurar, recalcula el estado vigente sin reproducir avisos atrasados; `company` y ADMIN gestionan transiciones con motivo obligatorio, mientras `contract_admin` solo consulta el histórico. DEC-13 requiere primero aceptación del titular y luego decisión ADMIN; ambas deben completarse dentro de los 14 días desde el envío. Implementación, aprobación del cliente para DEC-13 y validación siguen pendientes.

La versión 0.48 concreta la estructura de DEC-11: un CSV por tipo de entidad dentro de `/datos`; los archivos documentales se organizan en `/archivos/<tipo>/<id>/`, con nombre original saneado y su ruta registrada en el CSV correspondiente. La estructura evita duplicar físicamente un archivo asociado a varias entidades. Implementación y validación pendientes.

La versión 0.49 precisa los períodos de DEC-05: los intervalos día, últimos 7 días y últimos 30 días usan días calendario inclusivos en `America/Santiago` (hoy; hoy y los 6 días previos; hoy y los 29 días previos). Mes calendario también usa esa zona horaria. La decisión no acredita implementación ni validación.

La versión 0.50 completa la secuencia de DEC-13: el titular acepta primero la invitación; luego ADMIN revisa y decide. Ambos pasos deben completarse dentro de los 14 días desde el envío; rechazo o expiración no transfieren la cuenta ni cambian empresa o permisos. Esta alternativa sigue pendiente de aprobación del cliente. También sincroniza en los documentos relacionados las reglas acordadas para DEC-03, DEC-05 y DEC-12.

La versión 0.51 registra la implementación inicial del ciclo reversible de contratos DEC-12: estado de ciclo separado del estado operacional, motivos y auditoría, histórico y restauración con recálculo de vencimientos. También registra diálogos compartidos para confirmaciones, captura de motivos y errores. La compilación web pasó; la validación backend focalizada no pudo ejecutarse en el entorno Python 3.13/Windows por la ausencia de `pgserver`. No se declara aceptación integral ni cierre de RF-CLI-02.

La versión 0.52 incorpora validación backend focalizada posterior: 247/247 pruebas en ocho suites, incluida la migración de esquema, con PostgreSQL temporal en contenedor Python 3.12. Se verifican permisos de transición, lectura histórica, auditoría, bloqueo de mutaciones en contratos archivados y recálculo de alertas al restaurar. Dos pruebas focalizadas se repitieron tras los últimos ajustes y aprobaron; se superponen con la regresión y no se suman. También se corrigió el contador de alertas activas. No se ejecutó la suite backend completa ni se migró la base habitual; la aceptación integral y el cierre de RF-CLI-02 siguen pendientes.

La versión 0.53 registra ajustes de la consola ADMIN: Empresas (cuentas) presenta industria y estado de cuenta; Salud de clientes agrupa indicadores de actividad/adopción y permite desplegar el detalle; el buscador despliega sus resultados por botones de categoría y conserva filtros de referencia; y los cambios de rol/empresa/contrato requieren confirmación contextual y motivo, con auditoría de valores anteriores/nuevos e invalidación de sesiones. Se incorporan ayudas informativas en los indicadores y gráficos y se aclara el retorno a la consola interna durante la impersonación. La interfaz mejorada no cierra las brechas de validación de cálculos, permisos granulares, auditoría integral ni seguridad de producción. No se implementó una sección general de Ajustes para precios o supuestos financieros. Evidencia y límites en `VALIDACION_ACTUAL.md`.

La versión 0.54 incorpora una revisión documental y de código de las ocho prioridades ADMIN realizada el 13-10-2026. La estimación de avance funcional es 67% como promedio simple de las ocho prioridades, con estimaciones por prioridad de 75%, 90%, 55%, 60%, 70%, 70%, 50% y 62%, respectivamente. Estos porcentajes son una estimación de cobertura, no cumplimiento validado ni preparación para producción; no se ejecutaron pruebas ni recorrido de navegador en esta revisión. Los bloqueos P0 de permisos granulares, auditoría, aislamiento/mínimo privilegio y DEC-08 permanecen abiertos. Detalle y fundamento en `RESUMEN_REQUISITOS_ADMIN.md`, `GAP_ANALYSIS.md` y `VALIDACION_ACTUAL.md`.

La versión 0.55 registra la incorporación de la página `/reportes` al portal de empresa, conectada con las APIs existentes de generación, descarga, exportación y programación. Incluye filtros de contrato/período, historial paginado con actualización de estados, descarga, alta/edición/pausa/eliminación de programaciones y descripción de formatos. La matriz se exporta mediante el endpoint de vistas y admite Excel/CSV; los demás tipos disponibles admiten PDF/Excel. El build del frontend pasó el 14-10-2026; no se hizo recorrido visual ni validación de los flujos contra una instancia API. `contract_admin` no ve la entrada y la API rechaza el acceso a reportes consolidados. RF-CLI-07 continúa ISV hasta validar los flujos y sus permisos de extremo a extremo.

La versión 0.56 actualiza la entrega de Reportes: todos los tipos disponibles, incluida la matriz de cumplimiento, ofrecen PDF y CSV en generación, exportación y programación. El PDF incorpora marca, metadatos del período/alcance, recuento de registros, tablas paginadas con encabezados repetidos y numeración de página. La interfaz trata el CSV como tal aunque el almacenamiento conserva compatibilidad con el enum histórico `excel`. El build frontend fue aprobado; la suite backend se validó posteriormente con PostgreSQL temporal en Docker y quedó operativa.

La versión 0.57 incorpora la validación real del backend con PostgreSQL efímero y la estabilización del entorno de pruebas: la suite completa pasó 399/399, 0 fallidas, con 1 warning residual de compatibilidad del stack FastAPI/Starlette (`httpx` + `TestClient`). Los ajustes de entorno y la compatibilidad de formato `excel` se incorporan como correcciones de infraestructura y compatibilidad del sistema, no como cambio de requisitos funcionales. El estado técnico de la base sigue siendo válido para la propia ejecución de la suite, pero la decisión de go-live con datos reales sigue bloqueada por DEC-08 y los requisitos de seguridad/legal de producción.

La versión 0.58 registra, al 15-10-2026 13:14:45 -03:00, la sección `/gestion-cuentas`, la visibilidad de responsables de contrato y del perfil de empresa para ADMIN durante impersonación, y la protección contra convertir una cuenta `company` a `contract_admin` desde las rutas de gestión de empresa. La UI solo ofrece cuentas `contract_admin` como responsables; la API rechaza la conversión con `ADMIN_EMPRESA_NO_CONVERTIBLE`. Las cuentas `contract_admin` existentes pueden reasignarse entre contratos. La invitación/aceptación de cuentas existentes y el envío/canje por email siguen pendientes; la validación visual posterior al último filtro no se completó. Evidencia: `VALIDACION_ACTUAL.md`.

La versión 0.59 registra la restauración de cambios de alcance para cualquier cuenta `company`, incluida la inicial, siempre que quede al menos otro usuario `company` activo. Se conserva la salvaguarda `ULTIMO_ADMINISTRADOR`. La interfaz vuelve a ofrecer ambos roles y confirma explícitamente la reducción de alcance; las suites de autenticación/tenant pasaron 71/71 y el build frontend pasó. La invitación/aceptación de cuentas existentes sigue pendiente. Evidencia y límites en `VALIDACION_ACTUAL.md`.

La versión 0.60 corrige el alcance del cambio del 15-10-2026 13:52:46 -03:00: la conversión de cuentas `company` a `contract_admin` vuelve a estar permitida, incluida la cuenta inicial, si queda otro usuario `company` activo. Solo se bloquea cuando sería el último administrador activo (`ULTIMO_ADMINISTRADOR`). Se validó con 71 pruebas y build frontend; la invitación/aceptación de cuentas existentes sigue pendiente.

La versión 0.61 (03-11-2026) actualiza RF-SAL-02 y RF-SAL-03 con la
instrumentación de salud y la programación unificada de procesos. Celery Beat y
APScheduler local registran los mismos procesos operativos; en Compose se
verificó el recorrido Beat→Redis→worker, el historial y el esquema 12. La API
expone una sonda HTTP real cuando `OPS_API_HEALTH_URL` está configurada; las
sondas comprueban PostgreSQL, Redis/workers, Storage local y la actividad de IA
e integraciones. No se hacen operaciones de prueba facturables en Azure Blob:
ese Storage permanece explícitamente no verificado; el proveedor IA simulado
tampoco acredita disponibilidad de un SaaS externo. Las pruebas de caducidad
ante fallos, recuperación, los criterios restantes de incidentes y la
aceptación integral siguen pendientes. Tras la comprobación, los servicios
Compose se detuvieron a solicitud del usuario; contenedores y datos se
conservaron. Evidencia detallada en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

La versión 0.62 (03-11-2026) reevalúa las 37 fichas de requisitos con una media
simple de cobertura estimada de código. El resultado de ese corte fue 68,6% (69%
redondeado), frente al 66,9% (67% redondeado) de los porcentajes individuales
anteriores. Se ajustaron siete fichas con evidencia nueva de operaciones
distribuidas, gestión de usuarios, reportes, reproducibilidad y pruebas. El
promedio de las ocho prioridades ADMIN es 67,5% (68% redondeado), incluyendo
la reevaluación de Salud y operación. No hay ponderaciones acordadas: esta es
una estimación de cobertura de implementación, no una medición objetiva de
calidad, aceptación ni preparación productiva. Los nueve requisitos P0
promedian 54,4% y DEC-08 mantiene bloqueada la exposición de datos reales.

La versión 0.63 incorpora la primera implementación de respaldos/restauración
ADMIN y exportaciones de consola. RNF-REC-01 sube de 0% a 50% estimado como
cobertura de código; la aceptación de una restauración real, la configuración
productiva y la recuperación de claves externas siguen pendientes. El avance
total estimado se recalcula a 69,9% (2588/37); esto no significa que las
pruebas de recuperación o el go-live estén aprobados.

La versión 0.64 amplía el PDF ADMIN desde un inventario breve a un informe
ejecutivo-operativo con gráficos y tablas de las secciones disponibles de
consola, incluyendo el dashboard de cumplimiento y riesgo de clientes y
métricas SaaS desglosadas por plan. Incluye fecha y hora ISO con zona
`America/Santiago`; la validación final de exportación en Compose produjo 16
páginas. Es una representación de los datos consultados, no una captura de
pantalla ni una exportación completa de archivos/documentos. Se mantienen las
exclusiones de credenciales, tokens y secretos.

La versión 0.65 registra cinco regresiones de salud operacional aprobadas en
ejecución aislada: API inaccesible mientras los workers siguen activos,
heartbeat vencido y recuperación, umbral p95, Redis caído, ausencia de workers
y límites de profundidad de cola. RF-SAL-02 se reestima de 70% a 80%; siguen
pendientes la recuperación de workers en un recorrido distribuido real y la
disponibilidad de proveedores externos. Tras acreditar RNF-REC-01 al 100% para
el ciclo funcional local y reevaluar RF-AUD-01 a 90%, la media simple de las
37 fichas es 76,6% (`2833 / 37`, 77% redondeado), y la de las ocho prioridades
ADMIN se recalcula a 73,7% (74% redondeado). No equivale a
aceptación integral ni preparación productiva.

La versión 0.66 consolida al 04-11-2026 el cronograma simplificado de cierre
en dos semanas (5-19 de noviembre de 2026), el avance estimado de 76%, las
446 pruebas backend aprobadas, el build frontend y el NO-GO vigente por
vulnerabilidades, privacidad DEC-08, roles reales y objetivos RPO/RTO pendientes.
El ciclo local de respaldo/restauración está cerrado; faltan certificación
productiva, recuperación ante pérdida total y almacenamiento externo.
Las fechas y responsables del cronograma deben actualizarse
mediante evidencia real antes de modificar el avance o el estado de un requisito.

La versión 0.74 (10-11-2026) registra la confirmación manual del usuario del
funcionamiento de RF-BUS-01 y su cierre al 100% (IV). También registra que la
búsqueda no revela tokens ni información sensible, según verificación del
usuario para RF-BUS-02. Los pendientes de autorización granular, detalle,
alcance de concesiones y exportaciones mantienen RF-BUS-02 en 65%, PAR/P0.
El avance estimado de las 37 fichas se recalcula a 77,1% (`2853 / 37`), y el
promedio de las ocho prioridades ADMIN a 74,9% (75% redondeado); son promedios
de cobertura, no aceptación integral ni preparación productiva.

La versión 0.75 (10-11-2026) incorpora el cierre técnico de RF-BUS-02 al 100%
(IV/P0) para las rutas de búsqueda, ficha vinculada y exportaciones probadas.
Las regresiones focalizadas aprobaron 83/83 y el build frontend pasó. El
endpoint ya no devuelve el término de búsqueda en la respuesta, evitando
reexponer RUT/correos consultados; la interfaz toma el texto desde su estado
local. El promedio de las 37 fichas pasa a 78,1% (`2888 / 37`), el promedio de
las ocho prioridades ADMIN a 77,1% y el de los nueve requisitos P0 a 61,1%.
El listado independiente `GET /admin/users` sigue bajo RF-USU; no se realizó
recorrido manual de navegador ni se modifica el NO-GO general de producción.

Se conservan los **100% declarados en el cronograma** como cierre de la actividad en su alcance y fecha originales. Se permite registrar **«Completada con observaciones»** cuando existen ajustes posteriores o evidencia por adjuntar. Esta convención de seguimiento no certifica aceptación del cliente ni convierte una funcionalidad parcial en validada.

Se mantienen dos estados independientes:

- **Actividad del cronograma:** porcentaje declarado por el equipo, con observaciones y evidencia documental pendiente cuando corresponda.
- **Requisito del SRS:** estado técnico IV/ISV/PAR/COR/PEN, según implementación y pruebas. Conserva los pendientes aunque la actividad de integración original figure al 100%.

Una actividad de «ejecutar pruebas y registrar incidencias» puede estar terminada con pruebas fallidas. Una actividad de «integración» puede estar completada en su alcance inicial y originar después correcciones. Si un defecto impide un criterio de aceptación original, se registra la desviación y se revisa su cierre técnico; no se presenta como una mejora opcional.

El cronograma original distingue **Comprometido, Condicionado y Opcional**. Estas categorías no cambian por la prioridad técnica P0/P1/P2. Celery/Redis/Beat y las sondas de las actividades 64, 67, 72 y 74 conservan su alcance condicionado; Application Insights/p95 (86) y métricas avanzadas (89) conservan su alcance opcional. Implementación existente no equivale a aceptación o incorporación formal al compromiso.

Las ocho prioridades ADMIN fueron comunicadas por el usuario como correcciones/recomendaciones posteriores del cliente. Se relacionan con el cronograma, pero no se presume que todos sus detalles formaran parte del acuerdo inicial. Las recomendaciones técnicas surgidas de nuestra revisión también deben distinguirse de esas solicitudes. La fuente, fecha y aprobación de cada cambio deben incorporarse al seguimiento antes de alterar alcance, fechas o pesos del cronograma. El inventario del portal de empresa describe la base existente; no compromete su reconstrucción.

### 2.5 Interpretación de los porcentajes

> **Interpretación de los porcentajes:** Los porcentajes representan estimaciones de avance del trabajo y se utilizan como referencia para identificar requisitos pendientes o que requieren mejoras. No representan porcentajes de cumplimiento técnico verificado ni sustituyen los criterios de aceptación. El porcentaje debe justificarse mediante las funcionalidades implementadas, los pendientes identificados y la evidencia disponible. Un requisito o actividad con 100 % de avance puede conservar observaciones de validación, correcciones o ajustes posteriores, los cuales permanecen abiertos hasta su resolución.

Los valores de las fichas son **propuestas iniciales de gestión para revisión del equipo**, basadas en la evidencia documental disponible al 29-09-2026. No son mediciones de esfuerzo ni resultados de una nueva ejecución de pruebas. Se estiman individualmente considerando componentes existentes y brechas; no se aplica una equivalencia automática entre IV/ISV/PAR/COR/PEN y porcentaje.

El avance del requisito es independiente del porcentaje declarado de la actividad del cronograma. No se sustituyen ni se promedian: no hay pesos por requisito acordados. Se conservan los 100 % declarados y las celdas sin avance informado. Para cambiar una estimación, registrar fecha, responsable, valor anterior/nuevo, fundamento, evidencia y pendientes. Un defecto crítico puede bloquear la aceptación con un avance estimado alto.

**Corte de estimación ADMIN — 13-10-2026:** la revisión de código y documentación asigna estimaciones funcionales de cobertura por prioridad, resumidas en `RESUMEN_REQUISITOS_ADMIN.md`. El 67% global es el promedio simple de las ocho cifras, con igual peso para cada prioridad; no se definieron ponderaciones por criticidad o esfuerzo. No es porcentaje de pruebas aprobadas, cumplimiento contractual, preparación productiva ni una medida objetiva de seguridad. La revisión no ejecutó tests ni validó visualmente las pantallas. Las estimaciones iniciales individuales de requisitos que aparecen abajo se conservan como antecedentes y no se deben combinar con este corte.

**Corte de cobertura de código — 03-11-2026:** se revisaron las 37 fichas
vigentes del SRS (29 funcionales y 8 no funcionales). Tras la versión 0.63, la
media simple de sus estimaciones fue 69,9% (`2588 / 37`), redondeada a 70%.
Por dominio: ADMIN 69,5% (20 requisitos), portal de empresa 78,7% (9) y
requisitos no funcionales 61,3% (8). Por prioridad técnica: P0 54,4% (9
requisitos), P1 78,1% (22) y P2 63,3% (6). Todos los requisitos pesan igual porque no existe
ponderación aprobada por esfuerzo, criticidad o alcance contractual. Las
estimaciones ajustadas y su evidencia aparecen en las fichas y en
`GAP_ANALYSIS.md`; una mayor cobertura de código no cierra criterios pendientes
ni elimina bloqueos P0. El 67% del 13-10 sigue siendo el corte histórico de las
ocho prioridades ADMIN, no el total del proyecto.

**Reevaluación de cobertura — 12-11-2026:** véase el corte histórico de la
sección 13 y el detalle por requisito de RF-CLI-01/RF-SAL-03. En ese corte, la
suma era 2.918 puntos (78,9%); su base previa a las dos mejoras era 2.908
puntos (78,6%). Los antiguos promedios por prioridad técnica no concordaban con
las fichas individuales. Antes de RF-SEG-02, el corte del 14-11-2026 sumaba
2.928/37 (79,1%); las actualizaciones de RF-SEG-02 y RNF-SEG-01 suman
**3.013/37 (81,4%)**. Los promedios son P0 **81,7% (735/9)**, P1 84,7%
(1863/22) y P2 69,2% (415/6). Las cifras
históricas de este apartado se conservan para trazabilidad.

## 3. Actores, datos y restricciones

| Actor | Alcance actual | Objetivo y restricción |
|---|---|---|
| ADMIN (`admin`) | Administración global e impersonación mediante contexto de empresa. | Operaciones administrativas ordinarias y consultas agregadas. Datos sensibles requieren autorización excepcional con permiso específico, motivo, alcance temporal/recurso y auditoría según DEC-01; la interfaz no sustituye autorización del servidor. |
| Empresa (`company`) | Operación de su empresa. | Administrar únicamente sus recursos y usuarios autorizados; no acceder a otras empresas. |
| Administrador de contrato (`contract_admin`) | Un contrato asignado dentro de una empresa. | Consultar y operar solo donde lo autorice el módulo. Actualmente no tiene acceso a reportes agregados de empresa. |
| Worker | Procesamiento asíncrono y trabajos programados. | Ejecutar tareas con los privilegios necesarios y contexto de empresa cuando corresponda. |
| Beat | Programación periódica de tareas. | Programar ejecuciones; no sustituye al worker que las procesa. |
| Operador de despliegue | Migraciones y configuración. | Usar credenciales separadas del proceso que atiende peticiones. |

**Entidades principales:** empresa, usuario, contrato, trabajador/equipo, requisito, documento/archivo, revisión IA, alerta, evento de calendario, reporte, suscripción/plan, actividad de auditoría, proceso/ejecución e incidente.

La empresa es la unidad de aislamiento. Un documento o archivo debe comprobar su pertenencia antes de emitir acceso. Los identificadores enviados por el navegador no conceden permisos por sí mismos. RUT, documentos personales, credenciales, tokens y contenido de archivos no deben aparecer en resúmenes globales sin necesidad justificada.

**Restricciones actuales:** PostgreSQL y sus funciones/RLS forman parte del comportamiento; SQLite no es un sustituto equivalente. Los adaptadores locales/simulados se distinguen de los productivos. ADMIN mantiene componentes de implementación con nombres internos históricos, aunque la superficie pública sea `/admin`.

### Adición de producto: planes y servicios (fuera de las 37 fichas)

Esta adición registra el alcance solicitado el 23-11-2026, sin crear un nuevo
requisito puntuable ni modificar la línea base. El detalle de comportamiento
esperado es:

- Una cuenta `company` puede consultar planes activos y el plan, estado y
  acceso de su empresa; `contract_admin` no accede a la suscripción.
- La primera contratación crea una suscripción `trial` por 30 días. Cambiar
  plan actualiza el plan asociado y conserva el periodo vigente; reactivar una
  suscripción cancelada vuelve a habilitarla según las reglas del backend.
- La pantalla confirma la operación y deja claro que no se realiza un cobro.
  ADMIN puede ver el plan de la empresa en cada fila de sus usuarios, sin
  modificarlo desde esa columna; la lista puede ordenarse por plan.
- No forma parte de este alcance una pasarela, el cumplimiento técnico de los
  límites del catálogo, el historial de facturas en el frontend ni cancelar la
  suscripción desde la pantalla.

La implementación tiene prueba focalizada de la respuesta/ordenamiento ADMIN
y compilación de producción del frontend. La interacción completa de la nueva
página no tiene todavía evidencia de recorrido manual o prueba end-to-end; no
se marca como aceptación integral.

## 4. Línea base de evidencia

| Ref. | Fuente | Alcance |
|---|---|---|
| EV-01 | [Validación actual](VALIDACION_ACTUAL.md) | Servicios, navegador, API, build y resultados de pruebas. |
| EV-02 | [Router administrativo](../BASE/app/backend/app/routers/admin.py) | Dashboard, empresas, búsqueda, usuarios y auditoría. |
| EV-03 | [Router de operación administrativa](../BASE/app/backend/app/routers/admin_ops.py) | Clientes comerciales, procesos, sistemas, incidentes e indicadores. |
| EV-04 | [Autorización](../BASE/app/backend/app/deps.py) y [políticas SQL](../BASE/modelo_datos/04_rls.sql) | Roles, alcance y RLS definido. |
| EV-05 | [Navegación administrativa](../BASE/app/frontend/app/ops/layout.tsx) | Secciones públicas `/admin`. |
| EV-06 | [Pruebas ADMIN](../BASE/app/backend/tests/test_admin.py) y [fixtures](../BASE/app/backend/tests/conftest.py) | Suite actualizada y preparación aislada de datos. |
| EV-07 | [Documentos](../BASE/app/backend/app/routers/documentos.py) y [reportes](../BASE/app/backend/app/routers/reportes.py) | Descarga, motivo, exportación y registro de actividad. |
| EV-08 | [Guía de empresa](../README_CLIENTE.md) | Inventario funcional preliminar; debe contrastarse con código y pruebas. |
| EV-09 | Suite backend completa y cambios de demo/Ops del 01-10-2026 | 363 pruebas aprobadas, cero fallidas; base PostgreSQL temporal, con advertencias conocidas del entorno. |
| EV-10 | Asignación de responsables desde Contratos, build frontend del 01-10-2026 | Panel de empresa para asignar cuentas existentes dentro de su tenant a un contrato; build Next.js correcto con 22 rutas. Sin prueba de navegador/API de mutación ni flujo completo de invitación/activación. |
| EV-11 | Validación final backend 14-10-2026 | `python -m pytest -q` en `BASE/app/backend` = 399 aprobadas, 0 fallidas; 1 warning residual de compatibilidad del stack `starlette.testclient` + `httpx`. No se declara producción ni cierre de DEC-08. |
| EV-12 | Regresión general backend/frontend/Compose 16-11-2026 | Backend: `python -m pytest -q` = 492 aprobadas, 0 fallidas; build frontend y `docker compose config --quiet` pasaron. PostgreSQL temporal sustituye `citext` y neutraliza `pg_trgm`; persiste un warning no bloqueante Starlette/httpx. No acredita despliegue productivo ni cierra RNF-VAL-01. |

Resultados históricos anteriores a la primera entrega, que no deben sumarse entre sí:

- Suite completa **antes** de actualizar las rutas de pruebas: 270 aprobadas y 24 fallidas, 294 casos.
- Suite focalizada **después** del ajuste: 13 aprobadas y 6 fallidas, 19 casos de ADMIN. No se volvió a ejecutar la suite completa después de ese cambio.
- Fallos de ADMIN en esa ejecución histórica: conversión UF a `numeric` en detalle comercial (1); tarea manual no registrada en `inproc` (5).
- Otros hallazgos de esa ejecución completa histórica: expectativas de esquema 6 frente a 7, contrato de error del motivo de descarga, prueba de aislamiento que omite ese motivo y cinco claves foráneas sin índice según la comprobación existente.
- Frontend compilado correctamente y ocho secciones administrativas recorridas en navegador; las operaciones de modificación sobre los datos actuales no se ejercitaron.

**Primera entrega de código (30-09-2026):** corregidos los seis fallos ADMIN mediante conversión explícita de UF a `numeric` y registro de `worker.ops_tasks` en el arranque API. Las pruebas de motivo e aislamiento se alinean con el comportamiento vigente; `09_indices_consola.sql` incorpora cinco índices y registra esquema 8. **Regresión completa: 295 aprobadas y 0 fallidas, 484,26 s**, incluidos ADMIN 19/19 y esquema 10/10 con migración desde 7 y repetición. Límites y advertencias en EV-01. No se aplicó la migración a la base habitual ni se volvió a recorrer el navegador.

**Validación completa posterior (01-10-2026):** tras integrar compatibilidad para las rutas administrativas documentadas `/api/v1/admin/ops`, estabilizar las pruebas de tendencia en límites de trimestre/mes, incluir empresas aprobadas sin usuarios en el resumen de baja actividad, auditar la creación de faenas sin tenant y evitar atribuciones de impacto empresarial sin evidencia, la suite completa pasó **363/363, 0 fallidas, 551,56 s** (EV-09). Ejecución en contenedor del backend con PostgreSQL temporal y modelo SQL montado; no modifica la base de datos local habitual. Persisten advertencias deprecadas de `datetime.utcnow()`, longitud JWT corta en fixtures, cliente de pruebas y consultas `DISTINCT`; la suite completa no se suma a resultados históricos.

## 5. Requisitos funcionales de ADMIN

Todas las rutas de API de esta sección son relativas a `/api/v1`. Cada requisito hereda los controles de seguridad de la sección 7.

### 5.1 Dashboard global — `/admin/dashboard`

**RF-DAS-01 — Resumen global**

- **Estado técnico:** IV.
- **Prioridad:** P1.
- **Avance estimado:** 100 %.
- **Fundamento del avance:** Universos acordados y documentados; contadores de documentos alineados con acreditación; denominador cero representado sin inventar un porcentaje; pruebas focalizadas, build y revisión visual reportada por el usuario aprobados.
- **Comportamiento esperado:** ADMIN consulta cantidades de empresas, contratos, trabajadores y usuarios, porcentaje de acreditación y documentos pendientes, próximos a vencer y vencidos.
- **Estado actual:** `GET /admin/stats` y el dashboard aplican estas definiciones: empresas incluye todos los estados y distingue aprobadas; contratos activos e históricos se separan; trabajadores/equipos excluyen bajas; usuarios excluye ADMIN y muestra habilitados aparte. Porcentaje y estados documentales comparten documentos obligatorios no EMSIPOR de empresas aprobadas. Sin documentos evaluables, los porcentajes son `null` y la interfaz muestra “N/A”. La morosidad permanece como alerta separada y no altera los KPI de empresas.
- **Pendientes / mejoras:** sin pendientes para el alcance de RF-DAS-01. El crecimiento de adopción y sus series pertenecen a RF-DAS-02.
- **Validación:** `test_stats_documentos_usan_mismo_universo_aprobado` cubre el universo de documentos, exclusión de opcionales/EMSIPOR y porcentajes nulos sin empresas aprobadas; build frontend aprobado y revisión visual confirmada por el usuario (14-11-2026). Consultar `VALIDACION_ACTUAL.md`.
- **Criterio de aceptación:** con datos controlados, cada contador coincide con su universo documentado; denominador cero no causa error; los estados documentales se distinguen; no se incluyen archivos ni identificadores personales innecesarios.


**RF-DAS-02 — Actividad y crecimiento**

- **Estado técnico:** PAR.
- **Prioridad:** P2.
- **Avance estimado:** 80 % (propuesta inicial).
- **Fundamento del avance:** Actividad mensual y series existentes; falta precisar el resumen de adopción y su separación de las métricas comerciales. Se conserva el 80 % como estimación previa, pendiente de revisión del equipo.
- **Comportamiento esperado:** ADMIN consulta evolución de empresas, usuarios y actividad de la plataforma. MRR y crecimiento comercial se presentan exclusivamente en Métricas SaaS; crecimiento de adopción no equivale a crecimiento de ingresos.
- **Estado actual:** serie mensual de eventos en dashboard; crecimiento disponible en Métricas. Evidencia EV-01/02/05. La respuesta compartida de stats también contiene MRR; disponer de ese dato en API no demuestra que se muestre en el dashboard.
- **Pendientes / mejoras:** Implementar las series de registro, aprobación y actividad según DEC-03 y contrastarlas con datos conocidos. Mantener indicadores comerciales fuera de la presentación del dashboard; revisar los consumidores del endpoint compartido antes de modificar su respuesta.
- **Validación:** Parcial: consultar evidencia de la sección 4; no se acredita el cierre de todos los criterios.
- **Criterio de aceptación:** CA-01: período, universo, definición y denominador cuando aplique, visibles junto a zona horaria. CA-02: meses sin actividad representados y valores consistentes entre vistas para la misma definición. CA-03: solicitudes registradas, empresas aprobadas y clientes activos son series/contadores distintos; el dashboard distingue altas y actividad de ingresos y no presenta MRR ni crecimiento comercial. Depende de RF-MET-01 y DEC-03.


### 5.2 Gestión global de empresas — `/admin/empresas`

**RF-EMP-01 — Listado y ficha agregada**

- **Estado técnico:** IV.
- **Prioridad:** P1.
- **Avance estimado:** 100 % (propuesta inicial).
- **Fundamento del avance:** Listado y ficha agregada implementados y recorridos en navegador dentro del alcance de lectura.
- **Comportamiento esperado:** listar empresas con estado, plan, usuarios, contratos, trabajadores, nivel de uso y última actividad; abrir detalle agregado.
- **Estado actual:** EV-01/02; `GET /admin/companies` y `GET /admin/companies/{id}`. La tabla «Empresas (cuentas)» muestra industria y estado de cuenta —al día, en riesgo, moroso o no aplica— además de sus agregados; el detalle expandible incluye cuentas/perfiles y responsables por contrato. RUT/email y descripción libre del evento no se incluyen en esta respuesta operativa.
- **Pendientes / mejoras:** Mantener regresión de permisos, ausencia de plan/actividad y carga completa de páginas. Sin defecto confirmado en el recorrido de lectura probado.
- **Validación:** Listado y ficha dentro del alcance de lectura recorridos en navegador; prueba API del último evento/actor aprobada (`test_admin.py`, 20/20 al 04-10-2026), build web Docker correcto y Next informó `Ready` tras recrear el contenedor. No se completó una comprobación HTTP de la ruta después de ese reinicio. Casos límite y regresión de mantenimiento pendientes.
- **Criterio de aceptación:** la carga mediante `paginarTodo` recupera todas las páginas de API (no implica paginación visual); empresa sin plan o actividad tiene representación explícita; ficha corresponde a la fila elegida; ni listado ni detalle incluyen archivos personales. Una consulta sin ADMIN se rechaza.
- **Límite:** el uso refleja eventos, no tiempo conectado. No equivale al endpoint comercial `/admin/clientes/{id}` de RF-MET-03.


**RF-EMP-02 — Aprobar o rechazar solicitudes de registro de empresas**

- **Estado técnico:** IV para el flujo de registro y aprobación verificado manualmente; el rechazo y las transiciones fuera del flujo normal requieren validación específica.
- **Prioridad:** P1.
- **Avance estimado:** 100 % para el flujo normal de creación y aprobación (estimación revisable; no equivale a cobertura completa de rechazo o casos límite).
- **Fundamento del avance:** Se verificó manualmente que el registro crea la empresa y su primer usuario en estado pendiente; tras la autorización de ADMIN, la cuenta queda aprobada con rol `company`. Los endpoints de rechazo existen, pero esa ruta no forma parte de la validación manual informada.
- **Comportamiento esperado:** Una persona registra una empresa y su usuario inicial. La empresa y la cuenta quedan pendientes de revisión y no se habilitan para operar antes de la aprobación. ADMIN puede aprobar o rechazar la solicitud; al aprobar, la empresa y su primer usuario pasan a estado aprobado y el usuario opera con rol `company`. El rechazo debe conservar el motivo.
- **Estado actual:** `POST /auth/register` crea empresa y usuario inicial pendientes; el usuario se crea con rol `company`. `POST /admin/companies/{company_id}/approve` cambia el estado de la empresa y de sus usuarios a `approved`, guarda actor y fecha de aprobación y registra un evento de tipo `actualizacion`, con la descripción `Cuenta approved por administrador , verificado por mi parte`. El usuario del proyecto confirmó manualmente el flujo de creación pendiente, aprobación y descripción del evento de auditoría el 07-10-2026. Existe `POST /admin/companies/{company_id}/reject`, que recibe motivo y guarda el estado rechazado, pero no se aportó verificación manual de ese recorrido.
- **Pendientes / mejoras:** Probar el rechazo y que el motivo sea visible donde corresponda; definir y validar qué sucede al aprobar o rechazar una empresa ya aprobada/rechazada; completar regresión de autorización y errores. La auditoría del evento de aprobación normal quedó verificada con el tipo y descripción indicados; no implica que estén validados otros resultados o transiciones.
- **Validación:** Aprobación y evento de auditoría asociado: verificación manual informada por el usuario del proyecto el 07-10-2026; detalle en `VALIDACION_ACTUAL.md`. Rechazo, transiciones repetidas y recorrido negativo: pendientes de validación específica.
- **Criterio de aceptación:** el registro deja empresa y usuario inicial pendientes; antes de aprobar no se habilita el acceso operativo; ADMIN aprueba y ambos estados quedan aprobados, manteniendo el rol `company`; ADMIN puede rechazar con motivo; un actor sin ADMIN no puede aprobar/rechazar; actor, fecha y resultado quedan auditados. Las reglas para re-procesar una solicitud ya resuelta deben definirse y comprobarse antes de cerrar esos casos.
- **Dependencia:** RF-AUD-01. Revisar reglas existentes antes de cambiarlas.


### 5.3 Buscador global — `/admin/busqueda`

**RF-BUS-01 — Búsqueda por categoría**

- **Estado técnico:** IV.
- **Prioridad:** P1.
- **Avance estimado:** 100 % (alcance funcional verificado por el usuario, 10-11-2026).
- **Fundamento del avance:** Búsqueda disponible en cinco categorías; personas se buscan por RUT. La barra acepta términos parciales separados por espacios y referencias activas, y exige que cada término coincida con algún campo del mismo resultado o de su empresa asociada. El explorador presenta referencias activas como chips removibles. El usuario confirmó haber realizado pruebas y verificado el funcionamiento del requisito. La autorización granular se sigue evaluando por separado en RF-BUS-02.
- **Comportamiento esperado:** Búsqueda por categoría. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** `GET /admin/search` puede consultar empresa, contrato, trabajador/persona, equipo o usuario; la interfaz presenta un botón por categoría que despliega su lista y permite seleccionar resultados. El panel de referencias permite filtrar por valores de catálogo; los chips activos se pueden retirar. Cada término parcial separado por espacios, incluyendo las referencias activas del explorador y el texto libre, debe coincidir en algún campo del mismo resultado; para contratos, personas, equipos y usuarios también se consideran datos de la empresa asociada. La API conserva filtros de servidor para integraciones que los utilicen. Busca por RUT de empresa y trabajador; las cuentas de acceso no tienen RUT. El panel plegable «Explorar y seleccionar datos para buscar» ofrece hasta 100 empresas, cargos, contratos y marcas de equipo, además de los tipos oficiales de equipo. No incluye datos personales en el catálogo. La ficha agregada se expande en la fila concreta seleccionada, muestra resumen y último evento con actor, y solo permite una ficha abierta a la vez; no muestra documentos ni contenido documental. Al cambiar búsqueda/fila o cerrar la ficha, se invalida la solicitud anterior para descartar respuestas tardías. Conforme a DEC-02, se excluyen administradores de plataforma y usuarios sin empresa; estos últimos se gestionan en sus vistas específicas. EV-01/02.
- **Pendientes / mejoras:** ninguno para la funcionalidad de búsqueda comprendida en RF-BUS-01. La autorización por categoría y el control de acceso a detalles permanecen bajo RF-BUS-02.
- **Validación:** pruebas backend focalizadas registradas en EV-01 y confirmación manual del usuario (10-11-2026) de que probó y verificó el funcionamiento de RF-BUS-01. La validación manual es reportada por el usuario, no una ejecución independiente.
- **Validación (04-10-2026):** filtro por categoría, RUT de trabajador, ausencia de RUT en resultados y filtros específicos de empresa, contrato, persona, equipo y usuario: `test_admin_busqueda.py`; compatibilidad del esquema vigente y heredado 10: `test_esquema.py`. Suite focalizada: 34 aprobadas, 0 fallidas; regresión ampliada de administración: 58 aprobadas, 0 fallidas. Compose inició API y web con la base en versión 10; health de esquema devolvió 200. No se recorrió el navegador.
- **Interfaz del buscador (04-10-2026):** revisión del código confirma filtros de cargo/tipo de equipo cargados desde catálogos, búsqueda con texto vacío cuando hay filtros específicos, ficha agregada bajo cada fila y control de una sola ficha abierta. La invalidación por búsqueda, fila y cierre impide aplicar respuestas tardías.
- **Mejora de búsqueda y referencias (07-10-2026):** la búsqueda combina términos parciales de campos diferentes, incluyendo la empresa asociada. El panel plegable de referencias presenta empresas, cargos, contratos, tipos y marcas de equipo, con un máximo de 100 valores para las categorías dinámicas; al seleccionar un valor se incorpora a la barra. La prueba backend verifica el catálogo y la combinación de marca, patente, tipo y nombre de empresa. El build frontend comprueba compilación y tipos; el recorrido visual en navegador queda pendiente.
- **Explorador como filtros seleccionables (07-10-2026):** se retiraron los selectores desplegables de categoría de resultado y tipo de equipo. Las referencias del panel se activan/desactivan y aparecen como chips removibles dentro de la barra, combinadas con el texto libre. Prueba del contrato del catálogo y build web en EV-01.
- **Criterio de aceptación:** un equipo no aparece como trabajador; resultados conservan categoría y empresa correctas; búsqueda vacía/corta/larga se valida; los límites no se presentan como un total exhaustivo si no lo son. La autorización al consultar una ficha se valida en RF-BUS-02.

- **Validación de entradas (30-09-2026):** se rechazan con 422 consultas ausentes, vacías, de un carácter, de solo espacios o de más de 100 caracteres. Tras `strip`, menos de dos caracteres produce `BUSQUEDA_INVALIDA`; el máximo de 100 se aplica al parámetro original. Se prueban límites válidos 2/100 y normalización de espacios. Suite buscador + ADMIN: 32/32; EV-01.

- **Límites de resultados (30-09-2026):** API devuelve `limite_por_categoria` y `hay_mas`, consultando un elemento adicional por categoría y ordenando por nombre/ID. `total` conserva el número de elementos devueltos por compatibilidad; no es un total global. La interfaz muestra «Resultados mostrados», el límite y un aviso para refinar si hay más coincidencias. No se incorpora paginación del buscador. Pruebas y límites de validación en EV-01.


**RF-BUS-02 — Restricciones por información**

- **Estado técnico:** IV.
- **Prioridad:** P0.
- **Avance estimado:** 100 % (cierre técnico 10-11-2026).
- **Fundamento del avance:** La búsqueda y las fichas vinculadas aplican permisos en servidor; las concesiones se validan por categoría, titular, vigencia, empresa y recurso. Las exportaciones ZIP requieren una autoconcesión específica de exportación y filtran los datos según el alcance global o de empresa elegido.
- **Comportamiento esperado:** El buscador autoriza cada categoría y su detalle en servidor según capacidades del actor; las etiquetas de permisos devueltas no sustituyen los controles efectivos.
- **Estado actual:** Se exige ADMIN. Las búsquedas explícitas de trabajadores y usuarios exigen `X-Access-Grant`; la API verifica titularidad, categoría, expiración, revocación y alcance. Sin concesión, la ficha directa conserva métricas agregadas y redacta identidades; con concesión muestra solo las cuentas/actores dentro de su alcance. El ZIP requiere `X-Access-Grant` de tipo `exportacion`, creado para el ADMIN autenticado y con vigencia de una hora; puede limitarse a una empresa o abarcar todas. En modo empresa, solo exporta esa empresa, filas asociadas y catálogos `planes`/`ops_componentes`; el PDF continúa como resumen global agregado.
- **Pendientes / mejoras:** Ninguno dentro de la búsqueda global, su ficha de empresa vinculada y las exportaciones probadas. La lista de administración de usuarios (`GET /admin/users`) es una superficie de RF-USU separada y requiere su propia validación; no queda cubierta por este estado.
- **Validación:** La regresión previa de `test_admin_busqueda.py`, `test_admin.py`, `test_admin_backups.py` y `test_privacidad.py` registró **83 aprobadas**. La actualización de exportación pasó `test_admin_backups.py`: **20 aprobadas**, incluyendo concesión ausente, ordinaria, revocada o expirada; filtros de empresa/global y exclusión de columnas sensibles. La regresión combinada de respaldos, búsqueda y privacidad pasó **59/59**; `npm run build` pasó. El usuario confirmó el recorrido manual de descarga global y por empresa, con auditoría correcta (16-11-2026).
- **Criterio de aceptación:** sin concesión válida, el actor no recibe resultados de trabajador/usuario ni identidades en el detalle directo; una concesión inválida, vencida, revocada, ajena o fuera de alcance no expone registros. Las respuestas de búsqueda y ficha no incluyen tokens, contraseñas ni RUT; no exponen contenido documental. El ZIP requiere una concesión `exportacion` vigente del ADMIN autenticado y, en modo empresa, no contiene filas de otras empresas; no concede acceso por persona/recurso. Cada petición valida autorización en servidor.


### 5.4 Métricas SaaS — `/admin/metricas`

**RF-MET-01 — Definiciones y evolución**

- **Estado técnico:** IV.
- **Prioridad:** P1.
- **Avance estimado:** 100 % dentro del alcance funcional acordado.
- **Fundamento del avance:** diccionario, fuentes/unidades y ventanas visibles; MRR/ARR con valores conocidos en UF mensual y CLP anual; serie de snapshot con ausencia diferenciada de cero; revisiones IA diferenciadas de documentos únicos; historial de términos, NRR consolidado y agrupamiento visual de planes con IDs preservados. La baja actividad y el desglose de uso/adopción se presentan en Salud de clientes, según DEC-03.
- **Comportamiento esperado:** ADMIN consulta indicadores de adopción y comerciales en Métricas SaaS con definición, fuente, período y unidad; las cuentas habilitadas se distinguen de usuarios con actividad efectiva.
- **Estado actual:** clientes activos, usuarios habilitados, DAU/WAU, revisiones IA, actividad mensual, MRR y series comerciales; la presentación de baja actividad, uso/adopción y distribución de usuarios por plan/industria se encuentra en Salud de clientes. Las tarjetas/gráficos incorporan ayudas informativas; el resumen MRR informa el valor UF configurado, su fuente y vigencia. DAU/WAU utiliza día/semana calendario `America/Santiago` y series completas. El historial conserva estado, plan y términos contratados por evento; el NRR consolidado usa la cohorte activa al inicio del período y excluye nuevas altas. La implementación v26 fija la fecha de inicio del historial y deja sin dato los períodos anteriores no reconstruibles. EV-01/02/03 y [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).
- **Pendientes / mejoras:** ninguno dentro de los criterios funcionales acordados. El NRR por plan sigue siendo opcional. La suite backend completa pasó 565/565 el 29-11; la aprobación de producción, revisión legal y preparación del entorno continúan fuera del cierre funcional de esta ficha. Los estados de suscripción que no sean activos/trial se muestran separados y no califican como clientes activos: `past_due` se identifica como pago atrasado; otros estados se agrupan como «otro estado/no activo».
- **Validación:** 7 pruebas focalizadas únicas pasaron en PostgreSQL temporal, incluidos NRR conocido, precios contratados, migración/backfill, cambio/cancelación, valores MRR/ARR conocidos, período anual en CLP, ausencia de snapshot frente a cero, semántica y series DAU/WAU, y unidad de revisiones IA. El build frontend pasó y el agrupamiento visual se comprobó con datos sintéticos, manteniendo IDs separados. La BD Compose de desarrollo reportaba esquema 26; no se aplicó una migración durante esta validación.
- **Criterio de aceptación:** cada indicador expone su definición, fuente, período y unidad; casos conocidos producen valores esperados; ausencia de snapshot se diferencia de cero; revisiones procesadas no se etiquetan como documentos únicos. Las series de MRR y crecimiento comercial se presentan en Métricas SaaS. Usuarios habilitados, usuarios con eventos y sesiones vigentes tienen etiquetas y universos diferenciados. Solo empresas aprobadas con suscripción activa o trial cuentan como clientes activos; `past_due` y los demás estados se presentan aparte como pago atrasado u «otro estado/no activo». Para el NRR consolidado: la cohorte se fija al inicio del mes, las nuevas altas quedan fuera, se aplican términos contratados y cancelaciones desde su solicitud, y los períodos anteriores al inicio del historial quedan como `null`; editar el catálogo no reescribe contratos vigentes. DAU/WAU cuenta usuarios únicos con actividad humana en ventanas calendario de `America/Santiago`, excluyendo ADMIN y eventos del sistema.
- **Dependencia:** DEC-03/04.


**RF-MET-02 — Sesiones y tiempo de uso**

- **Estado técnico:** Implementado y validado con pruebas focalizadas; revisión visual pendiente.
- **Prioridad:** P2.
- **Avance estimado:** 100% de implementación funcional.
- **Fundamento del avance:** heartbeat autenticado desde el portal de clientes, deduplicación entre pestañas, persistencia por sesión y agregados diarios por empresa/usuario; el servidor acredita hasta 120 segundos por señal y no completa brechas mayores. Retención conectada a `ops_retencion`.
- **Comportamiento esperado:** ADMIN consulta en Salud de clientes los minutos activos promedio por usuario medido y el denominador, con período seleccionable. Es la única métrica de duración que se presenta; la duración promedio estimada por sesión se retiró de la interfaz.
- **Estado actual:** el JWT incluye el ID de sesión lógica; la rotación conserva el mismo ID y cada login nuevo crea otro. El portal envía señales solo con sesión autenticada, pestaña visible e interacción real (clic, teclado, toque o scroll), y deja de enviarlas tras cinco minutos sin interacción. El backend valida usuario, sesión y refresh vigente; excluye ADMIN. Se guardan agregados diarios y no cada ping.
- **Ventanas y agregación:** hoy, últimos 7 días, últimos 30 días o mes calendario, con límites `America/Santiago`. Las sesiones simultáneas se suman incluso si exceden el tiempo de reloj; el denominador son usuarios únicos con señal medida. Sin usuarios medidos, el promedio es `null`/N/A y el total muestra 0; con usuarios medidos y cero segundos, el promedio es 0.
- **Retención:** los registros de sesión y agregados por usuario se eliminan después de 90 días; el agregado diario por empresa, sin identificador de usuario, después de 12 meses, conforme a DEC-08.
- **Validación:** 28 pruebas focalizadas aprobaron en PostgreSQL temporal, incluidas autenticación/rotación, deduplicación, sesiones simultáneas, límites de señal, ventanas, N/A frente a cero, retención y esquema 20. `npm run build` pasó. La revisión visual de Salud de clientes queda pendiente.
- **Criterio de aceptación:** un token expirado o revocado no acredita actividad; solo se mide con sesión autenticada, pestaña visible e interacción reciente; una señal perdida acredita como máximo 120 segundos y una brecha mayor no se reconstruye; la rotación no duplica sesiones y las pestañas de una sesión lógica no duplican tiempo. El promedio presenta ventana, usuarios medidos y zona horaria. La métrica estimada no se etiqueta como medida.


**RF-MET-03 — Detalle comercial y conversión UF**

- **Estado técnico:** PAR.
- **Prioridad:** P1.
- **Avance estimado:** 85 % (propuesta inicial).
- **Fundamento del avance:** Detalle comercial y conversión UF implementados; defecto SQL corregido y cálculo mensual contrastado. Se conserva el 85 % como estimación previa; faltan metadatos y cobertura adicional.
- **Comportamiento esperado:** ADMIN consulta el detalle comercial y su MRR convertido a CLP con la regla, valor UF y período identificables.
- **Estado actual:** La llamada convierte UF explícitamente a numeric. La sección ADMIN de Ajustes de negocio mantiene valor UF, fecha de vigencia y fuente/referencia; la tasa se usa en cálculos en vivo y snapshots próximos. Las métricas históricas guardadas no se recalculan automáticamente.
- **Pendientes / mejoras:** La actualización automática desde una fuente oficial y completar casos de período anual, otras monedas y denegación específica del detalle.
- **Validación:** Parcial: defecto corregido y caso mensual/404 aprobados el 30-09-2026 (EV-01, test_cliente_detalle_y_404). No se cierra todo el requisito.
- **Criterio de aceptación:** una suscripción en UF devuelve detalle sin error y MRR según valor UF/período/moneda documentados; se identifica la fecha/fuente del valor aplicado. Se prueba también empresa inexistente y acceso no autorizado.

**Ajustes de negocio ADMIN (complemento de RF-MET-03):** pantalla bajo
`/admin/ajustes-negocio` para modificar UF vigente, fecha/fuente, CAC, margen
bruto y objetivo de churn. El motivo tiene mínimo 12 caracteres; las tasas y
rangos numéricos se validan en cliente y servidor. Los cambios sobreviven
reinicios y registran actor, fecha, motivo y valores anterior/nuevo en auditoría.
El CAC y margen son estimaciones internas. La UF manual afecta cálculos en vivo
y snapshots futuros; los snapshots históricos no se reescriben. El resumen
LTV/CAC no se cachea; si falta churn de ingresos, la interfaz lo indica por
separado y puede mostrar el payback calculable con el CAC guardado.


### 5.5 Alertas y salud — `/admin/salud`, `/admin/sistemas`

**RF-SAL-01 — Riesgos por empresa**

- **Estado técnico:** IV dentro del alcance resumido acordado.
- **Prioridad:** P1.
- **Avance estimado:** 100 % dentro del alcance resumido acordado.
- **Fundamento del avance:** se validan los umbrales DEC-04, la ausencia de actividad humana por 30 días, los estados sin usuarios/sin documentos evaluables, el universo de usuarios elegibles y los totales reales de las listas resumidas. El umbral <50% es una señal descriptiva adicional.
- **Comportamiento esperado:** Riesgos por empresa. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** hay indicadores de baja acreditación (<70%), contratos con tres o más documentos requeridos faltantes/vencidos, vencidos por empresa, morosidad y alertas activas. La actividad se calcula entre cuentas aprobadas, activas y no ADMIN, en los últimos 30 días; la ausencia de actividad humana en ese universo es el criterio formal DEC-04. Menos de 50% de usuarios activos se muestra solo como señal descriptiva; también se distinguen empresas sin usuarios. Las empresas aprobadas sin documentos obligatorios evaluables aparecen en una categoría informativa separada. Los riesgos por contrato presentan los 25 valores más prioritarios y las alertas las 50 más recientes; cada lista informa el total real, sin ofrecer navegación al resto. Los cambios se reflejan en `/admin/salud` y en el resumen de `/admin`.
- **Pendientes / mejoras:** ninguno dentro de este alcance funcional resumido. La paginación completa, los umbrales operacionales/reintentos y la trazabilidad de incidentes corresponden a RF-SAL-02/03 o a fases posteriores; no forman parte del cierre de RF-SAL-01.
- **Validación:** cuatro pruebas focalizadas en PostgreSQL temporal verifican empresas sin usuarios/documentos evaluables, actividad solo de usuarios elegibles, límites de acreditación y listados con más de 25 contratos/50 alertas. `npm run build` pasó. La evidencia detallada está en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).
- **Criterio de aceptación:** acreditación bajo 70% cuando hay documentos obligatorios evaluables; tres o más documentos requeridos en falta/vencidos por contrato; y ausencia de actividad humana atribuible a usuarios aprobados, activos y no ADMIN durante los últimos 30 días. El corte <50% de usuarios activos es descriptivo y no activa por sí mismo el riesgo formal DEC-04. No tener usuarios o datos evaluables se clasifica por separado, no como sano ni como riesgo cero. Los contratos muestran el total global y los 25 más prioritarios; las alertas muestran el total global y las 50 más recientes. No hay paginación en este alcance resumido aprobado; la interfaz identifica claramente que las filas son una muestra priorizada/reciente.


**RF-SAL-02 — Estado operacional verificable**

- **Estado técnico:** IV/100% para el alcance funcional local Compose; la acreditación productiva se mantiene fuera de alcance.
- **Prioridad:** P1.
- **Avance estimado:** 100 % dentro del alcance funcional local (28-11-2026, versión 1.30).
- **Fundamento del avance:** las sondas comprueban API, PostgreSQL, Redis/workers Celery y Storage local. Las pruebas actuales cubren API inaccesible aunque el worker siga respondiendo, la diferencia entre worker activo y cola vacía, expiración del heartbeat, respuestas 5xx, umbral p95, Redis caído y límite de cola. Se documentó la recuperación local de API, worker, Redis y PostgreSQL. Los umbrales de configuración quedan explícitos como defaults operativos locales, no objetivos de disponibilidad aprobados.
- **Comportamiento esperado:** Estado operacional verificable. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** la sonda HTTP consulta `OPS_API_HEALTH_URL` cuando está configurada y reporta la latencia de esa verificación; la API recoge solicitudes, errores 5xx y latencia en una ventana de 5 minutos. Si no hay fuente o muestras, no presenta un p95 medido. PostgreSQL se comprueba con `SELECT 1` y marca degradación sobre 85% de conexiones; Redis y workers Celery se verifican con ping/inspección, además de profundidad de cola. Storage local usa un objeto canario de escritura/lectura/eliminación. Azure Blob permanece `no_verificado` para evitar operaciones potencialmente facturables. Los valores predeterminados son p95 >800 ms, cola >500, heartbeat TTL 300 s, incidente caído tras 3 latidos fallidos, monitoreo tras 5 sanos, resolución tras 30 minutos sanos y anti-rebote de 10 minutos. El impacto empresarial permanece `indeterminado` si no existe relación verificable.
- **Pendientes / mejoras:** ninguno dentro del alcance funcional local. No se acredita disponibilidad de proveedores externos, SLA/uptime productivo, recuperación ante pérdida total ni redelivery de tareas en curso tras caída abrupta del worker. La investigación correlacionada de incidentes corresponde a RF-SAL-03.
- **Validación:** seis pruebas focalizadas actuales de sondas en `tests/test_ops.py`, ejecutadas el 28-11: **6 aprobadas, 0 fallidas**, con un warning no bloqueante de Starlette/httpx. La ejecución distribuida y recuperación manual local del 20-11 están registradas en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md). Aunque al corte de esta validación (28-11) no se había repetido la suite backend completa, la regresión general posterior del 29-11 pasó 565/565, 0 fallidas y código 0, con 1 warning no bloqueante Starlette/httpx; finalizó aproximadamente a las 16:00.
- **Criterio de aceptación:** la API inaccesible se detecta aunque el worker siga activo; el estado del worker se obtiene por ping/inspección y no se infiere de una cola vacía; un heartbeat vencido se marca caído tras el TTL; las métricas sin muestras/fuente no se presentan como medidas reales; los umbrales locales producen degradación/caída/resolución según la regla documentada.
- **Dependencia:** RNF-OPE-01 queda IV/100% en el alcance local; DEC-07 no fija SLA ni objetivos de disponibilidad sin una línea base representativa.


**RF-SAL-03 — Procesos e incidentes**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 95 % (reevaluado el 12-11-2026).
- **Fundamento del avance:** Catálogo, acciones, historial y scheduling común implementados; se verificó Celery Beat→Redis→worker en Compose. El progreso/etapa se persiste y se actualiza automáticamente en UI cuando el runner aporta hitos medibles; el historial queda junto al proceso y se refresca sin recarga ni reemplazar el contenido visible. El usuario reportó verificados manualmente reintentos y alertas, pero no se registraron los casos concretos; la trazabilidad investigable sigue pendiente y la evidencia operativa no se pondera todavía en el porcentaje.
- **Comportamiento esperado:** ADMIN consulta procesos, ejecuta trabajos manuales, pausa/reanuda los permitidos y gestiona incidentes con actor y resultado trazables.
- **Estado actual:** los horarios de vencimientos, reportes, purga, heartbeat, disponibilidad, snapshots y retención usan el mismo dispatcher y ciclo de historial. El despachador de reportes evalúa los cinco campos cron cada minuto en `America/Santiago`. Las corridas `seed_demo` se identifican y no participan en la tasa real de éxito. En la verificación distribuida de Compose del 03-11, con esquema 12, reportes y heartbeat se procesaron y quedaron `ok` en el historial. En la entrega del 12-11 se añadió progreso persistido y actualización automática del historial (migración 19); consultar la sección correspondiente de `VALIDACION_ACTUAL.md`.
- **Pendientes / mejoras:** documentar los errores y la recuperación incluidos en la verificación manual reportada; completar trazabilidad investigable del incidente (componente/proceso, operación, timestamps, resultado/error e identificador de correlación cuando estén disponibles) y asociación verificable a empresa, respetando minimización, acceso y retención de DEC-08.
- **Validación:** parcial: 54 pruebas focalizadas de operaciones y esquema aprobaron la persistencia/seguimiento de progreso; el build frontend pasó. Además, 124 pruebas focalizadas de operaciones, reportes, esquema, semillas demo y arranque/configuración y la ejecución distribuida local se verificaron en cortes previos. No equivale a la suite backend completa ni a aceptación integral.
- **Criterio de aceptación:** ejecución llega a estado final y conserva actor; una ejecución incompatible concurrente se rechaza; pausa requiere motivo; proceso continuo no se pausa como cron; cierre de incidente requiere resolución; acciones quedan auditadas. Cada incidencia conserva suficiente contexto para investigar qué ocurrió y dónde: componente/proceso, operación, momento, resultado/error e identificador de correlación cuando estén disponibles, sin almacenar secretos o datos personales innecesarios. El impacto se asocia a empresa solo con evidencia verificable; si no se conoce, se indica global/indeterminado y no se atribuye automáticamente a todas las empresas. Probar la consulta y correlación del historial con los permisos y retención definidos en DEC-08.
- **Alcance:** validar modo local `inproc` y recorrido Celery por separado. La trazabilidad correlacionable y asociación empresarial verificable acordadas en DEC-06 todavía no están implementadas; hasta entonces no inferir impacto individual a partir del estado global.


### 5.6 Usuarios, roles y permisos — `/admin/usuarios`

**RF-USU-01 — Ciclo de vida desde la consola**

**Identificación de cuentas (30-09-2026):** listado y respuestas de modificación de usuarios exponen correo real únicamente bajo autorización ADMIN. La interfaz muestra nombre y correo, o «Sin nombre registrado» junto al correo, y permite filtrar por ambos. Las confirmaciones de revocación/reactivación incluyen correo. Este dato es necesario para identificar al destinatario de los permisos; no se modifica la minimización del buscador global.

- **Registro y perfil (05-10-2026):** el registro solicita el nombre completo del usuario que crea la cuenta, distinto de la razón social, y lo persiste en `users.nombre`. La sección autenticada «Mi perfil» permite cambiar nombre, correo y contraseña; el cambio de contraseña exige la actual. Usa `/auth/me`, sin cambio de esquema.
- **Estado técnico:** IV en alcance simplificado.
- **Prioridad:** P1.
- **Avance estimado:** 100 % en el alcance simplificado acordado (28-11-2026).
- **Fundamento del avance:** la invitación y activación se realizan por el flujo existente del administrador de empresa; la consola ADMIN permite listar, buscar, ordenar, paginar y cambiar estado/alcance de usuarios, incluida transferencia directa entre empresas aprobadas. En esta revisión pasaron la paginación de 10 cuentas en cuatro páginas (`page_size=3`) y las pruebas focalizadas de transferencia sin herencia de contrato y rechazo de empresas destino no aprobadas. Las pruebas existentes de autorización, revocación/reactivación, auditoría e invitación siguen en la suite; la corrida agrupada no terminó en esta revisión.
- **Comportamiento esperado:** Ciclo de vida desde la consola. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** la empresa invita desde `/gestion-cuentas`; el enlace de activación permite establecer contraseña y luego iniciar sesión. No se agrega una invitación global ADMIN. La consola ADMIN lista 25 usuarios por página, con búsqueda, ordenamiento, total y navegación; la API permite páginas de hasta 100. Revocar/reactivar conserva la identidad, invalida sesiones y refresh tokens, y reactivar exige nuevo login. Cambios de rol/empresa/contrato requieren motivo, se auditan e invalidan sesiones. Una transferencia directa ADMIN reemplaza la empresa, requiere que el destino esté aprobado y no hereda el contrato; el acceso al contrato destino debe asignarse explícitamente. El esquema vigente exigido por la API es **26**. El plan de empresa en el listado es informativo y queda fuera de este requisito.
- **Pendientes / mejoras:** ninguno dentro de este alcance simplificado. Matriz completa de permisos, combinaciones y aislamiento entre empresas/contratos siguen en RF-USU-02; historial de autenticación y auditoría transversal siguen en RF-AUD-02. La aprobación productiva y la migración efectiva de cada entorno no se consideran cerradas.
- **Validación:** pasaron `test_listado_usuarios_pagina_todas_las_cuentas_de_prueba`, `test_transferencia_directa_no_hereda_contrato_de_origen` y `test_transferencia_directa_exige_empresa_destino_aprobada`, ejecutadas individualmente. La corrida agrupada con identidad, reactivación e invitación fue interrumpida tras más de 10 minutos y no se considera aprobada; no se repitió build porque no cambió el frontend. Evidencia y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).
- **Criterio de aceptación:** invitar y activar cuentas mediante el flujo existente de empresa; ADMIN lista las cuentas del alcance sin omisiones al navegar sus páginas (validación acotada a 10 cuentas); cambios de rol, empresa y contrato requieren autorización, validación del destino, motivo y auditoría; la transferencia directa ADMIN reemplaza la empresa y no hereda contratos. No exponer contraseñas ni tokens. La revocación impide el acceso a API y la renovación de sesión; la reactivación exige un nuevo login. No incluye pruebas de volumen superior a 10 cuentas, matriz exhaustiva de permisos ni aceptación productiva.

- **Evidencia de reactivación (30-09-2026):** `test_admin_reactivacion.py` verifica revocación por POST y PATCH, bloqueo durante desactivación, rechazo de JWT/refresh anteriores tras reactivar, nuevo login/refresh funcionales y denegación sin ADMIN. Migración 8→9 e idempotencia en `test_esquema.py`; build frontend y resultados en EV-01.


**RF-USU-02 — Coherencia de alcance**

- **Estado técnico:** PAR.
- **Prioridad:** P0.
- **Avance estimado:** 80 % (propuesta inicial).
- **Fundamento del avance:** Backend valida alcance y la interfaz confirma los cambios sensibles; falta cerrar la matriz de autorización y validar todas las combinaciones y guardas acordadas.
- **Comportamiento esperado:** Coherencia de alcance. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** roles `admin`, `company`, `contract_admin`; backend valida contrato perteneciente a empresa. La consola presenta confirmación contextual para cambios de rol, empresa o contrato, exige motivo de al menos 12 caracteres y registra actor, motivo y valores anteriores/nuevos; el cambio invalida las sesiones del usuario. Los selects separados pueden enviar combinaciones inválidas que el backend rechaza; no se demostró persistencia de alcance inconsistente.
- **Pendientes / mejoras:** probar combinaciones rol/empresa/contrato, ausencia de cambios parciales ante error, guardas del último ADMIN y denegación por API. La confirmación y el motivo en la interfaz no sustituyen autorización del servidor ni validación integral.
- **Validación:** Parcial: consultar evidencia de la sección 4; no se acredita el cierre de todos los criterios.
- **Criterio de aceptación:** guardar rol/empresa/contrato como combinación válida; rechazo no deja cambios parciales; el usuario recibe su alcance efectivo vigente en la siguiente petición; no puede adquirir permisos de otra empresa manipulando headers o cuerpo. Guardas contra pérdida del último administrador según DEC-01.


### 5.7 Auditoría — `/admin/auditoria`

**RF-AUD-01 — Cambios administrativos**

- **Estado técnico:** IV para el alcance funcional verificado.
- **Prioridad:** P0.
- **Avance estimado:** 100 % (reevaluado el 20-11-2026).
- **Fundamento del avance:** El usuario confirmó la revisión manual de mutaciones administrativas acordadas y de cambios de permisos/roles, estados y pausa/reanudación, incluidos valores anterior/nuevo, motivo y metadatos de auditoría. Las suites completas de procesos administrativos y contratos sumaron 71 pruebas aprobadas.
- **Comportamiento esperado:** Registrar cambios administrativos y de catálogos con actor, objeto, operación, alcance, fecha y resultado, incluyendo administradores sin empresa y distinguiendo eliminación, desactivación y actualización.
- **Estado actual:** se consideran verificadas las mutaciones acordadas en usuarios/empresas, contratos, catálogos y plantillas, concesiones de acceso, plataformas, procesos y regeneración demo, según la revisión manual reportada por el usuario y las pruebas disponibles. Las consultas de auditoría global y de usuarios están registradas. El borrado físico de contratos está deshabilitado (410) y no se presenta como realizado.
- **Pendientes fuera del cierre funcional:** la aplicabilidad contractual/legal de DEC-08 y la preparación productiva se gestionan en RNF-PRV-01; no forman parte del cierre funcional de esta ficha.
- **Validación:** La regresión focalizada identificó y corrigió una expectativa incorrecta de descripción en la prueba de contrato. Luego aprobaron los archivos completos `tests/test_ops.py` y `tests/test_contratos.py`: **71 pruebas, 0 fallidas** (queda un warning de deprecación Starlette/httpx). El usuario confirmó manualmente la auditoría de cambios de permisos/roles, estados y pausa/reanudación el 20-11-2026. Los casos automatizados incluyen cambios de estado de empresa/usuarios, catálogo, revocación sin empresa y ciclo de contratos. Ninguna de estas evidencias equivale a validación integral de privacidad o preparación productiva.
- **Criterios de aceptación (simplificados):**
  1. Los cambios administrativos relevantes generan un evento persistente y consultable que identifica actor, fecha, objeto y acción, incluso si el actor o la entidad no tienen empresa asociada.
  2. Cuando un cambio modifica valores o estado, el evento permite entender qué cambió (antes/después); las transiciones de ciclo se distinguen claramente y conservan el motivo cuando la operación lo exige.
  3. El registro no expone secretos ni datos innecesarios. Una operación deshabilitada, como el borrado físico de contratos, no se presenta como realizada.
- **Estado de validación:** 100% IV/P0 para los criterios funcionales descritos, según validación manual reportada por el usuario y pruebas focalizadas. No certifica por sí solo privacidad, retención ni preparación productiva.


**RF-AUD-02 — Historial de autenticación**

- **Estado técnico:** IV para el alcance funcional acordado.
- **Prioridad:** P1.
- **Avance estimado:** 100 % (25-11-2026).
- **Fundamento del avance:** La revisión estática confirma registro persistente y minimizado, consulta autorizada y auditada, retención de 12 meses, revocación administrativa y protección append-only con purga controlada. La aceptación no exige una prueba de manipulación criptográfica ni un evento por sesión individual al revocar administrativamente.
- **Comportamiento esperado:** Conservar un historial consultable de autenticación, cierre y revocación sin sobrescribir eventos anteriores al actualizar last_login_at.
- **Estado actual:** `auth.py` registra ingreso exitoso/fallido, cierre, rotación y reutilización de refresh revocado con correlación por sesión. La consola global filtra por módulo, tipo, usuario y fechas, requiere ADMIN y deja traza de consulta. La revocación administrativa incrementa `auth_version`, revoca refresh tokens activos y registra la acción con actor y usuario afectado en `Actividad`.
- **Retención e integridad:** `ops_retencion` aplica 12 meses a `actividad`; el trigger impide actualizar o borrar desde la aplicación y solo permite purga de retención bajo la función/rol controlado. No se exige evidencia criptográfica contra el propietario de la base de datos.
- **Validación:** Revisión estática y ejecución de 16 pruebas focalizadas (16 aprobadas, 0 fallidas; un warning no bloqueante de Starlette/httpx). El alcance incluyó login y minimización, fallos de credenciales, rotación y logout, redacción y traza de consulta, retención, append-only, rechazo de consulta de auditoría para usuarios no ADMIN, invalidación de sesión/refresh por revocación y auditoría de la acción. El comando y el alcance están registrados en `VALIDACION_ACTUAL.md`. La aprobación legal/contractual de DEC-08 no se valida con estas pruebas.
- **Criterio de aceptación:** registrar ingreso exitoso, fallo de autenticación sin revelar existencia de cuenta al solicitante, cierre, reutilización y revocación con resultado; correlacionar eventos de sesión y no almacenar tokens ni contraseñas. Restringir la consulta global a ADMIN y auditarla. Aplicar retención de 12 meses y proteger los eventos contra modificación/borrado ordinarios; permitir únicamente la purga de retención controlada. Para revocación administrativa, basta un evento por acción que identifique actor y usuario afectado, junto con invalidación de sesiones/tokens. La aprobación de producción y el tratamiento de históricos siguen en RNF-PRV-01/DEC-08.


**RF-AUD-03 — Acceso sensible y exportaciones**

- **Estado técnico:** IV (100 % para el alcance funcional local validado).
- **Prioridad:** P0.
- **Avance estimado:** 100 % para el alcance funcional local.
- **Fundamento del avance:** criterios de exportación, acceso sensible, auditoría, denegación y limpieza verificados; pruebas sintéticas de 60 MiB y 10.000 filas aprobadas. No equivale a certificación de producción.
- **Comportamiento esperado:** Controlar acceso sensible y exportación de datos de negocio de una empresa, contrato, persona o equipo, incluyendo los archivos documentales asociados cuando formen parte de la exportación solicitada. Cumplir autorización y alcance en servidor y registrar la operación.
- **Estado actual:** `/api/v1/admin/exports/data` genera ZIP con CSV por categoría y documentos bajo `archivos/<tipo>/<id>/`, valida empresa y recurso, exige motivo y aplica los filtros de alcance a filas y actividad relacionada. Las lecturas permitidas/denegadas de metadatos documentales y la emisión de URL se auditan. La exportación administrativa de respaldos DEC-14 se mantiene separada y excluye documentos. La respuesta HTTP completa es evidencia del servidor, no de que el archivo se haya guardado en el dispositivo; la emisión de una URL SAS tampoco prueba su descarga.
- **Pendientes / mejoras:** validar capacidad y política de retención en el entorno de producción antes de usar datos reales, conforme DEC-08 y DEC-01. El fallback de navegador sin File System Access API usa Blob y puede mantener el ZIP completo en memoria. Mantener diferenciadas la generación, finalización de respuesta y transferencia verificable cuando exista evidencia confiable; una respuesta HTTP completada no demuestra que el usuario guardó el archivo.
- **Validación:** IV/100% para la funcionalidad local probada. Evidencia y límites en `VALIDACION_ACTUAL.md`; la suite backend general tiene tres fallos independientes de RF-AUD-03, documentados bajo RNF-VAL-01.
- **Criterio de aceptación:** autorización y pertenencia se validan antes de generar exportación y para cada registro/archivo incluido; toda exportación exige motivo. El ZIP contiene un CSV por tipo de entidad bajo `/datos`, con IDs/relaciones y rutas documentales; los archivos se organizan bajo `/archivos/<tipo>/<id>/` con nombre original saneado, sin duplicar físicamente el mismo archivo. No incluye contraseñas, tokens, secretos ni credenciales. No hay topes funcionales de filas ni tamaño: se intenta incluir todo el alcance autorizado. Si falla la generación, cancelar la exportación completa, borrar el paquete incompleto e informar el error; no reintentar automáticamente y permitir un nuevo intento iniciado por el actor. La descarga es inmediata; no conservar el ZIP después de transferencia completada. Una solicitud denegada no entrega URL, archivo ni datos parciales. Auditar actor, momento, alcance/categorías, motivo y resultados de solicitud/generación/transferencia. Diferenciar generación de transferencia efectiva y usar evidencia confiable del almacenamiento cuando esté disponible. Probar fallos, limpieza, denegación cruzada y ausencia de datos fuera de alcance; evaluar viabilidad para volúmenes grandes.


### 5.8 Seguridad y aislamiento funcional

**RF-SEG-01 — Aislamiento por empresa/contrato**

- **Estado técnico:** IV.
- **Prioridad:** P0.
- **Avance estimado:** 100 % para el alcance acordado.
- **Fundamento del avance:** DEC-10 acuerda que el aislamiento contractual se cumple
  en la API y que RLS de empresa más credenciales PostgreSQL de mínimo privilegio
  forman la defensa por motor. No se adopta RLS contractual independiente.
  Los filtros entre contratos, el alcance de `contract_admin`, RLS empresarial,
  denegaciones cruzadas, archivos y exportaciones están cubiertos por pruebas
  focalizadas y por validación de roles PostgreSQL.
- **Comportamiento esperado:** Aislamiento por empresa/contrato. Cumplir las condiciones detalladas en el criterio de aceptación.
- **Estado actual:** filtros de aplicación, dependencias y políticas RLS empresarial
  están implementados. `contract_admin` queda limitado a su contrato mediante
  `require_contrato()` y `contrato_scope()`; los contratos ajenos devuelven 404.
  Las pruebas cubren empresas cruzadas, contratos dentro de una empresa,
  personal, documentos, archivos, exportaciones y roles PostgreSQL inseguros.
- **Pendientes / mejoras:** mantener regresiones ante nuevos endpoints o recursos;
  no queda pendiente una defensa RLS contractual independiente según DEC-10.
- **Validación:** Suite backend completa en PostgreSQL temporal; suites focalizadas
  de tenants, esquema, runtime role y exportaciones. RNF-SEG-01 conserva la
  validación separada del entorno destino. El Compose local conserva superusuario
  solo para desarrollo y no sustituye la evidencia de producción.
- **Criterio de aceptación:** con empresas A/B y dos contratos de A, probar listado, detalle, modificación, borrado, archivos y exportación; actor de B no accede a A y administrador de un contrato no accede al otro. La API autoriza cada operación en servidor y aplicación/worker conectan con credenciales de mínimo privilegio, sin superusuario ni BYPASSRLS. Pruebas usan credenciales equivalentes a despliegue. Si se adopta RLS contractual, comprobar también mediante SQL directo con el rol de aplicación que A1 no puede leer ni modificar A2, incluso sin filtros explícitos de API, así como aislamiento entre transacciones/conexiones reutilizadas y el alcance de workers, ADMIN y agregados.
- **Nota:** para recursos ajenos se mantiene la respuesta de no existencia donde el contrato actual lo establece; no filtrar metadatos en mensajes de error.


**RF-SEG-02 — Mínimo privilegio y acceso excepcional ADMIN**

- **Estado técnico:** PAR.
- **Prioridad:** P0.
- **Avance estimado:** 95 %.
- **Fundamento del avance:** Concesiones persistentes con motivo, duración, titular, alcance y revocación integradas en los flujos API sensibles cubiertos, con botón de autoconcesión ADMIN en la vista de empresas; el usuario confirmó el funcionamiento de la concesión desde la vista de empresa y revisó personal/documentos. También confirmó las exportaciones global y por empresa auditadas. Sigue pendiente completar el inventario de otras lecturas sensibles y validar el despliegue.
- **Comportamiento esperado:** ADMIN opera con permisos por capacidad y alcance; el acceso sensible excepcional requiere autorización y motivo, sin que seleccionar una empresa conceda por sí mismo acceso ilimitado.
- **Estado actual:** las concesiones ADMIN ordinarias son persistentes, limitadas a 24 horas y auditadas al crearse, usarse y revocarse. Lecturas de personal, documentos y expedientes, búsqueda y exportaciones cubiertas aplican autorización de servidor por titular, categoría y alcance. La vista de empresas crea concesiones de personal y documentos por una hora para el ADMIN actual, envía los encabezados solo en lecturas del contexto elegido y ofrece revocar al volver a la consola; el usuario confirmó que funciona y revisó personal y documentos de empresa. El ZIP de respaldos usa un tipo separado `exportacion`, limitado al ADMIN actual, con motivo y vigencia de una hora; puede ser global o limitarse a una empresa y la interfaz solicita su revocación después de descargar. El usuario confirmó ambos alcances y su auditoría. Esta autoconcesión no sustituye ni amplía las concesiones ordinarias de lectura. El listado administrativo independiente de usuarios continúa bajo RF-USU.
- **Pendientes / mejoras:** Completar el inventario de otras lecturas sensibles no enumeradas y validar las credenciales y permisos del despliegue real.
- **Validación:** la regresión previa de `test_documentos.py`, `test_admin_busqueda.py`, `test_admin_backups.py` y `test_privacidad.py` registró **88 aprobadas, 0 fallidas**. La actualización del ZIP pasó `test_admin_backups.py` (**20 aprobadas**) y la regresión combinada de respaldos, búsqueda y privacidad (**59/59**); `npm run build` pasó. El usuario confirmó manualmente la vista de empresa con lectura de personal/documentos y exportaciones global/empresa, incluida su auditoría. PostgreSQL temporal ejecutó la API con `acredittia_app`; credenciales y permisos del despliegue real siguen pendientes. Hubo un warning no bloqueante de Starlette/httpx.
- **Criterio de aceptación:** acceso sensible exige permiso específico, motivo y alcance temporal/recurso según DEC-01; toda concesión y utilización se audita; la autorización se verifica en servidor; el dashboard no necesita descargar documentos personales.


**RF-SEG-03 — Exposición temporal de demo de desarrollo**

- **Estado técnico:** PAR; alcance limitado a desarrollo con ngrok.
- **Prioridad:** P0.
- **Avance estimado:** 100 % dentro del alcance temporal de desarrollo acordado.
- **Fundamento del avance:** Compose conserva datos demo sintéticos, `APP_ENV=development` y `JWT_SECRET` requerido; ngrok publica el frontend. La autenticación propia de Acredittia protege las rutas de la aplicación. No incluye preparación productiva.
- **Comportamiento esperado:** Exponer temporalmente el frontend de desarrollo a través de ngrok con datos exclusivamente sintéticos. Cualquier persona que conozca la URL puede llegar al login; las rutas protegidas de API deben denegar solicitudes sin sesión. No es una aprobación de producción ni una afirmación de que la URL sea privada.
- **Estado actual:** `SEED_DEMO_ENABLED=true` es intencional y las semillas contienen cuentas demo conocidas. API, web y panel de inspección local se enlazan a localhost; ngrok publica `web:3000`. El usuario confirmó el 25-11 que el túnel ya funciona. La evidencia manual del 20-11 registró carga de `/login` y rechazo anónimo de una ruta protegida de API.
- **Pendientes / mejoras:** Ninguno dentro de este alcance temporal. Mantener solo datos sintéticos, no difundir la URL y detener el túnel al concluir la demo. Roles productivos, correo corporativo, secretos gestionados y despliegue productivo quedan fuera y siguen sujetos al NO-GO general.
- **Validación:** `docker compose -f docker-compose.yml -f docker-compose.ngrok.yml config --quiet` pasó con valores ficticios. El usuario confirmó el funcionamiento actual del túnel; el smoke test manual del 20-11 verificó `/login` y el rechazo de API anónima. No se ejecutó la suite de pruebas ni se usaron secretos del `.env`.
- **Criterio de aceptación:** El túnel expone únicamente el frontend; el login de Acredittia se carga; una ruta protegida de API rechaza acceso anónimo; Compose no publica PostgreSQL ni la API al exterior; solo se usan datos sintéticos. La exposición pública temporal está aceptada para desarrollo, no para producción.

- **Evidencia PT-03-01:** pruebas de configuración inválida, arranque sin semillas, guardas de siembra y respuesta de recuperación opaca en `test_config_seguridad.py`; regresión de autenticación/aislamiento en EV-01, 30-09-2026. Es validación aislada, no prueba de despliegue público.

## 6. Portal de empresa: inventario inicial de requisitos

Esta sección requiere profundización posterior. Las fuentes principales son EV-08, routers de empresa y suites existentes. Todos los flujos heredan RF-SEG-01; ADMIN excepcional requiere RF-SEG-02. Los criterios siguientes son mínimos de trabajo, no una afirmación de cumplimiento completo.

**RF-CLI-01 — Registro, login, recuperación y perfil**

- **Estado técnico:** IV (100%) en el alcance funcional local/ngrok acordado (29-11-2026).
- **Prioridad:** P1.
- **Avance estimado:** 100%.
- **Fundamento del avance:** Registro, login, recuperación y perfil están implementados. El cambio de correo requiere contraseña actual y confirmación de un enlace de un solo uso, con token hasheado y vencimiento; si SMTP no está disponible, el correo vigente no se modifica. La recuperación desde login usa token hasheado de un solo uso y revoca refresh tokens al cambiar la clave. Las pruebas focalizadas existentes y la confirmación manual reportada del flujo local de recuperación sustentan el cierre; no se exige reenviar correos ni repetir la suite completa para este alcance.
- **Comportamiento esperado:** Registro sujeto a aprobación, login de cuentas aprobadas/activas, recuperación de contraseña, gestión de perfil y cambio seguro del correo de acceso.
- **Estado actual:** Registro, login, recuperación y perfil; el cambio de nombre continúa sin contraseña. Para cambiar correo se valida contraseña actual y se requiere confirmar un enlace enviado por SMTP; si el envío no está disponible, el correo vigente no se modifica. El token de cambio de correo es de un solo uso, hasheado y expira a las 24 horas. Desde el login, `/auth/password/forgot` responde sin revelar si el email existe; el enlace `/reset` permite cambiar la contraseña. El token expira a los 60 minutos por defecto y al consumirlo se revocan las sesiones anteriores.
- **Pendientes / mejoras:** Ninguno dentro del alcance funcional local/ngrok acordado. La configuración de remitente corporativo, URL HTTPS pública y comprobación de entregabilidad productiva quedan como preparación de despliegue.
- **Validación:** Las pruebas focalizadas documentadas incluyen 11 aprobadas para `forgot`/`reset`, 56 aprobadas para autenticación/esquema relacionadas con el cambio seguro de correo y un build frontend aprobado. El usuario confirmó el funcionamiento local de autenticación y recuperación mediante ngrok. Las pruebas de SMTP usan dobles donde se indica; no se afirma entrega real de recuperación o cambio de correo en producción. La ejecución filtrada adicional del 29-11 no concluyó y no se contabiliza como evidencia.
- **Criterio de aceptación:** El registro queda pendiente hasta aprobación; credenciales inválidas y cuentas no activas se rechazan; la recuperación responde sin revelar si existe la cuenta, usa un token de un solo uso y revoca las sesiones previstas al cambiar la clave; el perfil permite actualizar nombre y contraseña según las validaciones vigentes; el cambio de correo exige contraseña actual y confirmación de la nueva dirección. Estos criterios se validan en el entorno funcional local/ngrok acordado. SMTP productivo, remitente corporativo, URL HTTPS definitiva y reputación/entregabilidad no forman parte del cierre funcional.

**RF-CLI-02 — Contratos y requisitos**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 90 % (propuesta inicial).
- **Fundamento del avance:** Contratos y requisitos; routers `contratos.py`, `contrato_requisitos.py`, `test_contratos.py`. Validar alta/edición visual, fechas inválidas y reglas del checklist.
- **Comportamiento esperado:** Gestionar contratos y sus requisitos sin perder trabajadores, equipos, documentos ni historial relacionado. La eliminación física no forma parte del flujo ordinario: se puede desactivar temporalmente o finalizar un contrato, consultarlo en una sección histórica de solo lectura y restaurarlo a operativo.
- **Estado actual:** Contratos y requisitos; routers `contratos.py`, `contrato_requisitos.py`, `test_contratos.py`. La revisión documental identifica un borrado físico de contrato cuya semántica de auditoría actual se registra como actualización.
- **Pendientes / mejoras:** Reemplazar la acción normal de eliminación física por desactivación temporal/finalización; implementar listado histórico de solo lectura y restauración que preserve datos, relaciones e historial. Aplicar exclusión del histórico en totales y alertas operacionales y pausar alertas/notificaciones hasta restauración explícita. Las fechas originales siguen corriendo; al restaurar, recalcular el estado vigente y emitir solo las alertas/notificaciones aún aplicables, sin reproducir individualmente avisos atrasados. `company` puede gestionar sus contratos y ADMIN actuar globalmente; `contract_admin` solo consulta el histórico dentro de su alcance. Exigir motivo en cada desactivación, finalización y restauración; validar alta/edición visual, fechas inválidas y reglas del checklist.
- **Validación:** Parcial: revisión e inventario de la línea base; falta acreditar el flujo completo con los criterios indicados.
- **Criterio de aceptación:** operaciones de creación/edición respetan pertenencia y alcance, fechas válidas y reglas de checklist; comprobar recorrido visual de alta/edición y datos inválidos. Desactivar/finalizar no elimina físicamente ni desvincula registros relacionados; el contrato histórico es de solo lectura, se excluye de totales/alertas operacionales y no genera alertas/notificaciones nuevas. Las fechas no se desplazan; al restaurar se recalcula el estado actual y solo se emiten avisos aún vigentes, sin reproducir una cola de notificaciones omitidas. `company` solo gestiona sus contratos, ADMIN puede hacerlo globalmente y `contract_admin` tiene consulta de solo lectura dentro de su alcance. Cada transición exige motivo y audita actor, fecha, motivo y estado anterior/nuevo. Probar que usuarios sin alcance no pueden cambiar el estado ni acceder a la ficha.

**RF-CLI-03 — Personal/equipos y expedientes**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 90 % (propuesta inicial).
- **Fundamento del avance:** Personal/equipos y expedientes; `sujetos.py`, `test_sujetos.py`. Validar formularios, tipos y aislamiento de personal y equipos en interfaz.
- **Comportamiento esperado:** Personal/equipos y expedientes.
- **Estado actual:** Personal/equipos y expedientes; `sujetos.py`, `test_sujetos.py`.
- **Pendientes / mejoras:** Validar formularios, tipos y aislamiento de personal y equipos en interfaz.
- **Validación:** Parcial: revisión e inventario de la línea base; falta acreditar el flujo completo con los criterios indicados.
- **Criterio de aceptación:** Tipos y validaciones correctos, detalle del sujeto elegido, mutaciones aisladas; no mezclar trabajador con equipo; cubrir interfaz además de API.

**RF-CLI-04 — Carga documental y revisión IA**

- **Estado técnico:** IV dentro del alcance local con revisión simulada aceptado por el usuario.
- **Prioridad:** P1.
- **Avance estimado:** 100 % dentro del alcance local con revisión simulada aceptado el 28-11-2026.
- **Fundamento del avance:** La API genera la ruta y URL firmada de carga; el cliente sube directamente al almacenamiento y confirma el archivo. Se limitan los tipos a PDF/JPG/JPEG/PNG y el tamaño a 20 MB; al confirmar se verifica el tenant, existencia y tamaño almacenado. La descarga usa URL firmada temporal, exige motivo y registra auditoría. La revisión se procesa en segundo plano, expone estado/hallazgos y aplica el resultado al documento, con alertas ante errores. `IA_BACKEND=simulada` es la configuración local acordada; la sonda de Sistemas informa ese modo. El simulador produce resultados demostrativos y no analiza realmente la validez del documento.
- **Comportamiento esperado:** En el alcance acordado, cargar y descargar documentos de forma controlada y presentar el resultado de una revisión IA simulada. La simulación no se presenta como certificación documental ni como resultado de un proveedor externo.
- **Estado actual:** Flujo local operativo mediante URL firmada y almacenamiento configurado; revisión asíncrona mediante `SimulatedReviewer`, con polling de estado, hallazgos, cambio de estado documental y alertas. La configuración de Compose usa `IA_BACKEND=simulada`. Existe un adaptador Claude, pero no forma parte del alcance ni su presencia acredita una integración real validada.
- **Pendientes / mejoras:** Ninguno dentro del alcance local simulado aceptado. Integración real con proveedor, validación de precisión, configuración productiva de credenciales y aceptación del almacenamiento de producción quedan fuera de esta ficha y requieren alcance/evidencia propios antes de habilitarlos.
- **Validación:** La ejecución documentada de `tests/test_admin_exports.py` y `tests/test_documentos.py` pasó 46/46 el 18-11-2026, con un warning no bloqueante de Starlette/httpx. La revisión del alcance y el usuario confirmaron el 28-11-2026 que el comportamiento simulado actual es aceptable. Esta aceptación no representa una nueva ejecución de pruebas ni validación de IA real; el detalle está en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).
- **Criterio de aceptación:** La carga y confirmación rechazan extensión no permitida, archivo vacío/sobre el límite, blob inexistente y blob de otro tenant; el tamaño se verifica desde el almacenamiento. La descarga requiere motivo y URL firmada temporal. La revisión simulada termina en estado consultable, registra hallazgos y aplica el estado/alerta correspondiente. El modo simulado se identifica en la sonda de Sistemas y se entiende como demostración; el usuario acepta la presentación actual del resultado en el expediente. No se exige integrar ni validar un proveedor IA real, ni certificar el contenido del documento o el despliegue productivo.

**RF-CLI-05 — Alertas y dashboard de empresa**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 85 % (propuesta inicial).
- **Fundamento del avance:** Alertas y dashboard de empresa; `alertas.py`, `dashboard.py`, `test_operacion.py`. Contrastar KPI, filtros y transiciones con datos de empresa y contrato.
- **Comportamiento esperado:** Alertas y dashboard de empresa.
- **Estado actual:** Alertas y dashboard de empresa; `alertas.py`, `dashboard.py`, `test_operacion.py`.
- **Pendientes / mejoras:** Contrastar KPI, filtros y transiciones con datos de empresa y contrato.
- **Validación:** Parcial: revisión e inventario de la línea base; falta acreditar el flujo completo con los criterios indicados.
- **Criterio de aceptación:** KPI coincide con datos del actor; filtros y transiciones de alertas correctos; administrador de contrato no recibe agregados ajenos.

**RF-CLI-06 — Calendario mensual y eventos manuales**

- **Estado técnico:** ISV.
- **Prioridad:** P2.
- **Avance estimado:** 80 % (propuesta inicial).
- **Fundamento del avance:** Calendario mensual y eventos manuales; `calendario.py`, página `/calendario`. Verificar zona horaria, permisos y vencimientos proyectados.
- **Comportamiento esperado:** Calendario mensual y eventos manuales.
- **Estado actual:** Calendario mensual y eventos manuales; `calendario.py`, página `/calendario`.
- **Pendientes / mejoras:** Verificar zona horaria, permisos y vencimientos proyectados.
- **Validación:** Parcial: revisión e inventario de la línea base; falta acreditar el flujo completo con los criterios indicados.
- **Criterio de aceptación:** Alta/edición/borrado de eventos propios, filtro de fechas/categorías; vencimientos proyectados no se modifican como eventos manuales; comprobar zona horaria y alcance de contrato.

**RF-CLI-07 — Reportes/exportación**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 93 % (reevaluado el 03-11-2026).
- **Fundamento del avance:** API, cliente frontend y página `/reportes`; `reportes.py`, `test_reportes.py`. La interfaz integra generación, historial, descarga y programación; completar el recorrido de generación, fallos y descarga por actor.
- **Comportamiento esperado:** Reportes/exportación.
- **Estado actual:** La página `/reportes` ofrece los seis tipos de informe —incluida la matriz de cumplimiento— en PDF y CSV. Incluye filtro de contrato/período, historial paginado con estados, descarga de resultados listos y alta/edición/pausa/activación/eliminación de programaciones. Los PDF incluyen marca, metadatos, recuento, tabla multipágina con encabezados repetidos y pie con número de página. El build frontend pasó el 14-10-2026; no se realizó recorrido de navegador ni validación contra una API activa. CSV se serializa como formato lógico CSV y se persiste usando el enum histórico `excel` con un parámetro de formato.
- **Pendientes / mejoras:** Validar generación, fallos, permisos y descarga por actor; probar programaciones y exportaciones en entorno con API, worker y almacenamiento configurados; comprobar PDF y CSV con datos reales de prueba y volúmenes que produzcan varias páginas.
- **Validación:** Parcial. Build frontend aprobado y pruebas focalizadas de reportes aprobadas dentro de las 124 pruebas del 03-11-2026; además se verificó el despacho distribuido de reportes programados. No se completó el recorrido de navegador ni toda la matriz de fallos, formatos, permisos y volumen; no se acredita el flujo integral.
- **Criterio de aceptación:** Job finaliza o informa fallo, formato y filtros correctos, descarga autorizada/temporal; administrador de contrato no obtiene reporte global de empresa.

**RF-CLI-08 — Perfil y usuarios de empresa**

- **Estado técnico:** IV en alcance funcional reducido.
- **Prioridad:** P1.
- **Avance estimado:** 100 % en el alcance funcional reducido acordado por el usuario (28-11-2026).
- **Fundamento del avance:** `/perfil` permite gestionar el perfil personal; `/gestion-cuentas` lista, busca y pagina cuentas de la empresa, invita cuentas nuevas con rol/alcance y permite administrar permisos, invitaciones pendientes y estado. El backend emite activación de un solo uso, conserva solo el hash, envía el enlace por SMTP cuando está configurado y permite crear contraseña en `/reset`. `/contratos` permite asignar responsables dentro del tenant. Se conserva al menos una cuenta `company` activa y los endpoints aplican aislamiento de empresa/contrato. El perfil maestro de empresa y los campos de registro inicial no se amplían en esta ficha.
- **Comportamiento esperado:** Perfil y usuarios de empresa.
- **Estado actual:** `/contratos` incluye el panel `Responsables de contrato`, visible a cuentas `company` y ADMIN con `X-Company-Id` durante «Ver como empresa». Consulta contratos y usuarios del tenant; permite asignar cuentas `company` o reasignar `contract_admin` entre contratos, con confirmación doble al reducir el alcance. El API conserva `ULTIMO_ADMINISTRADOR` para que no se pierda el último usuario `company` activo. `/perfil` permite administrar el perfil personal; en «Ver como empresa», ADMIN puede editar nombre/correo de la empresa, con RUT y estado de solo lectura. `/gestion-cuentas` lista, pagina y administra usuarios del tenant, permite invitar cuentas nuevas como `company` o `contract_admin`, cambiar accesos y revocar/reactivar. El backend guarda solo el hash del token de activación, envía el enlace por SMTP cuando está configurado y `/reset` permite crear la contraseña. El usuario confirmó que el correo llegó a Spam, activó la cuenta e inició sesión; el flujo funcional queda aprobado al 100% en el alcance reducido.
- **Pendientes / mejoras:** Ninguno dentro de este alcance funcional. La configuración de remitente corporativo y URL HTTPS, la prueba desde otro dispositivo y la entrega productiva del correo son requisitos de despliegue. La recuperación de contraseña corresponde a RF-CLI-01 y el historial de autenticación a RF-AUD-02. No se incluye la solicitud de transferencia entre empresas iniciada por `company`/`contract_admin`, que no fue aprobada; la transferencia directa ADMIN se define en DEC-13 y RF-USU-01.
- **Validación:** La validación focalizada del 18-11-2026 pasó 5 pruebas de invitación, eliminación/cancelación y roles; `npm run build` pasó. El usuario confirmó que el correo real llegó a Spam, abrió el enlace, activó la cuenta e inició sesión. La suite y el build acreditan el flujo funcional local; no son aceptación del despliegue productivo. Detalle y límites en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).
- **Criterio de aceptación:** el usuario gestiona su perfil personal; una cuenta `company` lista, busca y administra usuarios de su empresa, invita por nombre/correo y asigna `company` o `contract_admin` con contrato perteneciente al tenant; la activación es de un solo uso y permite crear contraseña; los cambios relevantes registran actor/fecha/acción; se puede desactivar/reactivar sin perder al último `company` activo; una empresa no consulta ni modifica cuentas ajenas y `contract_admin` queda limitado a su contrato. No incluye invitación global ADMIN, membresía multiempresa, transferencia iniciada por un usuario, recuperación productiva ni configuración de dominio/remitente de producción.

**RF-CLI-09 — Integraciones, credenciales y notificaciones**

- **Estado técnico:** IV en el alcance reducido acordado.
- **Prioridad:** P2.
- **Avance estimado:** 100 % del alcance reducido acordado el 19-11-2026.
- **Fundamento del avance:** La API crea, rota y elimina credenciales mediante `SecretWriter`, conserva en PostgreSQL solo la referencia lógica y no devuelve el secreto. Producción ahora exige `JWE_BACKEND=keyvault` y `AZURE_KEYVAULT_URL`; el usuario confirmó Key Vault y los permisos de la identidad de API en el entorno destino. El SMTP implementa los correos transaccionales de autenticación y activación; sus flujos tienen pruebas con dobles y validación local reportada.
- **Comportamiento esperado:** Gestionar credenciales de integraciones fuera de PostgreSQL y entregar correos transaccionales de acceso/activación, sin exponer secretos en respuestas ni registros.
- **Estado actual:** El backend local de secretos guarda un archivo sin cifrar y solo se permite fuera de producción. En producción, Key Vault es obligatorio. La API responde `CONECTOR_NO_DISPONIBLE` para sincronizaciones aún no implementadas y no las anuncia como disponibles. El webhook de WhatsApp entrante solo registra metadatos de eventos firmados; no envía mensajes.
- **Pendientes / mejoras:** Fuera del alcance aceptado, para una fase futura: protocolos reales SIGA, WorkMate, MetaContratas, Webcontrol y Google Drive; WhatsApp saliente; notificaciones por evento; y reintentos/idempotencia asociados a esos conectores. No atribuirles estado productivo por las integraciones sintéticas de seeds.
- **Validación:** `test_config_seguridad.py`, `test_integraciones.py` y `test_auth.py`: **70 aprobadas, 0 fallidas, 1 warning** no bloqueante de Starlette/httpx. El usuario confirmó el backend Key Vault y sus permisos para la API en producción; esta validación no ejecuta sincronizaciones reales con proveedores externos.
- **Criterio de aceptación:** Crear, rotar y eliminar un secreto mediante el backend configurado; guardar en la base solo su referencia; no incluir valores secretos en respuestas; conservar la integración si falla el borrado del secreto; impedir que producción arranque con el backend local o sin URL de Key Vault; enviar correos transaccionales configurados y controlar sus fallos. Los protocolos externos y notificaciones salientes por evento quedan expresamente diferidos y no forman parte del 100 % de este alcance.

## 7. Requisitos no funcionales

**RNF-SEG-01 — Seguridad de infraestructura**

**Entrega PT-03-02 (30-09-2026):** API y Celery registran una guarda en las conexiones nuevas en producción. Rechaza superusuario, BYPASSRLS, CREATEDB, CREATEROLE y propiedad de tablas de public, incluidas membresías. La espera de BD propaga el rechazo sin reintentar como si fuera indisponibilidad. El comando de migración no instala esta guarda. No sustituye comprobaciones de políticas RLS ni aprovisiona identidades; el Compose sigue usando superusuario en desarrollo.

- **Estado técnico:** IV.
- **Prioridad:** P0.
- **Avance estimado:** 100 % en el entorno destino validado por el usuario.
- **Fundamento del avance:** El usuario confirmó separación y validación de los roles de migración/API/worker, denegaciones entre empresas/contratos, gestión externa de secretos y cumplimiento de la condición de DEC-10 para RLS contractual. La guarda de roles y sus pruebas automatizadas complementan esa validación. El Compose de desarrollo conserva un rol elevado y no acredita el entorno destino.
- **Comportamiento esperado:** Separar migración, API y worker; aplicar eficazmente las políticas RLS definidas para el alcance vigente; mantener secretos fuera de código/configuración pública y credenciales de mínimo privilegio. El aislamiento contractual adicional mediante RLS sigue la condición acordada en DEC-10.
- **Estado actual:** En el entorno destino validado, los roles están separados y sin privilegios elevados en runtime; RLS está activo y fue comprobado con los roles de API/worker; las denegaciones entre empresas/contratos y los secretos externos a código/configuración pública fueron confirmados por el usuario. La condición de DEC-10 sobre RLS contractual también fue confirmada. Compose local de desarrollo conserva un rol elevado.
- **Pendientes / mejoras:** Ninguno para RNF-SEG-01 en el entorno destino validado. La revisión de otros controles de RF-SEG-01/02/03 y la configuración local de desarrollo mantienen sus propios estados.
- **Validación:** `test_db_runtime_role.py`, `test_config_seguridad.py`, `test_tenants.py` y `test_esquema.py`: **76 aprobadas, 0 fallidas** en PostgreSQL efímero, con un warning no bloqueante de Starlette/httpx. El usuario confirmó roles, RLS efectivo, denegaciones y secretos en el entorno destino. Si se adoptó RLS contractual, confirmó que pasaron las pruebas SQL directas requeridas.
- **Criterio de aceptación:** Separar migración, API y worker; políticas RLS vigentes efectivas; secretos externos a código/configuración pública; credenciales de mínimo privilegio. Validar con roles reales y pruebas negativas de consulta directa. La autorización de contrato en API es obligatoria; si se adopta RLS contractual conforme a DEC-10, validar además su contexto seguro con pruebas directas y flujos de worker/ADMIN/agregados.

**RNF-PRV-01 — Privacidad**

- **Estado técnico:** PAR.
- **Prioridad:** P0.
- **Avance estimado:** 80 % (reevaluado el 09-11-2026; no equivale a aceptación).
- **Fundamento del avance:** La redacción abarca persistencia, respuestas y exportaciones ADMIN; las lecturas de auditoría quedan registradas y las exportaciones exigen motivo. La base consultada reporta esquema 16 y fecha efectiva 2026-11-09 00:00:00 UTC−03. El usuario verificó el registro activo del job y reportó una ejecución manual `ok` el 10-11-2026 a las 00:18:52, sin filas podadas. Siguen pendientes la evidencia de retención de Log Analytics, la revisión histórica documentada y la aprobación de aplicabilidad por producción.
- **Comportamiento esperado:** Minimizar datos personales en respuesta y logs; redactar secretos; definir retención y acceso a auditoría.
- **Estado actual:** Los controles de aplicación están implementados. En la base consultada, `max(app_schema_migrations.version)=16` y la política tiene fecha efectiva `2026-11-09 03:00:00+00` (medianoche local UTC−03). El usuario confirmó en PostgreSQL el job activo y aportó el resultado de una ejecución manual exitosa en entorno local el 10-11-2026 a las 00:18:52: 0 filas podadas en todas las categorías y 0 ejecuciones marcadas timeout. La corrida acredita ejecución sin error, no que la retención de cada fuente esté configurada o que hubiera datos elegibles para purga. Se encontraron registros auditables anteriores al 09-11-2026; no se verificó la configuración de 90 días de Log Analytics ni se documentó el tratamiento histórico completo.
- **Pendientes / mejoras:** Verificar y documentar la retención configurada en Log Analytics, completar el inventario/revisión de históricos y obtener aprobación del responsable de producción para la aplicabilidad de DEC-08. La ejecución manual reportada no sustituye esas evidencias.
- **Validación:** `tests/test_privacidad.py`, `tests/test_esquema.py`, `tests/test_admin_backups.py` y `tests/test_admin_identidad.py`: 38 aprobadas. `npm run build` finalizó correctamente. Se verifican redacción en salida/exportación, traza de consultas de auditoría, motivo de exportación y poda controlada. Además, el usuario reporta una ejecución manual real del job con resultado `ok` y 0 filas podadas el 10-11-2026 a las 00:18:52. Faltan evidencia de configuración de Log Analytics y revisión histórica documentada.
- **Criterio de aceptación:** CA-01: vistas y exportaciones exponen solo los datos necesarios según rol. CA-02: textos de prueba con email/RUT/secretos no revelan esos valores. CA-03: solo ADMIN autorizado consulta auditoría y cada consulta queda auditada. CA-04: se aplican los plazos DEC-08 y los históricos se revisan documentando su tratamiento e integridad. CA-05: responsable de producto/cliente confirma la política para el entorno antes de usar datos reales. CA-01 a CA-03 tienen evidencia técnica focalizada. CA-04 tiene evidencia de una ejecución local `ok` del job, pero requiere comprobar configuración/efecto de retención de cada fuente y documentar la revisión histórica. CA-05 sigue pendiente de aprobación por producción. Esta aceptación no presume ni certifica una obligación legal específica.

**RNF-REP-01 — Reproducibilidad**

- **Estado técnico:** IV.
- **Prioridad:** P1.
- **Avance estimado:** 100 % para el alcance de dependencias de aplicación (reevaluado el 19-11-2026).
- **Fundamento del avance:** Las dependencias runtime y de pruebas de Python están bloqueadas por versión y hash; Docker las instala con verificación de hashes. Frontend instala desde `package-lock.json` con `npm ci`. Los dos builds Docker y el build local del frontend pasaron.
- **Comportamiento esperado:** Construcciones reproducibles y control de dependencias.
- **Estado actual:** `requirements.in` y `requirements-test.in` mantienen rangos fuente; sus locks incluyen versiones exactas y hashes. `package-lock.json` se copia en la imagen frontend y se instala con `npm ci`. Se conservaron las etiquetas acordadas de las imágenes base.
- **Pendientes / mejoras:** Sin pendientes dentro del alcance acordado. La fijación por digest de imágenes, el bloqueo de paquetes APT y la auditoría/corrección de vulnerabilidades se gestionan por separado y no forman parte de este cierre.
- **Validación:** `pip install --dry-run --require-hashes` validó ambos locks; la imagen backend instaló el lock runtime con `--require-hashes`; la suite backend ejecutada en entorno virtual pasó **532/532**. `npm ci`, `npm run build` y la construcción de la imagen frontend pasaron.
- **Criterio de aceptación:** CA-01: locks runtime y de pruebas Python fijan versiones y hashes, se instalan con `--require-hashes` y se generan desde `BASE/app/backend/requirements.in` y `requirements-test.in`. CA-02: la imagen frontend instala desde `package-lock.json` mediante `npm ci`. CA-03: build frontend, build de imagen frontend y build de imagen backend terminan correctamente. CA-04: no se exige fijar imágenes base por digest, paquetes APT ni completar auditoría de vulnerabilidades en este requisito. CA-01 a CA-04 están verificados para el alcance acordado.

**RNF-VAL-01 — Validación repetible**

- **Estado técnico:** PAR.
- **Prioridad:** P1.
- **Avance estimado:** 80 % (reevaluado el 03-11-2026).
- **Fundamento del avance:** la suite completa del 29-11 pasó **565/565** tras corregir las 20 fallas iniciales y validar primero ese grupo focalizadamente. Se mantiene la estimación del 80%: el fixture sustituye `citext` y neutraliza `pg_trgm`, y todavía falta conservar evidencia reproducible del entorno de entrega y fortalecer la aceptación operativa.
- **Comportamiento esperado:** Suite actualizada, aislada y repetible; no debilitar aserciones para ocultar defectos.
- **Estado actual:** el 29-11-2026, después de las correcciones de migraciones, restauración de respaldos y datos demo, `python -m pytest -q` pasó **565/565** en PostgreSQL temporal con el lock de pruebas. En el corte previo, `test_esquema.py` y `test_admin_backups.py` pasaron 41/41, incluyendo actualización de respaldos v22 en la restauración aislada. El fixture sustituye `citext` y neutraliza `pg_trgm`, por lo que la validación con extensiones reales y evidencia del entorno de entrega continúan pendientes.
- **Pendientes / mejoras:** Validar con citext/pg_trgm reales y automatizar ejecución con versión de código, entorno e informe identificables; cubrir los escenarios funcionales todavía abiertos.
- **Validación:** Suite backend completa del 29-11: **565 aprobadas, 0 fallidas, código de salida 0 y 1 warning no bloqueante** de compatibilidad/deprecación Starlette/httpx, 8923,53 s; finalizó aproximadamente a las 16:00 hora local. Suite focalizada de esquema y respaldos del corte anterior: **41/41**. Persiste la limitación del fixture respecto de `citext`/`pg_trgm` reales, además de la cobertura funcional/operativa pendiente.
- **Criterio de aceptación:** La suite se ejecuta de forma aislada y repetible sobre la versión entregada; las pruebas del alcance aceptado pasan sin debilitar aserciones; se verifican extensiones reales y se conserva informe por caso con versión y entorno.

**RNF-PER-01 — Rendimiento**

- **Estado técnico:** IV para la carga local sintética acordada.
- **Prioridad:** P2.
- **Avance estimado:** 100 % para el criterio de carga local (reevaluado el 15-11-2026).
- **Fundamento del avance:** Se acordaron 10 solicitudes concurrentes, 100 por ruta, datos sintéticos representativos, p95 ≤ 800 ms y cero errores HTTP. Las siete rutas medidas cumplieron; la mayor p95 fue 729,5 ms.
- **Comportamiento esperado:** Listados paginados, totales coherentes y tiempos medidos con volumen representativo.
- **Estado actual:** En el entorno local Compose con semilla sintética (30 empresas, 66 contratos, 400 sujetos, 6.340 documentos y 97 usuarios), siete rutas recibieron 100 solicitudes cada una con concurrencia máxima 10. Todas respondieron HTTP 200, sin errores, y con p95 ≤ 800 ms. Los resultados detallados están en `VALIDACION_ACTUAL.md`.
- **Pendientes / mejoras:** Sin pendientes para el criterio local acordado. La prueba no acredita rendimiento en producción ni define SLA.
- **Ejecución:** `python scripts/performance_baseline.py --base-url http://127.0.0.1:8000/api/v1 --paths "<rutas del escenario>" --requests 100 --concurrency 10 --token "<token válido>" --p95-limit-ms 800`.
- **Validación:** Aprobada para el escenario acordado; seis pruebas focalizadas relacionadas y la carga HTTP de las siete rutas pasaron.
- **Criterio de aceptación:** En el conjunto de rutas acordado y con datos sintéticos representativos, 100 solicitudes por ruta a concurrencia máxima 10, p95 ≤ 800 ms y cero respuestas HTTP de error. No equivale a SLA, prueba productiva ni aceptación integral del sistema.

**RNF-OPE-01 — Operación observable**

- **Estado técnico:** IV para observabilidad y recuperación funcional local.
- **Prioridad:** P1.
- **Avance estimado:** 100 % dentro del alcance local acordado el 28-11-2026.
- **Fundamento del avance:** `/health` funciona como liveness; `/health/esquema` como readiness/esquema. Las sondas evalúan API, PostgreSQL, Redis/workers, Storage local, IA e integraciones y publican estado, métricas e incidentes. El heartbeat programado corre por Celery Beat o scheduler local; detecta latido vencido y actualiza incidentes según umbrales configurados. Celery usa ACK tardío y reintenta hasta tres veces errores de infraestructura; la consola permite reintentar ejecuciones operativas fallidas o atascadas.
- **Comportamiento esperado:** En Compose local, distinguir proceso vivo de disponibilidad de BD/esquema y capacidad de workers; detectar fallos y degradación con métricas/umbrales configurados, registrar incidentes y mostrar recuperación.
- **Estado actual:** El usuario detuvo y recuperó API, worker, Redis y PostgreSQL uno a uno el 20-11-2026. La cola estaba vacía antes de detener worker, Redis y PostgreSQL. Al caer PostgreSQL, `/health` permaneció en 200 (liveness) y `/health/esquema` respondió 500 (readiness no disponible); al restaurar la BD ambos volvieron a 200 sin reiniciar la API. API detenida se reflejó como caída y, tras restaurarla, volvió a responder. Pruebas focalizadas cubren heartbeat vencido, API inaccesible, errores 5xx/p95, Redis caído, ausencia de workers, límites de cola y reintento de runs fallidos/atascados.
- **Pendientes / mejoras:** Ninguno dentro del alcance local aprobado. SLO/SLA y uptime de producción, disponibilidad de Azure Blob, recuperación ante pérdida total y redelivery end-to-end de un trabajo en curso tras caída abrupta del worker quedan fuera de esta ficha; se gestionan bajo RNF-REC-01 y decisiones de despliegue según corresponda. La trazabilidad correlacionada de incidentes permanece en RF-SAL-03.
- **Validación:** Recorrido local de interrupción/recuperación documentado el 20-11-2026; regresiones focalizadas de sondas en `tests/test_ops.py`; reintentos de runs en `tests/test_admin.py`; readiness con esquema vigente en `tests/test_esquema.py`. El recorrido de servicios no tuvo trabajos en cola durante las interrupciones de worker/Redis/BD; no se presenta como prueba de redelivery en vuelo. La suite backend completa posterior, ejecutada el 29-11, pasó 565/565, 0 fallidas y código 0, con 1 warning no bloqueante Starlette/httpx.
- **Criterio de aceptación:** En el entorno local, liveness permanece disponible mientras la API vive; readiness responde 2xx con BD/esquema compatibles y no 2xx con BD no disponible o esquema incompatible. Las sondas clasifican los componentes y umbrales configurados, heartbeats vencidos generan estado caído, los incidentes registran degradación/recuperación y los runs fallidos/atascados pueden reintentarse. Los umbrales son defaults operativos locales, no un SLO/SLA. No incluye preparación productiva, Azure no verificado, continuidad ante pérdida total ni garantía de redelivery de tareas en curso.

**RNF-REC-01 — Respaldo y restauración**

- **Estado técnico:** ISV.
- **Prioridad:** P1.
- **Avance estimado:** 100 % para el ciclo funcional local.
- **Fundamento del avance:** se acreditó el ciclo completo: creación cifrada, descarga `.acb`, eliminación controlada, importación, verificación, protección contra duplicados y restauración real en Compose local.
- **Comportamiento esperado:** Respaldar y restaurar PostgreSQL y archivos locales mediante paquetes cifrados; verificar el contenido en una base aislada antes del reemplazo, exigir confirmación explícita y crear un respaldo previo. La clave de cifrado se administra fuera del código y del paquete; las claves del vault/JWE no se incluyen y deben recuperarse por un procedimiento externo. Este mecanismo no sustituye la exportación autorizada ni el ciclo de vida histórico del contrato.
- **Estado actual:** La API ADMIN y el ciclo local están implementados para `STORAGE_BACKEND=local`. El job se programa diariamente a las 02:00 `America/Santiago` y queda pausado hasta que la configuración sea válida y un administrador lo habilite. El código exige `BACKUP_DATABASE_URL`, `BACKUP_ENCRYPTION_KEY`, `pg_dump`/`pg_restore` y configuración válida. La restauración verifica el esquema en una base temporal, actualiza respaldos de esquema 22 a la versión vigente 26 antes del reemplazo, crea respaldo previo y registra auditoría.
- **Objetivos acordados:** RPO ≤24 horas y RTO ≤30 minutos. La última ejecución local del 19-11-2026 obtuvo RPO 13,659 s y RTO 7,815 s, con `status=restored` y esquema 23.
- **Pendientes / mejoras:** Habilitar y monitorear el job diario una vez comprobada la configuración de respaldo; mantener la clave fuera del código y recuperar externamente las claves del vault. No se requiere prueba separada en staging para cerrar el alcance funcional local. La prueba local no acredita recuperación ante pérdida total del entorno.
- **Validación:** ciclo local completo acreditado: crear, descargar, eliminar, importar, verificar y restaurar. La respuesta del POST confirmó RPO/RTO, estado y esquema; las solicitudes posteriores de estado/procesos y `/health` respondieron 200. Tras el cambio a esquema 23, `tests/test_esquema.py` y `tests/test_admin_backups.py` pasaron 41/41, incluida la actualización aislada de un respaldo v22.
- **Criterio de aceptación:** Para el alcance funcional local, restaurar un paquete íntegro y autenticado, con confirmación y respaldo previo, y obtener RPO ≤24 horas y RTO ≤30 minutos en la ejecución medida. Los objetivos no constituyen una certificación productiva.

**RNF-UX-01 — Experiencia de usuario**

- **Estado técnico:** ISV; falta validación responsive en dispositivos.
- **Prioridad:** P2.
- **Avance estimado:** 95 % dentro de la línea base funcional acordada el 28-11-2026.
- **Fundamento del avance:** La UI tiene controles etiquetados, mensajes diferenciados, componentes de estados comunes, foco visible y navegación por teclado con diálogos que reciben foco, lo confinan y lo devuelven al cerrarse. Se añadieron nombres accesibles a los enlaces de navegación y anuncios semánticos para estados de carga, error y vacío.
- **Comportamiento esperado:** Formularios con errores legibles, nombres y etiquetas de controles, navegación por teclado y estados distinguibles de carga/vacío/error. Adaptación responsive en dispositivos queda como criterio pendiente.
- **Estado actual:** El código implementa layouts adaptables y reglas CSS responsive, pero no se validó visualmente en teléfonos/tabletas. La validación funcional cubre patrones compartidos de portal y consola, no una certificación exhaustiva de todas las páginas o combinaciones de navegador.
- **Pendientes / mejoras:** Validar navegación, lectura, desbordamiento y legibilidad en dispositivos móviles/tabletas y cerrar el 5% restante. No se declara conformidad WCAG ni certificación formal de accesibilidad.
- **Validación:** Revisión de componentes comunes y cambios de accesibilidad; `npm run build` aprobado tras los cambios. La validación responsive en dispositivos no se ejecutó y permanece abierta.
- **Criterio de aceptación:** Para el 95%: controles con nombre/etiqueta, foco visible, recorrido por teclado en diálogos y formularios principales, mensajes de error/estado anunciados y estados comunes de carga/vacío/error identificables. Para completar el 5% restante: recorrido responsive en dispositivos acordados, sin pérdida de contenido ni controles esenciales. Este avance no equivale a conformidad WCAG.

## 8. Diccionario inicial de métricas

| Término | Interpretación actual | Aclaración requerida |
|---|---|---|
| Empresa aprobada | Estado de cuenta `approved`. | No equivale necesariamente a cliente pagador o activo. |
| Cliente activo | Empresa aprobada con suscripción activa o trial en stats. | `past_due` se muestra como pago atrasado y no cuenta como activa; los demás estados no activos se muestran como «otro estado/no activo». |
| Usuario habilitado | Cuenta con `activo=true`, excluyendo ADMIN en ciertos contadores. | No equivale a actividad reciente. |
| DAU / WAU | Usuarios únicos pertenecientes a empresas con actividad humana en la ventana; excluye ADMIN de plataforma y eventos automáticos. Los límites de día/semana usan `America/Santiago`. | Aplicar y validar con datos conocidos; exponer ventana, universo y zona horaria. |
| Acreditación global | Documentos obligatorios correctos / total elegible, excluyendo EMSIPOR y sobre empresas aprobadas. | Mostrar universo y diferencia frente a promedio simple por empresa. |
| Pendiente / por vencer / vencido | Estados `falta`, `porvenc`, `venc`. | En riesgo contractual se agrupan falta y vencido: etiquetarlo. |
| Documento procesado | Actualmente se cuentan revisiones IA. | Decidir si se quiere documento único, versión o ejecución. |
| Sesión vigente | Refresh token no revocado y no expirado. | No mide presencia online ni sesión humana única. |
| Tiempo de uso | Se mide tiempo activo bajo sesión autenticada, pestaña visible e interacción reciente, con pausa tras cinco minutos inactivo. Métrica principal: minutos activos medidos / usuarios únicos con actividad medida en el período seleccionable (día calendario local, últimos 7 días calendario, últimos 30 días calendario o mes calendario en `America/Santiago`); sesiones simultáneas se suman aunque excedan el tiempo de reloj; se excluye ADMIN de plataforma según DEC-03. | Implementado con persistencia, retención y validación focalizada. La duración promedio estimada por sesión ya no se presenta en la interfaz; el campo legado permanece en el endpoint por compatibilidad. |
| MRR | Ingreso mensual recurrente calculado por reglas comerciales y snapshots. | Fuente/fecha UF, descuentos y datos demo deben documentarse. |

## 9. Decisiones pendientes

Responsables propuestos: responsable de producto para reglas de negocio; responsable técnico para arquitectura; responsable de operación para objetivos de servicio. Los nombres y fechas se asignarán al iniciar cada entrega.

| ID | Decisión | Decisión vigente y estado | Bloquea |
|---|---|---|---|
| DEC-01 | Permisos ADMIN y acceso excepcional. | **Decisión acordada (07-10-2026):** ADMIN realiza operaciones administrativas ordinarias y consulta datos agregados. Para datos sensibles se exige permiso específico, motivo y alcance limitado al recurso y al tiempo; se auditan concesión, uso y revocación. El sistema impide desactivar, revocar o degradar al último ADMIN activo. Implementación, matriz detallada por operación y validación en servidor pendientes. | RF-BUS-02, RF-USU-02, RF-SEG-02 y RF-AUD-03; no impide implementar rutas ordinarias que respeten el principio. |
| DEC-02 | Alcance del buscador. | **Decisión confirmada (07-10-2026):** conservar cinco categorías —empresas, contratos, personas, equipos y usuarios—; excluir administradores de plataforma y usuarios sin empresa de los resultados, gestionándolos en sus vistas específicas; las fichas no muestran documentos ni contenido documental. Implementar y probar autorización por categoría/detalle en servidor conforme a RF-BUS-02. | RF-BUS-01/02; no bloquea mejoras de interfaz que respeten el alcance. |
| DEC-03 | Universo/período de métricas. | **Criterio acordado (07-10-2026):** separar solicitudes de registro (embudo, incluye pendientes y rechazadas), empresas aprobadas en el período (adopción) y clientes activos (empresa aprobada con suscripción activa o trial); aprobación no significa cliente pagador/activo. `past_due` se muestra por separado como pago atrasado; los estados restantes distintos de activo/trial se muestran como «otro estado/no activo»; ninguno cuenta como cliente activo. Separar cuentas habilitadas de usuarios con actividad. DAU/WAU cuenta usuarios únicos de empresas con actividad humana, excluye ADMIN de plataforma y eventos automáticos, y usa `America/Santiago` para los límites de día/semana. Mostrar definición, período, universo, denominador cuando aplique y zona horaria; Dashboard para adopción/actividad, Métricas SaaS para MRR y crecimiento comercial. Cálculos por validar. | Dashboard y RF-MET-01; no bloquear mejoras de interfaz ni instrumentación. |
| DEC-04 | Umbrales de riesgo e inactividad. | **Decisión acordada (07-10-2026; umbrales iniciales y revisables):** riesgo de baja acreditación si una empresa aprobada queda bajo 70%, solo si tiene documentos obligatorios evaluables; riesgo contractual si un contrato tiene 3 o más documentos requeridos faltantes o vencidos; riesgo de inactividad si una empresa aprobada con cuentas elegibles (aprobadas, activas y no ADMIN) no registra actividad humana durante 30 días. El indicador descriptivo <50% de cuentas elegibles con actividad atribuida en 30 días no constituye por sí mismo un criterio formal de riesgo. Empresas sin cuentas elegibles, sin documentos evaluables o sin datos suficientes se clasifican explícitamente y no como sanas ni riesgo cero. La inactividad basada en eventos no representa duración de uso ni reemplaza DEC-05. Las pruebas focalizadas verifican límites, universos y estados sin datos; los listados muestran total real y una muestra limitada aprobada, sin paginación. | RF-SAL-01; definición e implementación de alertas. |
| DEC-05 | Medición de sesión. | **Implementado y probado:** actividad solo con sesión autenticada, pestaña visible e interacción reciente; heartbeat cada 60 segundos y pausa tras cinco minutos inactivo. Un registro por sesión lógica y agregados diarios por empresa/usuario; no se guarda cada ping. Detalle identificable 90 días y agregado diario por empresa sin usuario 12 meses, conforme a DEC-08. Métrica: minutos activos por usuario único con señal medida. Ventanas calendario en `America/Santiago`; sesiones simultáneas se suman. Un intervalo perdido acredita como máximo 120 segundos; una brecha mayor no se reconstruye. ADMIN queda excluido. 28 pruebas focalizadas y build frontend aprobados; revisión visual pendiente. | Revisión visual y aplicación de migración en el entorno destino; no constituye aprobación legal ni de producción. |
| DEC-06 | Trazabilidad de incidentes y atribución de impacto. | **Decisión acordada:** conservar contexto suficiente para investigar qué ocurrió y dónde —componente/proceso, operación, momento, resultado/error e identificador de correlación cuando existan—. Asociar impacto a una empresa solo con evidencia verificable; si se desconoce, mostrar alcance global/indeterminado sin inferir clientes afectados. Aplicar minimización, acceso y retención según DEC-08. Implementación y validación pendientes. | RF-SAL-03, RF-AUD-01/03, RNF-PRV-01; relación de afectación empresarial. |
| DEC-07 | Rendimiento, disponibilidad y recuperación. | **Decisión acordada (19-11-2026):** objetivos funcionales de recuperación: RPO ≤24 horas y RTO ≤30 minutos. No constituyen un SLA contractual ni certifican producción. La última ejecución local informó RPO 13,659 s y RTO 7,815 s, con estado `restored`, esquema 23 y resultado dentro de ambos objetivos. No se exige una prueba separada en staging para cerrar el alcance funcional local. Los demás objetivos de rendimiento y disponibilidad quedan sujetos a una línea base representativa. | RNF-REC-01; aceptación cuantitativa de RNF-PER/OPE. |
| DEC-08 | Auditoría, privacidad y retención mínima. | **Decisión funcional acordada el 09-11-2026:** registrar solo metadatos necesarios —actor, acción, recurso, fecha, resultado y correlación cuando exista—; no guardar contraseñas, tokens, URLs firmadas ni contenido documental en auditoría/logs; exigir motivo para operaciones sensibles; limitar la consulta a ADMIN autorizado y auditar cada consulta. Retención: auditoría 12 meses, logs técnicos 90 días, telemetría identificable 90 días y métricas agregadas no identificables 12 meses. La regla se aplica prospectivamente; los registros históricos no se alteran en bloque y deben revisarse antes de producción. Una URL emitida no demuestra transferencia del archivo. Esta decisión fija una política interna funcional: no es aprobación legal ni evidencia de preparación productiva. Antes de datos reales, el responsable de producto/cliente debe confirmar su aplicabilidad y revisarse minimización, acceso, auditoría, retención e históricos. | Aprobación de aplicabilidad y habilitación productiva bajo RNF-PRV-01; alcance de exportación/transferencia RF-AUD-03. RF-AUD-02 queda funcionalmente cerrado para el entorno actual. |
| DEC-09 | Respuesta ante motivo documental inválido. | **Decisión cerrada (07-10-2026):** conservar el contrato vigente por compatibilidad, sin modificar la API. HTTP 422 si falta el parámetro o la longitud original está fuera de 12–240; HTTP 400 con `MOTIVO_REQUERIDO` si la longitud inicial pasa, pero tras quitar espacios queda bajo 12. Las pruebas existentes cubren estos casos. No se requiere unificar errores; una futura modificación del contrato necesitará una nueva decisión y análisis de compatibilidad. | Cerrada para el contrato actual; no bloquea la entrega. |
| DEC-10 | Defensa contractual en base de datos. | **Decisión acordada (07-10-2026):** la autorización en API y las credenciales de base de datos de mínimo privilegio son obligatorias. RLS por contrato se considera defensa en profundidad si el contexto contractual puede propagarse de forma confiable y la implementación puede probarse de extremo a extremo; no se exige como capa independiente sin resolver antes ese diseño. Si se implementa, definir tablas y políticas, aislamiento de transacciones/conexiones reutilizadas y permisos acotados para workers, ADMIN y consultas agregadas. La denegación entre contratos en API sigue siendo obligatoria aunque no se implemente RLS contractual. El usuario confirmó el 14-11-2026 la validación de estos controles en el entorno destino, incluida la condición de RLS contractual aplicable. | Cierre de RF-SEG-01/RNF-SEG-01: pruebas negativas API por empresa/contrato y roles PostgreSQL de mínimo privilegio; SQL directo entre contratos si se adopta RLS contractual. |
| DEC-11 | Exportación de datos de negocio y archivos. | **Decisión acordada (08-10-2026):** exportar como ZIP con un CSV por tipo de entidad bajo `/datos`; documentos bajo `/archivos/<tipo>/<id>/`, con nombre original saneado y su ruta en el CSV correspondiente, evitando duplicar físicamente un archivo relacionado con más de una entidad. Al elegir una empresa, contrato, persona o equipo, incluir relaciones asociadas por defecto y permitir desmarcar categorías. Exigir motivo en toda exportación. Entregar para descarga inmediata y no conservar el ZIP después de transferencia completada. No fijar límites funcionales de filas ni tamaño: intentar incluir todo el alcance autorizado. Ante un fallo, cancelar el paquete completo, eliminar lo incompleto, informar el error y permitir un nuevo intento manual, sin reintento automático. Excluir contraseñas, tokens, secretos y credenciales. Autorización de cada recurso y archivo y auditoría de solicitud/generación/resultado/transferencia son obligatorias. La prueba local de 60 MiB y 10.000 filas pasó; no equivale a certificación de cualquier tamaño o del entorno productivo. No equivale a respaldo/restauración (RNF-REC-01). | RF-AUD-03 IV/100% para alcance funcional local; pendientes de producción bajo RNF-PRV-01/DEC-08. |
| DEC-12 | Ciclo de vida de contratos. | **Decisión acordada (08-10-2026):** reemplazar la eliminación física ordinaria por desactivado (pausa) y finalizado (cierre); conservar ambos en histórico de solo lectura, fuera de totales/alertas operacionales y sin nuevas alertas/notificaciones mientras estén históricos. Las fechas originales siguen corriendo. Al restaurar, recalcular estado vigente y generar solo alertas/notificaciones todavía aplicables, sin reproducir avisos atrasados individualmente. `company` gestiona contratos propios, ADMIN globalmente y `contract_admin` solo consulta el histórico dentro de su alcance. Cada transición requiere motivo y audita actor, fecha, motivo y estado anterior/nuevo. Datos y relaciones se preservan. Implementación registrada en v0.51; validación focalizada registrada en v0.52, sin equivaler a aceptación integral. | RF-CLI-02; cobertura de auditoría RF-AUD-01. |
| DEC-13 | Transferencia de cuenta entre empresas. | **Decisión aprobada por el usuario (28-11-2026):** ADMIN puede transferir directamente una cuenta existente a otra empresa aprobada, con confirmación y motivo obligatorio. Para esta operación no se requiere solicitud ni aceptación de la persona titular ni plazo de 14 días. Se reemplaza la empresa de origen; no hay membresía simultánea ni herencia de permisos de contrato. El contrato de destino, si se requiere, debe asignarse explícitamente y pertenecer a la empresa destino. El cambio registra actor, motivo y valores anteriores/nuevos e invalida sesiones. La API rechaza empresas destino no aprobadas. El flujo de solicitud de transferencia iniciado por `company`/`contract_admin` no queda aprobado ni implementado. La decisión no equivale a aprobación de producción. | RF-USU-01/02, RF-CLI-08, RF-AUD-01/03 y DEC-10. |
| DEC-14 | Respaldos y exportaciones de la consola ADMIN. | **Decisión acordada (actualizada 19-11-2026):** respaldo diario a las 02:00 `America/Santiago`, con retención de ocho copias; el job inicia pausado y solo puede activarse con configuración válida. Objetivos funcionales: RPO ≤24 horas y RTO ≤30 minutos. La última ejecución local reportó RPO 13,659 s y RTO 7,815 s, con estado `restored` y esquema 23; no equivale a garantía de producción ni a recuperación ante pérdida total del entorno. No se exige prueba separada en staging para el cierre funcional local. Cifrar PostgreSQL y archivos de almacenamiento local con clave externa al código y al paquete. No incluir claves del vault/JWE ni secretos; su recuperación requiere un procedimiento externo. Restaurar solo tras verificación aislada, confirmación exacta y respaldo previo, con manejo explícito de fallos. Separar credencial de lectura/backup de la credencial de mantenimiento; esta última se entrega solo a API. El alcance actual admite `STORAGE_BACKEND=local`, no Azure Blob ni almacenamiento fuera del entorno. La exportación de consola ADMIN ofrece PDF y ZIP CSV+JSON con resúmenes globales agregados de métricas, salud y procesos; no incluye registros identificables de empresas, usuarios, contratos, documentos o actividad individual. Exigir motivo y autoconcesión temporal global para ZIP; auditar las solicitudes. No es una captura literal ni un respaldo completo. La exportación de datos de negocio y archivos se mantiene separada bajo DEC-11/RF-AUD-03. El ciclo local cifrado completo está acreditado: crear, descargar `.acb`, eliminar, importar, verificar y restaurar. | RNF-REC-01, RNF-PRV-01; DEC-07 y DEC-08. RF-AUD-03 se gestiona por separado en DEC-11. |

## 10. Escenarios mínimos de aceptación transversal

| Escenario | Preparación y acción | Resultado esperado | Requisitos |
|---|---|---|---|
| AT-01 | Sin sesión, abrir dashboard e invocar API administrativa. | Login en navegador; rechazo de API; ningún dato privado. | RF-SEG-03. |
| AT-02 | Empresa B solicita documento de A con motivo válido y luego intenta exportar recursos ajenos. | Rechazo por autorización/pertenencia, sin URL ni contenido. | RF-SEG-01, RF-AUD-03. |
| AT-03 | Administrador del contrato A1 consulta/modifica A2. | No obtiene datos ni produce cambios. | RF-USU-02, RF-SEG-01. |
| AT-04 | ADMIN cambia permisos de un administrador sin empresa. | Evento con actor, destinatario, valores anterior/nuevo y fecha visible en auditoría. | RF-AUD-01. |
| AT-05 | Búsqueda con un trabajador y un equipo de nombres similares. | Categorías correctas y filtros de permisos aplicados. | RF-BUS-01/02. |
| AT-06 | Ejecutar proceso manual en `inproc` y otro en Celery. | Ambos alcanzan estado final; error real se informa y audita. | RF-SAL-03. |
| AT-07 | Suscripción UF con valor/período conocidos. | Conversión exacta según regla y sin error de firma SQL. | RF-MET-03. |
| AT-08 | Empresa con 10 usuarios de prueba y más de 25 contratos de riesgo. | Navegación completa de usuarios (10 registros) y totales globales de contratos. | RF-USU-01, RF-SAL-01. |
| AT-09 | API detenida mientras worker sigue activo. | Monitor no presenta API operativa sin comprobarla. | RF-SAL-02. |
| AT-10 | Build y pruebas en entorno limpio con datos desechables. | Resultado reproducible, informe por caso y ningún cambio en datos actuales. | RNF-REP-01, RNF-VAL-01. |
| AT-11 | Crear, autenticar/verificar y restaurar en base aislada un respaldo de prueba; luego probar clave incorrecta, archivo alterado, fallo de swap y fallo de restauración de archivos. Exportar ZIP/PDF como ADMIN y probar rechazo de otro rol. | Restauración comprobada con integridad y esquema, respaldo previo disponible y rollback verificable; exportaciones auditadas y sin secretos/archivos excluidos. No tocar el entorno activo. | RNF-REC-01, RF-AUD-03, RNF-PRV-01. |

## 11. Cierre y mantenimiento

Un requisito se cierra cuando sus criterios pasan, los permisos y errores se verifican, se aporta evidencia y se actualiza este documento. Las dependencias/decisiones deben estar resueltas. Para requisitos de seguridad se exige prueba negativa; para métricas, datos de resultado conocido; para interfaz, recorrido con estados normal/vacío/error cuando corresponda.

Cambiar el SRS antes de ampliar alcance; mantener decisiones y motivos. Una prueba fallida no se elimina para mejorar el porcentaje. El plan puede reordenarse sin cambiar los identificadores de requisitos. La primera entrega registra correcciones y pruebas en EV-01. Las siguientes revisiones deben incorporar evidencia nueva sin borrar los resultados históricos.

## 12. Observaciones al avance declarado en el cronograma

Fuente: cronograma de 110 actividades facilitado por el equipo en esta conversación. Las actividades 1–37 tienen 100% declarado; desde la 38 las celdas de avance alcanzado están vacías. **Vacío significa avance no informado, no necesariamente 0%.** No se recalculan pesos, fechas ni porcentajes en esta revisión.

La siguiente tabla conserva el cierre declarado de las actividades técnicas y de planificación. Sus observaciones complementan los pendientes y criterios de cada requisito, sin sustituirlos.

| Actividad | Estado de seguimiento conservado | Requisitos / relación | Observación y acción de seguimiento |
|---|---|---|---|
| 3 — Recepción de documentación y base | 100% declarado; evidencia parcial | Línea base EV-02 a EV-08 | Los archivos existen. Adjuntar inventario/constancia de recepción para acreditar alcance y fecha; recibir la base no implica validarla. |
| 5 — Alcances y límites | 100% declarado, con observaciones | Sección 1 y DEC-01 a DEC-10 | Conservar acuerdo inicial; anexar su versión validada. Diferenciar recomendaciones posteriores y decisiones aún abiertas del alcance original. |
| 6 — Inicio del informe de propuesta | 100% declarado; evidencia por adjuntar | Entregable de gestión, no requisito funcional | La actividad compromete el inicio, no el cierre del informe completo. Adjuntar borrador o registro de elaboración. |
| 8 — Planificación del proyecto | 100% declarado, con observaciones | Este cronograma y PLAN_DE_TRABAJO.md | La tabla aportada acredita existencia del cronograma. El plan técnico es complementario; falta enlazar cambios aprobados sin sustituir automáticamente fechas/pesos originales. |
| 11 — Organización de repositorios, documentos y accesos | 100% declarado, con observaciones | RNF-REP-01, RNF-VAL-01 | Hay documentos y configuración. Adjuntar inventario de repositorios, responsables y accesos; no incluir secretos en la documentación. |
| 13 — Ejecución local de frontend, backend y PostgreSQL | 100% declarado; funcionamiento local corroborado | RNF-OPE-01, RNF-REP-01 | Servicios y build comprobados el 29-09-2026. Esto acredita operación local actual, no fecha original ni preparación productiva. La reproducibilidad de dependencias se cerró posteriormente en RNF-REP-01. |
| 15 — Revisión de compatibilidad | 100% declarado, con observaciones | RNF-VAL-01, RF-MET-03, RF-SAL-03 | Mantener revisión como realizada; adjuntar resultados originales. Los errores UF/inproc se gestionan como incidencias, sin afirmar compatibilidad total. |
| 16 — Correcciones de informe/presentación | 100% declarado; evidencia por adjuntar | Entregable de gestión | Adjuntar versión corregida y comentarios atendidos. No verificable mediante código. |
| 20 — Identificación de brechas y riesgos | 100% declarado, con observaciones | EV-01, sección 9, RNF-VAL-01 | Cierre válido para una fecha de corte. Incorporar hallazgos nuevos al registro vivo y conservar la evidencia del análisis original. |
| 23 — Alcance priorizado, aceptación y backlog | 100% declarado, con observaciones | Secciones 5–10 y paquetes PT-* | Adjuntar backlog y conformidad original. Este SRS sigue siendo borrador: no demuestra por sí mismo validación previa del cliente. |
| 24 — Rama y estrategia de integración | 100% declarado; evidencia por adjuntar | RNF-REP-01, RNF-VAL-01 | En la copia revisada no se detectó repositorio Git. Adjuntar referencia de repositorio/rama y estrategia; no concluir que no existen en otro lugar. |
| 28 — Migraciones PostgreSQL y ORM | 100% declarado, con observaciones | RNF-VAL-01, RNF-PER-01, RF-MET-03 | Esquema 7 observado en la validación inicial; primera entrega añade esquema 8 con cinco índices y corrige firma SQL UF, probado en base temporal. Conservar trazabilidad de la corrección y aplicar migración al actualizar el entorno habitual. |
| 29 — Router administrativo y dependencias | 100% declarado, con observaciones | RF-MET-03, RF-SAL-03, RNF-VAL-01 | Router integrado bajo `/api/v1/admin`. Conversión UF y registro de tarea manual inproc corregidos; recorrido distribuido Celery/Beat se verificó localmente el 03-11-2026. Aún faltan escenarios negativos/recuperación y aceptación integral. |
| 30 — Ruta y componentes frontend de demostración | 100% declarado; navegación actual corroborada | EV-05, RF-DAS-01, RF-EMP-01 | La entrega originalmente nombrada `/ops` evolucionó a `/admin`. Registrar la centralización como cambio posterior; conservar funciones de sistemas y procesos. |
| 32 — Autenticación y acceso administrativo | 100% declarado para configuración básica, con observaciones | RF-SEG-01/02/03, RF-USU-02, RF-BUS-02 | Login y rechazo por rol corroborados en casos probados. RLS real, privilegio mínimo, credenciales seguras y permisos granulares permanecen parciales. Contrastar estos pendientes con el alcance original antes de clasificar ampliaciones. |
| 36 — Pruebas iniciales y registro de incidencias | 100% declarado; ejecución actual corroborada | RNF-VAL-01, EV-01 | Se ejecutaron pruebas y documentaron fallos. Mantener la actividad terminada; corrección y regresión son trabajo posterior. La evidencia actual no acredita por sí sola las fechas del 21–23 de septiembre. |

Para las demás actividades declaradas al 100% se mantienen las siguientes observaciones de gestión, sin atribuirles estados técnicos del SRS:

| Actividades | Observación |
|---|---|
| Reuniones de equipo: 1, 4, 7, 10, 12, 17, 19, 21, 25, 27, 31, 33, 35 y 37 | 100% declarado. Adjuntar acta, asistencia o acuerdos; una reunión celebrada no demuestra cierre de las acciones acordadas. |
| Reuniones con Alloxentric: 2, 9, 18, 26 y 34 | 100% declarado. Adjuntar acuerdos y decisiones, especialmente confirmación de objetivos de la actividad 9 y cambios de alcance posteriores. |
| Hitos 14 y 22 | 100% declarado. Adjuntar informe, presentación y constancia de entrega/revisión; distinguir entrega de aprobación. |

### 12.1 Seguimiento de actividades posteriores y solicitudes del cliente

| Actividades del cronograma | Relación con el SRS | Observación para actualizar avance |
|---|---|---|
| 39, 41, 44, 45 y 48 — Usuarios/clientes | RF-EMP-01/02, RF-USU-01/02, RF-MET-01/03 | Existe desarrollo adelantado y consultas probadas; conversión UF corregida; metadatos comerciales y validación de mutaciones pendientes. No asignar 100% conjunto por tener pantallas. |
| 52, 54, 57, 60 y 65 — Procesos e incidentes | RF-SAL-03, RF-AUD-01, RNF-VAL-01 | Listado, ciclo de incidentes y ejecución distribuida Celery/Beat verificados en el entorno local; se unificaron los runners con APScheduler. Restan escenarios negativos, recuperación y aceptación del reintento y de la vista de historial. |
| 64, 67, 72 y 74 — Infraestructura/monitoreo condicionado | RF-SAL-02/03, RNF-OPE-01, RF-CLI-09 | RNF-OPE-01 queda cerrado al 100% en alcance local; RF-SAL-02 queda IV/100% por sus sondas, umbrales locales, seis regresiones focalizadas y evidencia de recuperación. Azure Blob, disponibilidad productiva, recuperación ante pérdida total y redelivery de tareas en curso permanecen fuera del alcance. La trazabilidad de incidentes sigue pendiente en RF-SAL-03. |
| 71, 75, 79, 82 y 87 — Métricas comprometidas | RF-MET-01/03, RF-DAS-02 | Fuentes, reglas UF, MRR/ARR, altas/bajas/churn y snapshots requieren aceptación con datos conocidos. Mostrar el indicador no prueba su exactitud. |
| 86 y 89 — Métricas opcionales | RF-MET-01, DEC-03/07 | No convertir Application Insights, expansión/contracción, NRR por plan o LTV/CAC en obligación por aparecer en una pantalla. RF-SAL-02 utiliza métricas operacionales locales con fuente y ventana visibles; no establece disponibilidad contractual ni exige un proveedor externo de monitoreo. |
| 93, 95, 99 y 107 — Integración, seguridad, estabilización y aceptación | RF-SEG-*, RF-AUD-*, RNF-VAL-01 y criterios de sección 10 | Validación final pendiente. Los porcentajes previos no sustituyen pruebas de extremo a extremo ni conformidad del cliente. |
| 100 y 103 — Documentación/manual/demo | Secciones 1–11, EV-08, RNF-REP-01 | La guía reproducible de dependencias/builds está en [README_base.md](../BASE/app/README_base.md); completar manual y datos demo. No considerar terminados por la existencia del SRS. |
| Ocho prioridades ADMIN posteriores | RF-DAS/EMP/BUS/MET/SAL/USU/AUD/SEG | Origen comunicado: correcciones/recomendaciones del cliente. Relacionar cada detalle con actividad original o cambio; registrar fecha/fuente y aceptación. No reasignar automáticamente los pesos del cronograma. |

### 12.2 Trazabilidad de requisitos y origen

La asociación siguiente es un **análisis de correspondencia**, no una prueba de que el cronograma incluyera todos los detalles de cada requisito. «Cliente» significa solicitud posterior comunicada por el usuario; su fecha y aceptación documental están pendientes de incorporar. «Ajuste técnico» identifica un hallazgo o recomendación de la revisión. Un requisito puede tener más de un origen.

| Requisitos | Actividades relacionadas | Origen y observación de alcance | Evidencia para cerrar |
|---|---|---|---|
| RF-DAS-01, RF-DAS-02 | 39, 41, 82 | Cliente: dashboard global. El cronograma aporta resúmenes/gráficos; no especifica todos los contadores nuevos. | Contadores contrastados, universo visible y crecimiento consistente con Métricas. |
| RF-EMP-01, RF-EMP-02 | 44, 45, 48 | Cronograma: listado/detalle de clientes. Cliente: gestión global de empresas; confirmar alcance de aprobación/rechazo dentro de esa actividad. | Ficha agregada y ciclo de solicitudes probados con permisos y auditoría. |
| RF-BUS-01, RF-BUS-02 | 48, 95 como validación transversal | Cliente: buscador global. No aparece como desarrollo explícito en el cronograma; no absorberlo sin registrar el cambio. | Categorías correctas y denegación efectiva por permiso, incluida consulta directa de API. |
| RF-MET-01 | 39, 41, 71, 75, 79, 82, 87; 89 opcional | Cronograma y cliente: métricas. Separar las métricas financieras comprometidas de las opcionales y del seguimiento de adopción añadido. | Diccionario aprobado, fixtures financieros y series coherentes. |
| RF-MET-02 | 39, 41 como relación parcial | El cronograma original menciona sesiones/tiempo de uso, pero no define telemetría real. La decisión posterior v0.25 incorpora medición de tiempo activo mediante DEC-05; representa alcance acordado adicional y no se atribuye retroactivamente a las actividades originales. | Implementado con pruebas de sesión autenticada, presencia visible, pausa por inactividad, ventana y denominador según RF-MET-02/DEC-05; revisión visual pendiente. |
| RF-MET-03 | 44, 71, 87, 99 | Ajuste técnico dentro de funciones comerciales existentes: corregir firma SQL de conversión UF. | Prueba de detalle comercial y cálculo esperado aprobados. |
| RF-SAL-01 | 60, 74 como relación parcial | Cliente: salud de clientes. Riesgo documental/inactividad no equivale a incidentes técnicos del cronograma. | Casos límite de acreditación/inactividad, totales completos y datos sin actividad. |
| RF-SAL-02 | 67, 72, 74 condicionadas; 86 opcional | Cronograma condicionado: sondas. Ajuste técnico: no mostrar salud sin evidencia; API, PostgreSQL, Redis/workers y Storage local se verifican con sondas y thresholds locales. Application Insights y la disponibilidad de Azure Blob no son parte del alcance funcional local. | Pruebas focalizadas de API inaccesible, worker activo/cola vacía, heartbeat vencido, p95, Redis y umbral de cola; recuperación local documentada. No acredita SLA ni proveedores externos. |
| RF-SAL-03 | 52, 54, 57, 60, 65; 64 condicionada | Cronograma: procesos e incidentes. Ajuste técnico: tarea manual `inproc`. Precisar reintentos y vista de historial, además de listado/ejecución. | Ejecución final, historial, pausa/reanudación, duplicados e incidentes comprobados. |
| RF-USU-01 | 39, 41, 45, 48 como relación parcial | Administración global de cuentas desde consola; las invitaciones se originan en el flujo existente del administrador de empresa. DEC-13 habilita transferencia directa ADMIN, con motivo y auditoría. | Ficha cerrada IV/100% en alcance simplificado; la matriz y combinaciones de permisos continúan en RF-USU-02. |
| RF-USU-02 | 32, 48, 95 | Cronograma: acceso/permisos; cliente: alcance por empresa/contrato. Confirmar detalle de la matriz. | Combinaciones válidas y pruebas cruzadas por empresa/contrato. |
| RF-AUD-01, RF-AUD-02, RF-AUD-03 | 95, 99; relación con 32 y 48 | Cronograma menciona pruebas de auditoría; cliente precisa qué debe registrarse. Una actividad de pruebas no compromete automáticamente toda ampliación del registro. | Eventos con actor/fecha/objeto, cambios anteriores/nuevos y registros sin empresa visibles. |
| RF-SEG-01, RNF-SEG-01 | 28, 32, 48, 95 | Cronograma: modelos, acceso y seguridad. Ajuste técnico: políticas RLS vigentes efectivas en despliegue, no solo en fixtures; RLS contractual adicional condicionado a DEC-10. | Pruebas con roles de mínimo privilegio, recursos ajenos rechazados y, si se adopta RLS contractual, aislamiento verificado por SQL directo. |
| RF-SEG-02 | 32, 95 como relación parcial | Cliente: mínimo privilegio ADMIN. Mecanismo excepcional concreto por acordar, no se presume aprobado. | Matriz y motivo/alcance excepcional verificados en servidor. |
| RF-SEG-03 | 11, 13, 32, 95, 100 | Exposición temporal pública de la demo de desarrollo, limitada a datos sintéticos y con controles de sesión de la aplicación. | Túnel limitado al frontend; login operativo; rutas protegidas de API rechazan solicitudes anónimas; sin datos reales ni afirmación de preparación productiva. |
| RF-CLI-01 a RF-CLI-09 | 3, 11, 15, 93, 95 | Base recibida: inventario y regresión de módulos afectados. No es compromiso automático de desarrollar nuevamente el portal de empresa. | Desglose del alcance afectado y evidencia por flujo; registrar como cambio cualquier ampliación. |
| RNF-PRV-01 | 87, 95 | Cronograma: confidencialidad/seguridad; cliente: minimizar exposición. DEC-08 propone acceso restringido y auditado, minimización y retenciones diferenciadas; los plazos requieren revisión legal/contractual antes de producción. | Revisar respuestas, logs/exportaciones, materializar la política y documentar tratamiento histórico. |
| RNF-REP-01 | 11, 13, 24, 100 | Cronograma y ajuste técnico de reproducibilidad. | Instalación limpia repetible y versiones registradas. |
| RNF-VAL-01 | 36, 48, 65, 87, 93, 95, 99 | Cronograma: pruebas en distintas etapas. Conservar cierre de pruebas iniciales y separar corrección/regresión. | Informe vigente por caso y evidencia de criterios del alcance entregado. |
| RNF-PER-01 | 67, 86 como relación parcial | Recomendación técnica. Sondas/p95 no equivalen a pruebas de carga; objetivos pendientes DEC-07. | Volumen, latencia y límites acordados y medidos. |
| RNF-OPE-01 | 64, 67, 72, 74 | Cronograma condicionado: operación y monitoreo; cierre acotado al entorno Compose local. | IV/100% para liveness/readiness, sondas y thresholds locales, heartbeat/incidentes y recuperación funcional observada. El 500 de readiness ante caída de PostgreSQL se acepta como no-2xx. No acredita SLA productivo, Azure Blob, pérdida total ni redelivery de tareas en curso. |
| RNF-REC-01 | 100% para el ciclo funcional local | Objetivos acordados: RPO ≤24 h y RTO ≤30 min; respaldo diario pausado hasta configuración y habilitación. Sin certificación productiva o de recuperación ante pérdida total. | Restauración local medida dentro de los objetivos; habilitación y monitoreo operativo pendientes. |
| RNF-UX-01 | 30, 45, 57, 82, 93 como relación parcial | Integración visual del cronograma; línea base funcional de teclado/etiquetas/estados estimada al 95%. | 95% documentado con patrones compartidos y smoke de teclado en login; queda pendiente la validación responsive en dispositivos para completar el 5%. No se declara conformidad WCAG. |

### 12.3 Registro de observaciones y condiciones de cierre

Para conservar un 100% con observaciones, registrar: número de actividad, alcance que se considera completado, evidencia disponible, observación abierta, requisito afectado y tarea de seguimiento. Las observaciones no caducan porque la actividad histórica esté cerrada.

| Clase de observación | Tratamiento | Ejemplo actual |
|---|---|---|
| Documental | Mantener avance declarado y solicitar/adjuntar soporte. | Acta de reunión, rama remota o conformidad original. |
| Corrección de implementación | Abrir incidencia ligada al criterio afectado y verificar después de corregir. | Conversión UF o registro de tarea manual. |
| Validación incompleta | Mantener ISV/PAR y programar prueba faltante. | Mutaciones administrativas no ejercitadas en navegador. |
| Cambio solicitado por cliente | Registrar fuente, alcance, decisión e impacto antes de modificar compromisos. | Buscador global o medición real de sesiones. |
| Mejora técnica propuesta | Mantener como propuesta hasta acordar incorporación; explicar dependencia si impide un despliegue seguro. | Restauración formal o pruebas de carga con objetivos nuevos. |

**Regla de cierre:** una observación solo se marca resuelta con evidencia o una decisión explícita sobre su alcance. No convertir un defecto en «fuera de alcance» por conveniencia; contrastarlo con el criterio original. Los 100% conservados son una convención de seguimiento autorizada por el equipo, no una afirmación de que todas las observaciones estén resueltas.

## 13. Cuadro de resumen del estado general del proyecto

**Corte de estados funcionales generales: 15-11-2026; línea base inicial del 29-09-2026.** Los estados siguientes resumen evidencia y pendientes, no aceptación contractual. «Operativo» se limita a los recorridos comprobados; no significa listo para producción. Tras incorporar RF-DAS-01 al 100%, RF-CLI-01 al 80%, RF-SAL-03 al 95%, RF-SEG-02 al 95%, RNF-SEG-01 y RNF-PER-01 al 100%, la suma recalculada desde las 37 fichas es **83,7% (3.098/37)**. El promedio de las ocho prioridades ADMIN es 81,0% (81% redondeado). Los promedios P0/P1/P2 son 81,7%, 84,7% y **83,3%**, respectivamente, recalculados desde sus fichas. La suma anterior 3.013/37 no coincidía con las estimaciones individuales vigentes y se corrige en este corte. Estas cifras no miden esfuerzo ni aceptación integral; DEC-08, DEC-10, la revisión de lecturas sensibles restantes y la preparación productiva siguen bloqueando producción.

| Área | Estado general | Qué se reconoce como realizado | Observación / pendiente principal | Seguimiento |
|---|---|---|---|---|
| Gestión y actividades iniciales | 100% declarado hasta actividad 37, con observaciones | Cronograma e hitos reportados por el equipo. | Adjuntar actas/entregables y acuerdos; separar cierre de actividad de validación del producto. | Sección 12. |
| Entorno local | Verificado en alcance acotado y Compose en ejecución al cierre de la suite | Evidencias históricas: migración v12 aplicada/verificada el 03-11-2026. El código vigente exige esquema 26; la BD Compose de desarrollo reportó v26 en verificación de solo lectura. El 29-11, las 20 pruebas inicialmente fallidas pasaron focalizadamente y la suite completa posterior pasó 565/565 en PostgreSQL temporal. | Credenciales y configuración productiva siguen pendientes; la suite usa un fixture que sustituye `citext` y neutraliza `pg_trgm`. | RNF-REP-01, RNF-OPE-01; PT-03/09. |
| Consola ADMIN centralizada | Integrada y navegable | Ocho secciones bajo `/admin`, login y detalle agregado probados. | No se validaron todas las mutaciones ni estados de error desde navegador. | EV-01/05; PT-05/08. |
| Dashboard global | RF-DAS-01 IV/100%; RF-DAS-02 PAR | Contadores, acreditación y estados documentales con universos definidos; revisión visual de RF-DAS-01 confirmada. | Completar actividad y crecimiento de adopción de RF-DAS-02; reservar MRR/crecimiento comercial a Métricas SaaS. | RF-DAS-01/02; PT-07. |
| Gestión de empresas | Lectura validada; aprobación del registro verificada; rechazo/casos límite por validar | Listado y ficha agregada operativos. El registro queda pendiente y ADMIN puede aprobar; empresa y usuario inicial quedan aprobados y conservan rol `company`. | Validar rechazo, transiciones repetidas y auditoría; distinguir ficha agregada del detalle comercial, cuya conversión UF ya fue corregida. | RF-EMP-01/02, RF-MET-03; PT-02/08. |
| Buscador global | RF-BUS-01 IV (100%); RF-BUS-02 IV/P0 (100%) | Búsqueda confirmada por el usuario; autorización por categoría, detalle de empresa, concesiones y alcance de exportación ZIP cubiertos por pruebas focalizadas (83 aprobadas) y build frontend. | El listado global de administración de usuarios se sigue por RF-USU y no queda cubierto por RF-BUS-02. No se realizó recorrido manual de navegador. | RF-BUS-01/02; RF-USU; PT-04/05. |
| Métricas SaaS | Parcial; defecto UF corregido | Series e indicadores visibles. | Fecha/fuente UF, definiciones, datos demo y medición estimada de sesiones. | RF-MET-01/02/03; PT-02/07. |
| Salud de clientes | Parcial | Riesgos de acreditación, vencimientos y alertas. | Empresas sin usuarios habilitados, totales/paginación de bandeja e impacto por empresa no determinado. | RF-SAL-01; PT-06. |
| Sistemas, procesos e incidentes | RF-SAL-02 IV/100% local; RF-SAL-03 implementado con brechas de trazabilidad | Celery Beat despachó heartbeat y reportes por Redis; las sondas y thresholds locales tienen regresiones focalizadas; API, worker, Redis y PostgreSQL se detuvieron y recuperaron en Compose. El impacto por empresa no se atribuye sin vínculo verificable. | Azure Blob y SLA productivo no verificados; la trazabilidad correlacionada de incidentes y la asociación empresarial siguen pendientes en RF-SAL-03. Servicios locales detenidos tras validación. | RF-SAL-02/03; PT-02/06; VALIDACION_ACTUAL.md. |
| Usuarios y permisos | RF-USU-01 IV/100%; RF-USU-02 PAR/80% | Listado paginado, invitación por flujo de empresa, revocación/reactivación, cambios auditados y transferencia directa ADMIN a empresa aprobada. | RF-USU-02 mantiene validación pendiente de matriz, combinaciones e aislamiento; aceptación productiva fuera del cierre funcional. El esquema API vigente es 26. | RF-USU-01/02; PT-04/05. |
| Auditoría | Parcial; RF-AUD-01 al 90% | Mutaciones acordadas registradas según verificación del usuario y 71 pruebas aprobadas; queda comprobar anterior/nuevo en permisos/estados y pausa de procesos cuando corresponda. | Acceso sensible/descargas uniformes; retención, revisión histórica y aprobación de DEC-08 siguen pendientes en requisitos relacionados. | RF-AUD-01/02/03; PT-04; EV-09. |
| Seguridad y aislamiento | Parcial; RNF-SEG-01 IV/100% | El usuario confirmó roles separados, RLS efectivo con roles reales, denegaciones en el entorno destino, gestión externa de secretos y cumplimiento de la condición RLS de DEC-10. También confirmó el recorrido ADMIN de concesión temporal con auditoría. | Lecturas sensibles restantes y validación integral de RF-SEG-01/02/03; el Compose de desarrollo conserva rol elevado. | RF-SEG-01/02/03, RNF-SEG-01; PT-03/04. |
| Portal de empresa | Implementado en parte y con validación focalizada; RF-CLI-01 IV/100% y RF-CLI-08 IV/100% en sus alcances acordados | Registro, autenticación, recuperación, perfil, invitación/activación y operaciones relacionadas cuentan con evidencia focalizada; el build frontend pasó. El scheduling distribuido de reportes también se verificó en Compose. | La aceptación integral del portal y los recorridos visuales de todos los flujos no se declara cerrada. La configuración productiva del correo permanece fuera de RF-CLI-01. No implica nueva obligación de reconstrucción del portal. | RF-CLI-01 a RF-CLI-09; PT-08; VALIDACION_ACTUAL.md. |
| Datos demo para verificación | Seed idempotente aplicado a la base local de desarrollo el 28-11-2026 | Mínimo 30 empresas demo con operaciones; cohorte sintética que calcula NRR 110,00% y LTV/CAC 365,9× con CAC $500.000 y margen 80%. Prueba temporal 1/1 y respuesta actual de API comprobada. | Datos y supuestos sintéticos; no representan clientes, resultados comerciales ni producción. El seed está bloqueado en producción. | RNF-VAL-01; EV-09; VALIDACION_ACTUAL.md. |
| Pruebas y calidad | Suite backend completa posterior a correcciones aprobada; aceptación integral pendiente | 565/565 en PostgreSQL temporal (29-11), 1 warning; 41/41 en esquema y respaldos en el corte anterior. | El fixture sustituye `citext` y neutraliza `pg_trgm`; siguen pendientes extensiones reales, automatización reproducible y cobertura integral de fallo/recuperación. | RNF-VAL-01; PT-01/02/09; VALIDACION_ACTUAL.md. |
| Rendimiento | RNF-PER-01 IV/100% para la carga local acordada | Siete rutas, 100 solicitudes por ruta, concurrencia máxima 10, p95 ≤ 729,5 ms y cero errores. | No constituye SLA ni certificación de producción. | RNF-PER-01; VALIDACION_ACTUAL.md. |
| Documentación y alcance | Actualizada al 29-11; SRS v1.32 | Registra la suite backend completa 565/565 y sus límites, evidencia local de recuperación y cierres funcionales acotados, incluido RF-CLI-01. | Aceptación integral del sistema y bloqueadores de producción siguen pendientes. | DEC-01 a DEC-14; PT-01 a PT-09. |
| Entrega productiva y aceptación final | Pendiente de validar | Base local funcional disponible; suite backend completa aprobada en entorno temporal. | Seguridad, privacidad/retención, continuidad productiva y aceptación del cliente todavía no acreditadas. | RNF-REC-01, RNF-VAL-01; PT-09 y actividad 107. |

**Avance del des informado:** 26,73% real acumulado en la actividad 37. Se conserva como dato de gestión suministrado; no se interpreta como porcentaje de requisitos validados. No se modifica el 100% declarado de las actividades iniciales ni se asigna avance a celdas vacías. Las correcciones pendientes siguen abiertas en el SRS y en el plan de trabajo. La suite backend completa aprobada el 01-10-2026 acredita la regresión ejecutada, no sustituye criterios de aceptación, despliegue productivo ni aceptación del cliente.
