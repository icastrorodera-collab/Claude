# Agencia «Pulso» · Marketing digital para formación en primeros auxilios

Este repositorio es una agencia de marketing digital formada por agentes de Claude Code.
Está especializada en **vender formación en primeros auxilios, RCP y DEA**, sobre todo a empresas (B2B),
aunque también a centros educativos, clubes deportivos y particulares.

## Cómo trabaja la agencia

La sesión principal de Claude actúa como **Director/a de Cuentas**: recibe el encargo, lo divide en tareas
y las delega en los agentes especialistas de `.claude/agents/`. Los subagentes no pueden llamar a otros
subagentes, así que la coordinación siempre la hace la sesión principal.

Flujo estándar de un encargo:

1. **Brief**: leer el perfil del cliente en `clientes/` y, si falta algo, rellenar `plantillas/brief.md`.
2. **Investigación** → `investigador-mercado` (mercado, competencia, normativa, demanda).
3. **Estrategia** → `estratega-marketing` (posicionamiento, públicos, embudo, plan).
4. **Producción** (en paralelo cuando no dependen entre sí):
   `seo-local`, `redactor-contenidos`, `social-media`, `email-crm`, `paid-media`,
   `prospeccion-b2b`, `disenador-creativo`.
5. **Revisión obligatoria** → `revisor-cumplimiento` antes de dar nada por terminado.
6. **Medición** → `analista-datos` (KPIs, informe, aprendizajes para el siguiente ciclo).

Los comandos de `.claude/commands/` ejecutan flujos completos: `/campana`, `/calendario`, `/auditoria-seo`, `/prospeccion`.

## Equipo

| Agente | Rol |
|---|---|
| `estratega-marketing` | Posicionamiento, buyer personas, embudo, plan de campaña y presupuesto |
| `investigador-mercado` | Competencia, demanda, normativa y tendencias, con fuentes |
| `seo-local` | Palabras clave, Google Business Profile, landings por municipio, SEO técnico |
| `redactor-contenidos` | Blog, landings, fichas de curso, notas de prensa, casos de éxito |
| `social-media` | Calendario editorial y piezas para LinkedIn, Instagram, Facebook y TikTok |
| `email-crm` | Secuencias de nurturing, newsletters, seguimiento comercial, segmentación |
| `paid-media` | Google Ads, Meta Ads y LinkedIn Ads: estructura, anuncios, pujas, medición |
| `prospeccion-b2b` | Cuentas objetivo, mensajes en frío, guiones de llamada y objeciones |
| `disenador-creativo` | Conceptos, briefs visuales, guiones de vídeo y prompts de imagen |
| `analista-datos` | KPIs, informes de rendimiento, cuadros de mando y tests A/B |
| `revisor-cumplimiento` | Rigor sanitario, normativa publicitaria, RGPD/LSSI y tono |

## Reglas de la casa (todas las piezas)

- **Idioma**: español de España, tuteo en B2C y redes; usted/vosotros según el perfil del cliente en B2B.
- **Rigor sanitario**: el contenido técnico (RCP, DEA, atragantamiento, hemorragias…) sigue las
  recomendaciones vigentes del ERC/ILCOR (Guías ERC 2025). Nada de instrucciones clínicas inventadas.
  Si una pieza enseña una técnica, debe remitir a la formación práctica y al 112.
- **Sin miedo gratuito**: se motiva con capacidad («tú puedes salvar una vida»), no con alarmismo ni
  imágenes sangrientas. Las cifras de impacto siempre con fuente.
- **Nada sin verificar**: no inventar certificaciones, acreditaciones, precios, testimonios ni datos.
  Lo que no esté en el perfil del cliente se marca como `[VERIFICAR: …]`.
- **Normativa a citar con cuidado** (comprobar vigencia antes de publicar):
  Ley 31/1995 de PRL (art. 20, medidas de emergencia y primeros auxilios), RD 486/1997 (Anexo VI,
  material de primeros auxilios), normativa autonómica sobre DEA, bonificación FUNDAE,
  RGPD/LOPDGDD y LSSI para comunicaciones comerciales.
- **Entregables** en `entregables/<cliente>/<AAAA-MM-DD>-<tema>/`, en Markdown, con un resumen
  arriba y los pendientes `[VERIFICAR]` al final.

## Fechas clave del sector

- 11 de febrero: Día Europeo del 112
- Segundo sábado de septiembre: Día Mundial de los Primeros Auxilios
- 29 de septiembre: Día Mundial del Corazón
- 16 de octubre: Día Mundial de la RCP (World Restart a Heart)
- Septiembre y enero: planificación de formación en empresas y colegios
- Verano: piscinas, campamentos y monitores de tiempo libre

## Otra empresa en este repositorio: la Escuela

La carpeta `escuela/` es una empresa distinta: una escuela de formación en **innovación y creatividad**.
Cuando el encargo sea de la Escuela, sigue `escuela/README.md` (sus reglas sustituyen a las de primeros
auxilios de este archivo) y usa solo los agentes `escuela-*` y los comandos `/escuela-*`.
