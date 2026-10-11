# Documentos intermedios (Markdown a PDF, sin ABNT)

La tesis es [LaTeX](https://www.latex-project.org/). Lo que la rodea (propuesta, actas de reuniones con el orientador, borradores, informes
de avance) es un *entregable intermedio* y **no** necesita seguir la ABNT. Escríbelos en Markdown dentro
de `thesis-toolkit/docs/` y expórtalos a PDF con la extensión **Markdown PDF** de [VS Code](https://code.visualstudio.com/)
([Markdown PDF](12-markdown-pdf.md)). Volver al [índice](README.md).

No pongas estos documentos en `thesis/content/` (eso es la tesis) ni les apliques formato ABNT.

## Lo que ya está configurado (`.vscode/settings.json`)

| Ajuste | Valor | Propósito |
| --- | --- | --- |
| `markdown-pdf.styles` | `thesis-toolkit/docs/templates/base.css` y `thesis/theme.css` (el tema de la institución) | diseño base, colores del tema |
| `displayHeaderFooter` | `true` | necesario para encabezado y pie |
| `headerTemplate` | nombre del archivo (izquierda), fecha de generación (derecha) | dice qué documento y cuándo; el título es el **nombre del archivo** |
| `footerTemplate` | "Entrega intermediária" y `página / total` | deja claro que no es la tesis |
| `margin.*` | 1,8 cm arriba y abajo, 2 cm a los lados | espacio para encabezado y pie |

## Estilos y temas

`thesis-toolkit/docs/templates/base.css` es el diseño (tipografía, títulos, tablas, código, citas,
cajas `.note` y `.warning`, `.page-break`); solo los colores son variables. **Hay un tema por
institución**, en `thesis-toolkit/templates/<...>/css/theme.css`: `abnt/generic` (gris neutro),
`poli-usp/pece/mba-software-engineering` (azul y dorado de la Poli-USP) y
`pucsp/computer-science` (azul y dorado del escudo de la universidad). `thesis/theme.css` es el tema **en uso**:
`make thesis:setup T=<plantilla>` copia en él el `css/theme.css` de la plantilla elegida (el
anterior va al backup, junto con `main.tex`), y `.vscode/settings.json` ya apunta a ese archivo.
Edita `thesis/theme.css` para ajustar los colores sin tocar el toolkit. Para crear un tema, copia
un `theme.css` y define las siete variables (`--accent`, `--accent-strong`, `--highlight`,
`--text`, `--muted-bg`, `--border`, `--note-bg`). `thesis-toolkit/docs/templates/proposal.md` es un esqueleto de propuesta de
tesis. Los documentos personales pueden quedarse en `thesis/.local/`, que [Git](https://git-scm.com/) ignora. `make thesis:lint:md` también
revisa estos archivos.
