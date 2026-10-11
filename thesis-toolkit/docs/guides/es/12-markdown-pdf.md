# Usar la extensión Markdown PDF

Cómo convertir un archivo Markdown de `thesis-toolkit/docs/` (propuesta, acta, informe) a PDF con la extensión de [VS Code](https://code.visualstudio.com/)
[`yzane.markdown-pdf`](https://marketplace.visualstudio.com/items?itemName=yzane.markdown-pdf). Sirve para
*entregables intermedios* sin ABNT; la tesis se compila con [LaTeX](https://www.latex-project.org/). Mira
[documentos intermedios](11-intermediate-docs.md). Volver al [índice](README.md).

## 1. Instalar

Abre el proyecto en VS Code y acepta las extensiones recomendadas (`.vscode/extensions.json`), o instala
a mano: Extensiones (Ctrl+Shift+X), busca `markdown-pdf`, autor **yzane**. La primera exportación
descarga un [Chromium](https://www.chromium.org/) (necesita internet una vez); la extensión prefiere un Chrome, Edge o Chromium ya
instalado. Si la descarga está bloqueada, instala Chrome y define `markdown-pdf.executablePath`.

## 2. Exportar

Abre el `.md`, pulsa Ctrl+Shift+P, escribe **Markdown PDF: Export (pdf)** y Enter. El PDF aparece junto al
archivo Markdown. Para exportar en cada guardado: `"markdown-pdf.convertOnSave": true`. Para reducir el
PDF después, ejecuta `make thesis:optimize`.

## 3. Lo que configura el proyecto (`.vscode/settings.json`)

`markdown-pdf.styles` (`base.css` y un tema), `displayHeaderFooter` (`true`), `headerTemplate` (nombre del
archivo y fecha), `footerTemplate` ("Entrega intermediária" y números de página), márgenes, formato A4,
calidad 100 y `mermaidServer` (dibuja [Mermaid](https://mermaid.js.org/); necesita internet). Las plantillas de encabezado y pie son
cadenas HTML con `<span class='title'></span>` (el **nombre del archivo**), `<span class='date'></span>`,
`<span class='pageNumber'></span>`, `<span class='totalPages'></span>`.

## 4. Consejos de escritura

Salto de página: `<div class="page"></div>` o `<div class="page-break"></div>`. Cajas:
`<div class="note">...</div>` y `<div class="warning">...</div>`. Un bloque con el lenguaje `mermaid` se
dibuja como diagrama. Matemáticas: `$a^2 + b^2 = c^2$`; `$$ ... $$` para ecuaciones destacadas.

## 5. Problemas

| Síntoma | Causa y solución |
| --- | --- |
| La exportación se cuelga la primera vez | Chromium se está descargando o está bloqueado. Revisa conexión y proxy, o instala Chrome y define `executablePath` |
| Sin encabezado ni pie | `displayHeaderFooter` debe ser `true` y los márgenes deben dejar espacio |
| Mermaid aparece como código | Sin internet para `mermaidServer` |
| Título de encabezado equivocado | Es el nombre del archivo. Renombra el archivo |
