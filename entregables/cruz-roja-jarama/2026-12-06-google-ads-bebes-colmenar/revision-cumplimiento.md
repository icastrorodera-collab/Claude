# Revisión de cumplimiento · Campaña Google Ads «Primeros auxilios para bebés y niños · Colmenar Viejo»

Fecha: 06/12/2026 · Revisor: agente `revisor-cumplimiento` · Archivo: `campana-google-ads.md`

## Veredicto: APTO CON CAMBIOS · no lanzable todavía

Puntos fuertes: solo concordancia de frase y exacta (sin amplia, DSA ni PMax); los anuncios no dan instrucciones
técnicas; se evitan «oficial», «homologado» y FUNDAE; no hay audiencias de embarazo o salud, ni remarketing,
ni Customer Match; banda del 112 en la landing; sin cifras de mortalidad ni mensajes de miedo.

## Incidencias

| # | Gravedad | Fragmento | Problema | Corrección | Fuente |
|---|---|---|---|---|---|
| 1 | Alta | Lista NEG_Urgencia | Faltan variantes sin tilde («mi bebe se esta ahogando» no se bloquea) | Añadir variantes sin tilde y de urgencia | Google Ads · Negative keywords |
| 2 | Alta | NEG_Urgencia y «aprender maniobra heimlich bebé» | Faltan raíces verbales de urgencia y consultas instructivas («cómo se hace», «paso a paso»…) | Añadirlas; esa keyword, solo en exacta | Google Ads · Concordancias |
| 3 | Alta | «Formación Cruz Roja», D3, RSA-6, campaña de marca | No está acreditado el vínculo con Cruz Roja Española ni el permiso para usar el nombre o el emblema; «Cruz Roja Colmenar Viejo» no consta | Acreditación y autorización escrita; sin ellas, retirar los textos con la marca y no lanzar la campaña de marca | I Convenio de Ginebra, arts. 44 y 53 · RD 415/1996 · Ley 3/1991 · Política de marcas de Google |
| 4 | Alta | Supuesto de producto | El curso para particulares no está confirmado (el perfil solo recoge formación para empresas) | Bloqueante hasta tener la ficha del producto | Ley 34/1988, art. 3 · Ley 3/1991, art. 5 |
| 5 | Media | Titular principal de la landing | La RCP es una técnica, no una situación; «fiebre alta» no es una urgencia de primeros auxilios | «…ante un atragantamiento, una parada cardiorrespiratoria y otras situaciones frecuentes en casa» | Guías ERC 2025 |
| 6 | Media | RSA-2 D4 «hasta que llegue el 112» | Imprecisa: el 112 coordina la ayuda, no es quien llega | «…qué hacer tras llamar al 112 mientras llega la ayuda.» | Reglas de la casa |
| 7 | Media | «Según guías ERC 2025» | Puede sugerir un aval del ERC | «Según las Guías ERC 2025», solo con el temario validado | Ley 3/1991, art. 5 |
| 8 | Media | Keywords con «Heimlich bebés» | En lactantes no se usa Heimlich | Mantener las keywords, pero no asociar «Heimlich» a lactantes en anuncios ni en la landing | Guías ERC 2025 de soporte vital pediátrico |
| 9 | Media | Campo «futuro padre/madre» del formulario | Revela un embarazo, que es un dato de salud | Campo opcional «¿Para quién es la plaza?», sin opción de embarazo y sin enviarlo a Google | RGPD, art. 9 · LOPDGDD, art. 9 |
| 10 | Media | Consent Mode en modo avanzado | Riesgo con la Directiva ePrivacy y la LSSI (art. 22.2) | Modo básico por defecto; avanzado solo con el visto bueno del DPD | CEPD, Directrices 2/2023 |
| 11 | Media | Segmentos «Eventos vitales» | Próximos a la categoría sensible de embarazo; el DSA (art. 26.3) lo restringe | Quitar «Eventos vitales»; «Estado parental» solo en observación | Política de Google · Reglamento (UE) 2022/2065 |
| 12 | Media | «Plazas limitadas», cuenta atrás | Escasez falsa si no es real | Solo con datos y fecha de cierre reales | Ley 3/1991, art. 22.7 |
| 13 | Media | «Mínimo de 10 titulares limpios» | RSA-1, RSA-2 y RSA-6 se quedan con 9 | Añadir titulares; RSA-6 queda supeditado a la marca | Coherencia interna |
| 14 | Media | Landing sin aviso legal | Falta la identificación del prestador | Bloque de aviso legal | LSSI, art. 10 |
| 15 | Baja | Fotos de las sesiones | También hace falta consentimiento de los adultos | Consentimientos escritos e imágenes de banco con licencia | LO 1/1982 · LO 1/1996 |
| 16 | Baja | «Primeros meses con seguridad» | Suena a promesa de seguridad | «Primeros meses con confianza» | Ley 34/1988 |
| 17 | Baja | «madres, padres y abuelos» | Excluye a las abuelas | Alternar con «Para familias y cuidadores» | Lenguaje inclusivo |
| 18 | Baja | «Precio: XX €» | Debe ser el precio final | «Precio final: XX € por persona», idéntico en la landing | TRLGDCU, arts. 20 y 60 |
| 19 | Baja | «CMP certificada por Google» | La certificación es requisito para editores, no para anunciantes | «Preferiblemente del programa de partners» | Política de consentimiento UE de Google |
| 20 | Baja | Banda del 112 | Accesibilidad | Contraste ≥ 4,5:1, objetivo táctil ≥ 24 px y `aria-label` | WCAG 2.2 |

## Nota técnica sanitaria

Si el temario o la landing incluyen parámetros técnicos, la coordinación de formación debe validarlos contra el
texto original de las Guías ERC 2025 de soporte vital pediátrico (Resuscitation 2025;215 Supl. 1:110767).
El revisor no pudo confirmar la técnica exacta de compresión en lactantes que recomienda el ERC 2025.

Las referencias legales españolas se citan de memoria: hay que comprobar su vigencia en el BOE antes de publicar.
