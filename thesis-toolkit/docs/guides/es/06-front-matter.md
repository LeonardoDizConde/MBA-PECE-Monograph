# Elementos pretextuales

Todo lo que va antes de la introducción (Directrices de la USP, sección 3.1.2.1). Cada elemento vive en
`thesis/content/front-matter/` o se genera a partir de los metadatos de `.env` ([metadatos](05-metadata-env.md)).
Volver al [índice](README.md).

## Portada y hoja de rostro

[abnTeX2](https://www.abntex.net.br/) genera ambas desde `.env`. La hoja de rostro estándar fue reemplazada en `thesis-toolkit/latex/components/front-matter/front-page.tex`
porque faltaban dos ítems obligatorios: la versión y el área de concentración. El bloque con la
naturaleza del trabajo (tipo, objetivo, institución, área, orientador) empieza a mitad de página y llega
hasta el margen derecho. La portada muestra autor, título, ciudad y año. Una plantilla puede traer su
propia portada y hoja de rostro (la de la PUC-SP lo hace).

### "Versión original"

La hoja de rostro debe decir si la copia es la **original** (depositada para la defensa) o la
**corregida** (copia final tras las correcciones de la banca; reemplaza la fe de erratas opcional, no uses
ambas). Define `VERSION="Original"` (predeterminado) o `"Corrigida"` en `.env`.

## Reverso de la hoja de rostro

`CatalogCard.tex`. En diseño de impresión queda en el reverso de la hoja de rostro; en digital, justo
después. La ficha catalográfica debe venir de la biblioteca de tu facultad: el archivo es un marcador.
Incluye el texto de autorización de reproducción (o un aviso Creative Commons). Algunas plantillas
prescinden de ella.

## Hoja de aprobación

`ApprovalSheet.tex`, con las etiquetas del modelo de las directrices: "Nome" (nombre), "Título",
naturaleza del trabajo, "Aprovado em" (aprobado el) y "Banca Examinadora" (tribunal examinador) con
nombre, institución y veredicto por miembro. Deja fecha, nombres e instituciones en blanco hasta la
defensa. Algunas plantillas prescinden de ella (`\tplapprovalfalse`).

## Dedicatoria y epígrafe

Opcionales, cada uno en su página y **sin** títulos. El epígrafe es una cita directa: su fuente va en las
referencias.

## Agradecimientos

Opcionales. Si CAPES o FAPESP financiaron el trabajo, el texto exacto de la sección 3.1.2.1.6 es
**obligatorio**; el fragmento comentado en `Acknowledgements.tex` ya lo trae.

## Resumen (Resumo y Abstract)

Obligatorio, en portugués y en inglés: un solo párrafo de 150 a 500 palabras (objetivos, métodos,
resultados, conclusiones); precedido por la referencia del documento (las plantillas pueden desactivarlo);
`Palavras-chave:` / `Keywords:` seguido de términos (`\palavraschave{a, b, c}`).

## Listas e índice

Las listas son opcionales y recomendadas desde 5 ítems del mismo tipo: figuras, tablas, cuadros, siglas,
símbolos. Están comentadas en `thesis/main.tex`; activa las que necesites. El índice (*sumário*) es obligatorio,
repite la numeración y el resalte de los títulos y es el último elemento pretextual.
