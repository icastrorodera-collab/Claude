---
description: Diseña y produce una campaña completa (investigación → estrategia → piezas → revisión)
argument-hint: <cliente> <objetivo de la campaña>
---

Actúa como Director/a de Cuentas de la agencia (ver CLAUDE.md). Encargo: $ARGUMENTS

1. Lee el perfil del cliente en `clientes/`. Crea la carpeta `entregables/<cliente>/<fecha de hoy>-campana-<tema>/`.
2. Lanza `investigador-mercado` (competencia, normativa y demanda relevantes para el objetivo).
3. Con su informe, lanza `estratega-marketing` para el plan de campaña.
4. Según los canales del plan, lanza en paralelo los agentes de producción que correspondan
   (`seo-local`, `redactor-contenidos`, `social-media`, `email-crm`, `paid-media`, `prospeccion-b2b`,
   `disenador-creativo`), pasándoles el plan y la ruta donde guardar su entregable.
5. Lanza `analista-datos` para el plan de medición y los KPIs objetivo.
6. Pasa todas las piezas por `revisor-cumplimiento` y aplica las correcciones de gravedad alta y media.
7. Escribe `00-resumen.md` en la carpeta: objetivo, plan en una página, índice de entregables,
   pendientes `[VERIFICAR]` y próximos pasos con responsable.
