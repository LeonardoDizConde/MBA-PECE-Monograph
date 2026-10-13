# Testes de conformidade e releases

Duas ferramentas para entregar com segurança: testes que medem o **PDF pronto** contra as
regras da ABNT, e uma pipeline que transforma uma tag [Git](https://git-scm.com/) em release compactada.
Voltar ao [índice](README.md).

## Por que testar o PDF, e não o código

Você pode escrever o `.tex` certo e ainda assim gerar um PDF errado: uma margem estoura,
o [Ghostscript](https://www.ghostscript.com/) apaga os metadados, um título perde o negrito. O teste olha o resultado que
vai para a banca. É a vantagem de um processo reprodutível: a mesma regra roda a cada
compilação, sem depender de alguém conferir à mão.

## Quando os testes bloqueiam e quando não

| Onde | Os testes... | Por quê |
| --- | --- | --- |
| `make thesis:build:main` e `make thesis:build:all` | não rodam | gerar o PDF tem que ser rápido e funcionar sempre |
| `make thesis:test:pdf` | rodam e mostram o relatório | você decide quando conferir |
| Thesis: Build PDF ([GitHub](https://github.com/), sob demanda ou em pull request) | rodam e mostram o relatório, **sem bloquear** | o PDF já está no artefato; uma regra reprovada vira aviso |
| Release (tag `v*`) | rodam e **bloqueiam** | uma versão publicada precisa estar conforme; se falhar, não há release |

## Rodar os testes

```bash
make thesis:install:test     # uma vez: pytest e PyMuPDF (precisa de Python)
make thesis:build:main      # gera o PDF em thesis/output/
make thesis:test:pdf         # testa só o PDF mais recente do template escolhido no main.tex e imprime o relatório
make thesis:test:pdf PDF=thesis/output/meu.pdf
make thesis:test:examples    # só as regras que valem para qualquer página, nos exemplos
make thesis:compose:test     # o mesmo, dentro do Docker Compose, sem instalar nada
```

Os testes são em [Python](https://www.python.org/) mesmo quando você compila com o shell. Estão em
`thesis-toolkit/tests/`. O `run.py` roda o [pytest](https://docs.pytest.org/), grava o resultado e imprime o
relatório; os arquivos ficam em `thesis/.cache/test-report/` (`report.md` e `ctrf.json`).

## O relatório

O relatório mostra, em Markdown, uma **tabela-resumo por suíte**, a lista de testes de cada
arquivo escritos como frases **"Dado, quando, então"** com a norma ao lado, e a mensagem de
cada falha numa seção recolhível. No GitHub ele aparece no resumo da execução e, em pull request, **como
comentário** na conversa (atualizado a cada push, como no `../leonidas-place`); na release,
no texto e como arquivo `TEST-REPORT.md`. Exemplo:

| Suíte | Testes | Passou | Falhou | Pulou |
|---|---|---|---|---|
| ✅ Formato da página | 7 | 7 | 0 | 0 |
| ✅ Estrutura da monografia | 11 | 9 | 0 | 2 |

| Teste | Norma | Resultado |
|---|---|---|
| Dado a monografia, quando medimos as margens do texto, então esquerda e superior têm 3 cm e direita e inferior 2 cm | Seção 2.2 | ✅ |

O formato do arquivo de resultado é o **[CTRF](https://ctrf.io/)** (JSON simples, comum a várias ferramentas de
teste), gravado por `tests/ctrf_plugin.py`. O `report.py` o transforma em Markdown.

## O que é verificado

Fonte das regras: [requisitos das Diretrizes](../../reference/guidelines-requirements.md).
Cada teste tem nome `test_given_..._when_..._then_...` e uma docstring com a frase em
português, que é a fonte desta tabela.

<!-- rules:start (gerado por thesis-toolkit/tests/rules_table.py) -->

| Regra | Norma | Arquivo |
| --- | --- | --- |
| Dado qualquer página, quando medimos o papel, então ele é A4 (21 x 29,7 cm) | Seção 2.2 | `test_layout.py` |
| Dado a monografia, quando medimos as margens do texto, então esquerda e superior têm 3 cm e direita e inferior 2 cm | Seção 2.2 | `test_layout.py` |
| Dado uma página numerada, quando localizamos o número, então ele está no canto superior direito | Seção 2.2.2 | `test_layout.py` |
| Dado o PDF, quando listamos as fontes, então todas estão embutidas no arquivo | depósito digital | `test_layout.py` |
| Dado o PDF, quando lemos os tamanhos de fonte, então nada fica abaixo de 10 pt (exceto a marca de nota de rodapé) | Seção 2.2 | `test_layout.py` |
| Dado o PDF, quando achamos o tamanho predominante, então o texto corrente é 12 pt | Seção 2.2 | `test_layout.py` |
| Dado linhas de corpo consecutivas, quando medimos a entrelinha, então ela é 1,5 | Seção 2.2.1 | `test_layout.py` |
| Dado o PDF final, quando lemos os metadados, então título e autor continuam presentes (o Ghostscript os apaga sem a opção 1.4) | pitfall do Ghostscript 10 | `test_document.py` |
| Dado os marcadores do PDF, quando listamos os elementos obrigatórios, então todos existem na ordem da norma | Seção 3.1 | `test_document.py` |
| Dado a parte pré-textual, quando olhamos antes da Introdução, então o Sumário é o último elemento | Seção 3.1.2.1.11 | `test_document.py` |
| Dado o Resumo e o Abstract, quando lemos as páginas, então ambos têm palavras-chave | Seções 3.1.2.1.8 e 3.1.2.1.9 | `test_document.py` |
| Dado o título do trabalho, quando checamos a caixa, então ele não está todo em maiúsculas | Seções 3.1.1.1-c e 3.1.2.1.1-b | `test_document.py` |
| Dado a monografia, quando lemos as cores do texto, então todo o texto é preto | Seção 2.2 | `test_document.py` |
| Dado as páginas pré-textuais, quando procuramos número, então nenhum é impresso | Seção 2.2.2 | `test_document.py` |
| Dado as páginas da Introdução ao fim, quando lemos os números impressos, então a sequência é contínua | Seção 2.2.2 | `test_document.py` |
| Dado cada capítulo, quando olhamos o título, então ele abre a página em negrito e caixa alta | Seção 2.2.1 e NBR 6024 | `test_document.py` |
| Dado os títulos numerados, quando lemos a ordem, então a numeração é progressiva (1, 1.1, 1.2, 2) | NBR 6024 | `test_document.py` |
| Dado as legendas de figuras, tabelas e quadros, quando olhamos abaixo, então cada uma tem Fonte | Seções 2.6 e 2.7 | `test_document.py` |

<!-- rules:end -->

Também há testes que não olham o PDF: `test_bpmn_render.py` (o desenhista de [BPMN](https://www.bpmn.org/)),
`test_checks_self.py` (as próprias verificações reprovam o que devem), `test_template_mains.py`,
`test_backups.py`, `test_menu.py` e `test_parity.py` (Python e shell fazem o mesmo).
A tabela acima é **gerada** das docstrings (`make thesis:docs:rules`); um teste falha se ela ficar velha.

Os testes da monografia inteira pulam sozinhos quando o PDF é uma página de exemplo. As
margens só valem para a monografia, porque as páginas de exemplo não seguem a geometria.

### Como as medidas são feitas

- **Entrelinha:** distância entre linhas de corpo consecutivas dividida pelo tamanho da
  fonte, esperada perto de 1,5 (faixa de 1,4 a 1,8: o "1,5" do Word dá ~1,7 do corpo). Só conta páginas textuais,
  porque folha de rosto e ficha usam espaço simples por exceção da norma.
- **Margens:** tolerância de 2 mm, porque o PDF arredonda e a nota de rodapé do [LaTeX](https://www.latex-project.org/)
  avança até cerca de 1,8 mm sobre a margem inferior. Um erro de verdade costuma errar em
  centímetros. O limite inferior usa a linha de base do texto.
- **Marca de nota de rodapé:** o número sobrescrito (7 pt) é exceção ao mínimo de 10 pt.

### Exceção conhecida

As folhas de separação **APÊNDICES** e **ANEXOS** do abntex2 saem sem número impresso. A
Seção 2.2.2 pede numeração contínua, então é um desvio do template. O teste de numeração
as tolera de forma explícita (`DIVIDER_TITLES` em `test_document.py`) até a correção no
LaTeX. Ao corrigir, remova a exceção.

### Os testes também são testados

`test_checks_self.py` gera PDFs na hora, com margem errada de propósito, e confere que as
verificações **reprovam**. Sem isso, um teste que nunca falha passaria despercebido.

### Acrescentar uma regra

1. Escreva a função em `test_layout.py` (vale para qualquer página) ou `test_document.py`
   (só monografia), com o nome `test_given_..._when_..._then_...`.
2. Na docstring, escreva a frase `Dado ..., quando ..., então ... [Seção X].`: ela vira a
   linha do relatório. O texto entre colchetes é a norma.
3. Se precisar medir algo novo, ponha o auxiliar em `abnt_pdf.py`.
4. Acrescente um caso em `test_checks_self.py` mostrando que a regra reprova um PDF ruim.
5. Atualize a tabela acima.

## Testes do próprio toolkit (para quem mantém)

O repositório tem uma suíte à parte em `thesis-toolkit/tests/` (`python -m pytest thesis-toolkit/tests`):
estrutura dos templates, paridade Python x shell (`setup`, `restore`, `update`, hooks), mesclagem de
`.vscode`, **os scripts de instalação** (`setup-root` e `update`, em projetos temporários: Makefile
existente, `.vscode` próprio, `thesis/` de outra coisa, sem Python, dry-run, backup), o `thesis.mk` e
se **todo link relativo dos `.md`** aponta para um arquivo que existe. O workflow
`.github/workflows/toolkit-ci.yml` (só deste repositório) roda [ruff](https://docs.astral.sh/ruff/), [shellcheck](https://www.shellcheck.net/), `check:versions` e
essa suíte em cada push e pull request.

## Releases a partir de uma tag

```bash
git tag v1.0.0
git push origin v1.0.0
```

O mesmo workflow do PDF, `.github/workflows/thesis-build-pdf.yml`, trata a tag `v*`: roda em ordem e para no primeiro erro:

1. **build:** gera o PDF do template do `thesis/main.tex` com a implementação em shell (a mesma do [`make`](https://www.gnu.org/software/make/));
2. **validate:** roda os testes e mostra o relatório. **Se algum falhar, não há release;**
3. **release:** empacota o código-fonte, junta o relatório e publica.

A release traz:

| Arquivo | Conteúdo |
| --- | --- |
| `thesis-<tag>.zip` | Código-fonte (só arquivos versionados), compactado |
| `thesis-<tag>.tar.gz` | O mesmo, em tar.gz |
| `Monograph_<...>.pdf` | O PDF da monografia, já otimizado |
| `TEST-REPORT.md` e `ctrf.json` | O relatório dos testes que liberaram a release |
| `SHA256SUMS` | Impressões digitais para conferir o download (`sha256sum -c SHA256SUMS`) |

O código-fonte sai direto do Git (`git archive`), sem `.env`, `thesis/output/` nem `thesis/.cache/`. O
PDF vai solto porque já é comprimido. Uma tag com hífen (`v1.0.0-rc1`) vira pré-release. O
texto da release começa pelo relatório de testes, seguido das notas geradas dos commits.

Os dados do trabalho vêm das mesmas variáveis do Thesis: Build PDF (Settings, Secrets and
variables, Actions, Variables). O template é o do `thesis/main.tex`.

### Boas práticas

- Rode `make thesis:test:pdf` antes de criar a tag; a pipeline repete, mas é mais rápido falhar
  local.
- Use versões semânticas: `v1.0.0` para a entrega, `v1.0.1` para correção pós-defesa,
  `v1.0.0-rc1` para candidatas.
- Não reaproveite uma tag. Se errou, crie outra.
