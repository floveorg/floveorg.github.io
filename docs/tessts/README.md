# tessts — grandes diagramas de FloveSlides26-8 en Excalidraw

Tres reproducciones exactas y seis reconstrucciones interpretativas de
`FloveSlides26-8.pdf` (683 diapositivas). Las exactas conservan la geometría y
las líneas base de texto del PDF; las seis restantes se recomponen para editar,
sin pretender ser un calco pixel a pixel.

Abrir `index.html` en el navegador. Cada tarjeta amplía el diagrama, permite
comparar con la página original y descargar el maestro `.excalidraw`.

## Reproducciones exactas (3)

Estas tres se reconstruyeron con la geometría del ODP y las líneas base de texto
del PDF. El deslizador de cada tarjeta superpone la reproducción y la página
original para comprobarlas.

| Página | Diagrama | Reproducción editable | Versión exacta |
|---|---|---|---|
| 142 | Lineal, enlace, centroide y ciclo | `exacta-142-confluencial.excalidraw` | `exacta-142-confluencial-exacto.excalidraw` |
| 352 | Los picos de la vida | `exacta-352-picos-de-la-vida.excalidraw` | `exacta-352-picos-de-la-vida-exacto.excalidraw` |
| 383 | Vida y fertilidad | `exacta-383-fertilidad.excalidraw` | `exacta-383-fertilidad-exacto.excalidraw` |

Cada una tiene también `-recon.svg` (reproducción), `-original.svg` (página
vectorial del PDF) y `.png`. La versión «exacta» incrusta la página renderizada;
la editable usa formas y texto de Excalidraw.

## Reconstrucciones interpretativas (6)

| Archivo | Diagrama | Diapositiva de origen |
|---|---|---|
| `01-paradigmas.excalidraw` | Los cinco paradigmas: formal, difuso, confluente, holista, fractal | 206 |
| `02-ciclo-confluencia.excalidraw` | Lineal, enlace, centroide y ciclo | 142 |
| `03-picos-de-la-vida.excalidraw` | Génesis → zigoto → nacimiento → madurez → muerte | 352 |
| `04-taxonomia-y-campos.excalidraw` | De la partícula al universo y el campo que la estudia | 4–6 |
| `05-eslabones-perdidos.excalidraw` | Pasado incierto, presente cierto, futuro incierto | 44 |
| `06-particulas.excalidraw` | Bosones, leptones y nucleones | 303 |

Cada diagrama tiene su maestro editable (`.excalidraw`) y su previsualización
estática (`.svg`). El HTML usa los SVG y enlaza los maestros; no hay dependencias
externas ni CDN.

## Fuente

`Pictures/backup/floveall/Packs/FloveSlides26-8.pdf` /
`FloveSlides26-8.odp`. La geometría y los textos se extrajeron del `content.xml`
del ODP.
