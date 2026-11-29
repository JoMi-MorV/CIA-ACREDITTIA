# Cronograma simplificado de 2 semanas

**Fecha de corte:** 4 de noviembre de 2026  
**Horizonte:** 5 al 19 de noviembre de 2026  
**Objetivo:** cerrar los bloqueadores críticos e preparar una decisión GO/NO-GO.

Este plan representa la primera fase de cierre. No sustituye las validaciones
pendientes de recuperación real, privacidad o infraestructura que requieran más
tiempo. El estado final esperado al término es **condicional NO-GO** hasta
completar la evidencia real.

### Actualización de regresión backend — 29 de noviembre de 2026

Tras corregir las 20 fallas de la primera corrida del 29-11, la revalidación
focalizada pasó 20/20 y la suite completa posterior pasó **565/565**, sin
fallos y con código de salida 0, en **8923,53 s (2 h 28 min 43 s)**; finalizó
aproximadamente a las **16:00 hora local** del 29-11. Se reportó 1 warning no
bloqueante de compatibilidad/deprecación Starlette/httpx. La prueba completa
usó PostgreSQL temporal; el fixture sustituye `citext` y neutraliza `pg_trgm`.
Esto cierra la actividad de repetir la regresión; no modifica el
NO-GO productivo ni acredita extensiones reales o aceptación integral.
El detalle está en [VALIDACION_ACTUAL.md](VALIDACION_ACTUAL.md).

### Actualización de recuperación — 19 de noviembre de 2026

Se acordaron RPO ≤24 h y RTO ≤30 min. La última restauración local en esquema 23
reportó RPO 13,659 s, RTO 7,815 s y `status=restored`. No se requiere una prueba
separada en staging para cerrar el alcance funcional local. La programación
diaria permanece pausada hasta configurar y habilitar el respaldo; el resultado
local no certifica producción ni recuperación ante pérdida total.

**Registro histórico del 19-11:** la suite backend completa pasó 526/526 en
1200.50 s sobre PostgreSQL temporal. La corrida posterior del 29-11 la
actualiza: 565/565 en 8923,53 s, código de salida 0 y un warning no bloqueante
Starlette/httpx; el fixture y los límites de producción se mantienen.

## Semana 1 — seguridad y evidencia técnica

### 5-6 de noviembre

| Actividad | Responsable | Resultado esperado |
|---|---|---|
| Inventariar vulnerabilidades de Next.js/PostCSS/source-map-js | Frontend + Seguridad | Lista exacta de versiones y compatibilidad |
| Confirmar responsables y disponibilidad de PostgreSQL real | DevOps + DBA | Ambiente y dueño asignados |

### 9-13 de noviembre

| Actividad | Responsable | Resultado esperado |
|---|---|---|
| Actualizar dependencias frontend vulnerables | Frontend | Manifest/lock actualizado |
| Ejecutar `npm ci` y `npm run build` | Frontend + QA | Build aprobado |
| Repetir `npm audit --omit=dev` | Seguridad | 0 críticas/altas o excepción aprobada |
| Completar mínimo privilegio en endpoints críticos | Backend + Seguridad | RF-SEG-02 integrado |
| Ejecutar pruebas negativas de acceso | Backend + QA | Sin acceso fuera de concesión |
| Preparar roles PostgreSQL mínimos y validar RLS | DBA + Seguridad | Roles sin privilegios excesivos |
| Documentar pendientes de DEC-08 | Privacidad + Legal | Borrador listo para aprobación |

## Semana 2 — recuperación, validación y decisión

### 16-19 de noviembre

| Actividad | Responsable | Resultado esperado |
|---|---|---|
| Aprobar RPO/RTO objetivo | Negocio + Operaciones | Valores firmados |
| Ejecutar una restauración real aislada | DBA + Operaciones | Base restaurada e íntegra |
| Medir tiempo de restauración y rollback | DBA + QA | Tiempo y resultados registrados |
| Validar consulta/exportación auditada | Backend + Auditoría | Eventos registrados |
| Ejecutar suite backend completa y Compose | QA + DevOps | Cumplido el 29-11: suite repetida con 565/565 aprobadas en PostgreSQL temporal; Compose de desarrollo siguió levantado. |
| Cerrar revisión de riesgos P0 | Seguridad + Dirección | Lista de riesgos y decisiones |
| Revisar cumplimiento de bloqueo legal DEC-08 | Legal + Privacidad | Aprobado o bloqueador formal |
| Reunión GO/NO-GO | Dirección + responsables | Decisión documentada |

## Criterio para avanzar

Solo puede considerarse GO si se cumplen los siguientes puntos:

1. Sin vulnerabilidades críticas o altas sin excepción formal.
2. Roles PostgreSQL y mínimo privilegio validados.
3. Auditoría de autenticación y operaciones sensibles disponible.
4. Privacidad/retención aprobadas por los responsables correspondientes.
5. Restauración real y rollback ejecutados exitosamente.
6. Suite backend y build frontend aprobados.
7. No existen credenciales demo ni secretos expuestos.

## Seguimiento diario

Durante las dos semanas, cada equipo debe informar diariamente:

- actividad completada;
- bloqueo actual;
- responsable siguiente;
- evidencia generada;
- fecha de cierre prevista.

## Estado esperado

Este cronograma puede mejorar la preparación técnica, pero un ciclo productivo
completo de respaldo y recuperación requerirá ejecución adicional. Mientras
falte restauración real, aprobación DEC-08 o infraestructura equivalente a
producción, la decisión debe permanecer **NO-GO**.