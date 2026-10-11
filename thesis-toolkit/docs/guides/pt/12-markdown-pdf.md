# Usando a extensão Markdown PDF

Como transformar um Markdown de `thesis-toolkit/docs/` (proposta, ata, relatório) em PDF com a extensão
[`yzane.markdown-pdf`](https://marketplace.visualstudio.com/items?itemName=yzane.markdown-pdf)
do [VS Code](https://code.visualstudio.com/) ([referência completa](https://github.com/yzane/vscode-markdown-pdf)). Serve
para *entregas intermediárias* sem ABNT; a monografia é compilada com [LaTeX](https://www.latex-project.org/). A
organização das pastas está em [documentos intermediários](11-intermediate-docs.md).
Voltar ao [índice](README.md).

## 1. Instalar

Abra o projeto no VS Code e aceite as extensões recomendadas (`.vscode/extensions.json`).
Ou instale à mão: Extensões (Ctrl+Shift+X), procure `markdown-pdf`, autor **yzane**.

A primeira exportação baixa um [Chromium](https://www.chromium.org/), que é quem gera o PDF. Precisa de internet uma
vez. A extensão prefere um Chrome, Edge ou Chromium já instalado. Se o download for
bloqueado, instale o Chrome ou informe o caminho em `markdown-pdf.executablePath`.

## 2. Exportar

1. Abra o `.md` (por exemplo, uma cópia de `thesis-toolkit/docs/templates/proposal.md`).
2. Ctrl+Shift+P, digite **Markdown PDF: Export (pdf)** e Enter. Ou use o botão direito
   no editor.
3. O PDF aparece ao lado do Markdown, com o mesmo nome.

Outros comandos: *Export (html)*, *(png)*, *(jpeg)*, *(all)*. *Output Diagnostics*
imprime o ambiente, útil num relato de bug. Para exportar a cada salvamento:
`"markdown-pdf.convertOnSave": true`. Para mandar os PDFs a outra pasta:
`markdown-pdf.outputDirectory`.

Para reduzir o tamanho do PDF exportado, rode `make thesis:optimize` ([compilação e
CI](10-build-and-ci.md#tamanho-do-pdf-ghostscript)): ele otimiza todos os PDFs de `thesis-toolkit/docs/`.

## 3. O que o projeto configura

Tudo em `.vscode/settings.json`:

| Configuração | Valor | Efeito |
| --- | --- | --- |
| `markdown-pdf.styles` | `thesis-toolkit/docs/templates/base.css` e `thesis/theme.css` (o tema da instituição) | layout da base, cores do tema |
| `markdown-pdf.includeDefaultStyles` | `true` | mantém o CSS padrão da extensão por baixo |
| `markdown-pdf.displayHeaderFooter` | `true` | necessário para cabeçalho e rodapé |
| `markdown-pdf.headerTemplate` | nome do arquivo e data | identifica o documento |
| `markdown-pdf.footerTemplate` | "Entrega intermediária" e `página / total` | marca como entrega intermediária |
| `markdown-pdf.margin.*` | 1,8 cm em cima e embaixo, 2 cm nas laterais | espaço para cabeçalho e rodapé |
| `markdown-pdf.format` e `quality` | A4 e 100 | |
| `markdown-pdf.mermaidServer` | script em CDN | desenha [Mermaid](https://mermaid.js.org/) (precisa de internet) |

### Marcadores do cabeçalho e do rodapé

Os modelos são strings HTML. Disponíveis: `<span class='title'></span>` (o **nome do
arquivo**, não o primeiro título), `<span class='date'></span>`,
`<span class='pageNumber'></span>`, `<span class='totalPages'></span>`, e `%%ISO-DATE%%` e
`%%ISO-TIME%%` da extensão. Edite as strings em `settings.json` para pôr o nome do
projeto ou "RASCUNHO". Como o título é o nome do arquivo, use nomes claros
(`proposta-v2.md`).

### Estilos e temas

`base.css` é o layout; as cores vêm de `thesis/theme.css`, carregado depois: uma cópia do
`css/theme.css` do template (o `make thesis:setup` faz a cópia). Para ajustar, edite
`thesis/theme.css`. Para criar um tema, copie um e defina as sete variáveis (`--accent`, `--accent-strong`,
`--highlight`, `--text`, `--muted-bg`, `--border`, `--note-bg`). Os caminhos são
relativos ao workspace.

## 4. Dicas de escrita

- **Quebra de página:** `<div class="page"></div>` (classe da extensão) ou
  `<div class="page-break"></div>` (do `base.css`).
- **Caixas:** `<div class="note">...</div>` e `<div class="warning">...</div>`.
- **Diagramas:** um bloco com a linguagem `mermaid` é desenhado; `plantuml` também. Veja
  [mermaid.js.org](https://mermaid.js.org/).
- **Matemática:** `$a^2 + b^2 = c^2$` no texto e `$$ ... $$` em destaque.
- **Tabelas, código e citações** pegam o tema; o realce segue `markdown-pdf.highlight`.
- O HTML cru é filtrado: fique no Markdown e nas classes acima.

## 5. Problemas

| Sintoma | Causa e solução |
| --- | --- |
| A exportação trava na primeira vez | O Chromium está baixando ou o download foi bloqueado. Confira conexão e proxy, ou instale o Chrome e defina `markdown-pdf.executablePath` |
| Cabeçalho e rodapé não aparecem | `displayHeaderFooter` precisa ser `true` e as margens precisam deixar espaço |
| Mermaid aparece como código | Sem internet para o `mermaidServer`. Conecte e exporte de novo |
| Cores ou layout não aplicados | Confira os caminhos de `markdown-pdf.styles` e se abriu a pasta como workspace |
| Título do cabeçalho errado | É o nome do arquivo. Renomeie |
| Quebras de página ruins | Acrescente `<div class="page"></div>` |

## 6. Veja também

- [documentos intermediários](11-intermediate-docs.md): quando usar Markdown em vez de
  LaTeX;
- `make thesis:lint:md` confere os arquivos Markdown antes de exportar
  ([compilação e CI](10-build-and-ci.md)).
