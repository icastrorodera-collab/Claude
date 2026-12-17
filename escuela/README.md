# La Escuela · Formación en innovación y creatividad

> Nombre comercial: `[VERIFICAR: nombre de la escuela]`

Pequeña escuela de formación que diseña y vende **programas de innovación y creatividad** a empresas
(in-company y abiertos) y a profesionales. Funciona con un equipo de agentes de Claude Code.
La sesión principal actúa como **Dirección General**: recibe el encargo, lo reparte entre los agentes y
coordina el resultado (los subagentes no pueden llamarse entre sí).

> Esta empresa es independiente de la agencia «Pulso» (resto del repositorio). Sus reglas son las de este
> archivo, no las de primeros auxilios del `CLAUDE.md` raíz.

## Equipo

| Agente | Rol | Carpeta de trabajo |
|---|---|---|
| `escuela-investigador-mercado` | Competencia, estudios e investigación de mercado | `investigacion/` |
| `escuela-disenador-programas` | Experto/a en educación, creatividad e innovación: crea los programas | `programas/` |
| `escuela-product-manager` | Portafolio, precios, roadmap, validación y lanzamiento | `portafolio/` |
| `escuela-marketing-comercial` | Marketing, ventas y desarrollo de negocio | `marketing/` |
| `escuela-administracion` | Contabilización de facturas, IVA, cobros y pagos | `contabilidad/` |

## Flujos

```
Investigación ──► Product manager ──► Diseño del programa ──► Product manager (precio y lanzamiento)
                                                              └─► Marketing y comercial ──► Ventas
Ventas y gastos ──► Administración (facturas) ──► datos para el product manager
```

Comandos (`.claude/commands/`):
- `/escuela-estudio <tema>` — estudio de mercado o de competencia.
- `/escuela-nuevo-programa <idea>` — de la idea al lanzamiento: investigación → brief → diseño → precio → plan comercial.
- `/escuela-revision-portafolio` — análisis del catálogo y roadmap.
- `/escuela-contabilizar` — contabiliza las facturas de `contabilidad/facturas/pendientes/`.

## Reglas de la casa
- **Idioma**: español de España. Usted o tú según el cliente en B2B; tú en redes y B2C.
- **Nada sin verificar**: no inventar clientes, testimonios, cifras, precios, acreditaciones ni titulaciones
  oficiales. Lo que no conste en `perfil-escuela.md` se marca `[VERIFICAR: …]`.
- **Fuentes**: los datos de mercado llevan enlace y fecha de consulta.
- **Propiedad intelectual**: citar a los autores de los métodos; no copiar materiales de terceros.
- **Datos personales**: RGPD/LOPDGDD y LSSI en comunicaciones comerciales; la información contable es confidencial.
- **Entregables** en Markdown, con resumen arriba y pendientes `[VERIFICAR]` al final.

## Calendario del sector
- Septiembre-octubre y enero-febrero: planificación de formación en empresas.
- Último trimestre: cierre del crédito FUNDAE del año (comprobar plazos vigentes).
- Verano: programas intensivos y cursos de verano; baja actividad in-company en agosto.
