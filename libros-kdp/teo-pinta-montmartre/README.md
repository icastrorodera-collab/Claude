# Teo pinta Montmartre · Libro para colorear (Amazon KDP, tapa blanda)

## Resumen
Libro infantil para colorear con historia, para niños y niñas de 4 a 8 años. Teo quiere ser artista.
Viaja con su mamá a París, recorre Montmartre y en cada lugar aprende una «lección de artista».

- **5 escenas de la historia.** Cada una ocupa una doble página: a la izquierda, el texto y una actividad;
  a la derecha, la lámina para colorear.
  1. Las escaleras de Montmartre y el Sagrado Corazón: *mirar con atención*.
  2. La plaza de los pintores, con el señor Pierre: *mezclar colores*.
  3. La casita rosa: *todo se dibuja con formas sencillas*.
  4. El molino de la Galette: *equivocarse también es aprender*.
  5. El mirador al atardecer: *tu mirada es única*.
- **Páginas extra:** «Este libro pertenece a», «Mi obra maestra», una postal desde París, un «une los puntos»
  con la torre Eiffel, el diploma de Artista de Montmartre y «¡Fin!».
- **Total: 24 páginas**, el mínimo que admite KDP en tapa blanda.

## Archivos para subir a KDP
| Archivo | Qué es |
|---|---|
| `interior-teo-pinta-montmartre.pdf` | Interior: 24 páginas de 8,5 × 11 in, sin sangrado, en blanco y negro y con las fuentes incrustadas |
| `cubierta-teo-pinta-montmartre.pdf` | Cubierta completa a color (contracubierta + lomo + portada) de 17,304 × 11,25 in, con 0,125 in de sangrado |
| `vista-previa-cubierta.png` | Vista previa de la cubierta (no se sube) |
| `fuentes/` | Código que genera el libro: `bash fuentes/construir.sh` lo regenera |

## Configuración en KDP (tapa blanda)
- **Tinta y papel:** tinta negra y papel blanco.
- **Tamaño de corte:** 8,5 × 11 in (21,59 × 27,94 cm).
- **Sangrado:** sin sangrado.
- **Acabado de la cubierta:** mate (recomendado) o brillo.
- **Lomo:** 0,054 in. KDP no permite texto en el lomo con menos de 79 páginas, así que va sin texto.
- **Código de barras:** KDP lo coloca él mismo abajo a la derecha de la contracubierta. Esa zona ya está libre.
- **Si cambia el número de páginas,** cambian el lomo y el ancho de la cubierta. Hay que ajustar `PAGINAS`
  en `fuentes/libro.py` y el ancho en `fuentes/construir.sh`.

## Ficha del libro (metadatos)
- **Idioma:** español.
- **Título:** Teo pinta Montmartre.
- **Subtítulo:** Una aventura de arte en París. Libro para colorear para niños de 4 a 8 años.
- **Autor/a:** [VERIFICAR: tu nombre o seudónimo].
- **Descripción:**
  > Teo tiene un sueño: quiere ser artista. Un día viaja con su mamá a París y recorre las calles de
  > Montmartre: sube sus escaleras, conoce a los pintores de la plaza, dibuja una casita rosa, persigue
  > su dibujo junto al molino y, al atardecer, pinta su primer cuadro.
  >
  > En cada lugar, Teo aprende una lección de artista: mirar con atención, mezclar colores, dibujar con
  > formas, no rendirse y pintar con el corazón.
  >
  > Incluye: 5 escenas para colorear con su historia · 5 lecciones de artista con actividades ·
  > «Mi obra maestra», una postal desde París y «une los puntos» · diploma de Artista de Montmartre.
  > Las láminas llevan el reverso en blanco para que los colores no traspasen.
- **Palabras clave (7):**
  1. libro para colorear niños
  2. París para niños
  3. cuento infantil arte
  4. aprender a dibujar niños 4 a 8 años
  5. Montmartre
  6. regalo niño artista
  7. actividades infantiles viaje
- **Categorías sugeridas:**
  - Libros infantiles > Actividades > Colorear.
  - Libros infantiles > Arte > Dibujo.
  - Libros infantiles > Viajes > Europa.
- **Edad:** de 4 a 8 años.
- **Contenido para adultos:** no.

## Pendientes [VERIFICAR] antes de publicar
- [VERIFICAR: nombre del autor/a. Se escribe en la ficha de KDP y, si se quiere en la portada, en `AUTOR` dentro de `fuentes/libro.py`.]
- [VERIFICAR: declaración de contenido generado por IA. KDP pregunta si el texto y las imágenes se han creado
  con IA. Este libro se ha hecho con ayuda de IA y hay que declararlo así.]
- [VERIFICAR: precio. KDP calcula el coste de impresión al subir el libro. Fija el precio después de verlo.]
- [VERIFICAR: pedir una prueba impresa (*proof copy*) y revisarla antes de publicar.]
