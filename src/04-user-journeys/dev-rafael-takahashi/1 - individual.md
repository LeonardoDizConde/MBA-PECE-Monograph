# Atividade 4: Jornadas dos usuários (versão de Rafael Takahashi, Desenvolvedor Mobile)

A atividade 3 não priorizou personas. Escolhi as combinações de persona e objetivo ligadas aos dois primeiros casos do produto, a abertura de conta e a prova de idade [1], e a troca de aparelho, que é onde vejo o ponto de falha mais grave. Todas as jornadas descrevem como a pessoa faz **hoje**, sem a carteira.

## Jornada: Edvaldo do bico e abrir uma conta para receber pagamentos

| Passo | Descrição |
|---|---|
| Ponto de partida | Um cliente quer pagar o conserto por Pix, e Edvaldo não tem conta (hipótese) [2] |
| 1 | Pede ao vizinho a chave Pix emprestada para receber naquele dia (hipótese) |
| 2 | À noite, no Wi-Fi de casa, procura um banco que "abre conta na hora" [2][3] |
| 3 | Apaga fotos e apps para conseguir baixar o app do banco (hipótese) [2] |
| 4 | Preenche CPF, nome e endereço |
| 5 | Fotografa o documento, que volta reprovado por estar escuro ou cortado [5] |
| 6 | Fotografa de novo, perto da lâmpada |
| 7 | Tira a selfie, que o banco compara com a foto do documento [4] |
| 8 | Espera a análise do cadastro (hipótese) |
| Objetivo atingido | Recebe a conta aprovada e passa a própria chave Pix ao cliente |

**Variações**

- **Realista (principal):** a câmera ruim não foca, a selfie reprova sem explicar e ele termina na agência, como as classes DE costumam terminar no balcão o que começam online [2][3].
- **Pessimista:** o cadastro é negado porque já há uma conta aberta no nome dele por fraude de documento, que mira os desbancarizados [6]. Ele vai à agência e registra boletim de ocorrência (hipótese).
- **Excepcional:** o pacote de dados acaba no envio da selfie, fora do Wi-Fi, e ele recomeça do zero (hipótese) [3].
- **Excepcional:** quem mora com ele faz o cadastro no celular dele e passa a saber o PIN (hipótese) [2].

## Jornada: Bia do Pix e provar que tem mais de 18 anos numa plataforma

| Passo | Descrição |
|---|---|
| Ponto de partida | No intervalo do trabalho, a plataforma de jogos bloqueia um recurso até ela provar a idade [7][8] |
| 1 | Lê que precisa mandar documento com foto, o método mais usado [8] |
| 2 | Abre a CNH digital ou fotografa o RG (hipótese) |
| 3 | Envia a foto do documento |
| 4 | Tira a selfie pedida (hipótese) |
| 5 | Aceita os termos sem ler, para acabar logo [2] |
| 6 | Espera o resultado (hipótese) |
| Objetivo atingido | Usa o recurso liberado |

**Variações**

- **Otimista:** a plataforma aceita um método de um passo, sem documento (hipótese). Não achei fonte de qual método as plataformas brasileiras já oferecem além do documento.
- **Pessimista:** a validação reprova ou demora, e ela entra pela conta de um amigo ou troca de plataforma (hipótese).
- **Excepcional:** ela para no passo 3 ao pensar "quantas empresas já têm a foto do meu rosto?" e desiste [2].

## Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Levam o celular dela no ônibus, um dos cerca de 917 mil roubados ou furtados em 2024 [9] |
| 1 | Pede um celular emprestado e liga à operadora para bloquear a linha [10] |
| 2 | Em casa, entra no gov.br pelo computador e emite o alerta no Celular Seguro [11] |
| 3 | Liga para cada banco para bloquear o acesso pelo aparelho roubado [10] |
| 4 | Registra o boletim de ocorrência online [11] |
| 5 | Compra outro celular e pega um chip novo na operadora (hipótese) |
| 6 | Reinstala os apps e restaura o backup (hipótese) [2] |
| 7 | Em cada banco, valida o aparelho novo com uma selfie comparada ao cadastro [4] |
| 8 | Troca as senhas, porque o bloqueio do IMEI não apaga os dados do aparelho roubado [12] |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a de cima. Cada banco e cada serviço é um passo 7 separado (hipótese).
- **Pessimista:** o ladrão viu o padrão de desbloqueio e usa os apps antes do passo 3 (hipótese) [2].
- **Excepcional:** a confirmação em duas etapas do gov.br ou do banco chega no próprio celular roubado, e ela não consegue entrar; vai à agência (hipótese).
- **Otimista:** ela tinha cadastrado o aparelho no Celular Seguro e indicado uma pessoa de confiança, que emite o alerta na hora [11].

## Jornada: Lia do leitor de tela e abrir uma conta sozinha

| Passo | Descrição |
|---|---|
| Ponto de partida | Um banco anuncia condições melhores e Lia decide abrir conta nele (hipótese) |
| 1 | Baixa o app e confere com o leitor de tela se os botões têm nome [2] |
| 2 | Preenche os dados pelo leitor de tela |
| 3 | Pede a alguém para fotografar o documento (hipótese) |
| 4 | Tenta a selfie com prova de vida, sem guia de voz [13][14] |
| 5 | Falha algumas vezes, e o app manda ir à agência [2] |
| 6 | Vai à agência com um acompanhante (hipótese) |
| 7 | Confirma a identidade no balcão |
| Objetivo atingido | Tem a conta aberta, mas não fez sozinha |

**Variações**

- **Principal:** a de cima, com final só em parte feliz.
- **Pessimista:** as falhas seguidas na selfie fazem o app tratar o cadastro como suspeito e travá-lo; verificação mais rígida contra fraude piora a barreira para quem é cego [13].
- **Excepcional:** na agência, entrega o celular desbloqueado a um estranho para validar, e expõe os dados [2].
- **Otimista:** o app guia a selfie por voz e ela termina sozinha (hipótese).

## Notas para a discussão

- **Fora desta versão:** Dona Cida (a jornada de conta é a do Edvaldo, com a neta no lugar de quem mora com ele), Gerente do funil e Paula da plataforma, que são verificadores e ficam melhor nas mãos da PO, e Sandra da AR, persona de apoio [2]. Se a equipe quiser as jornadas dos verificadores, falta escrevê-las.
- **Pontos de falha que vejo (visão técnica):** a câmera ruim e a falta de espaço (Edvaldo, passos 3, 5 e 7); a recuperação que depende do próprio aparelho perdido (Bia, roubo, variação excepcional); o terceiro que sabe o PIN (Edvaldo e Bia, variações); e a prova de vida que barra quem é cego (Lia, passo 4) [13].
- **Teste proposto:** passar as jornadas de Edvaldo e Lia, como são hoje, em cinco aparelhos de entrada e com cinco usuários de leitor de tela, para medir onde a captura falha, antes de desenhar o vínculo da carteira [1].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Abertura de conta e prova de idade como primeiros casos; critério de lançamento com celular de entrada e leitor de tela | Abertura, Notas |
| 2 | Personas, atividade 3 (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses de Edvaldo, Bia e Lia | Todas as jornadas |
| 3 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Classes DE só pelo celular e no pré-pago; terminam no balcão o que começam online | Edvaldo |
| 4 | [Finsiders Brasil, reconhecimento facial no onboarding](https://finsidersbrasil.com.br/?p=153039) | s.d. | Pesquisa nova | A selfie ao vivo é comparada à foto do documento; o banco pode pedir selfie contra o cadastro | Edvaldo, passo 7; Bia (roubo), passo 7 |
| 5 | [Genial Investimentos, abrir conta digital online](https://www.genialinvestimentos.com.br/artigos/abrir-conta-digital-online/) | s.d. | Pesquisa nova | Documento escuro ou cortado está entre as causas mais comuns de reprovação. Texto de instituição financeira | Edvaldo, passo 5 |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 3 | Desbancarizados são o alvo principal da fraude de documento | Edvaldo, pessimista |
| 7 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 3 | Fim da autodeclaração de idade | Bia (idade), ponto de partida |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | Documento com foto é o método mais usado; a maioria afere depois do cadastro | Bia (idade), ponto de partida e passo 1 |
| 9 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Bia (roubo), ponto de partida |
| 10 | [Correio Braziliense, o que fazer com celular roubado](https://www.correiobraziliense.com.br/aqui/?p=28228) | s.d. | Pesquisa nova | Bloquear a linha com a operadora e o acesso dos apps bancários | Bia (roubo), passos 1 e 3 |
| 11 | [Olhar Digital, Celular Seguro](https://olhardigital.com.br/2024/11/08/dicas-e-tutoriais/celular-seguro-como-bloquear-imei-de-celular-roubado-pelo-app/) e [Canaltech, Celular Seguro](https://canaltech.com.br/smartphone/celular-seguro-como-bloquear-celular-com-app-do-governo/) | 2024 | Pesquisa nova | Alerta emitido pela conta gov.br; pessoa de confiança pode bloquear; boletim online recomendado | Bia (roubo), passos 2 e 4, otimista |
| 12 | [Serasa, como bloquear o celular roubado](https://www.serasa.com.br/premium/blog/aprenda-como-bloquear-o-celular-roubado/) | s.d. | Pesquisa nova | O bloqueio do IMEI não apaga os dados; trocar senhas | Bia (roubo), passo 8 |
| 13 | [arXiv 2604.28166, verificação de identidade por pessoas cegas e com baixa visão](https://arxiv.org/html/2604.28166) | 2026 | Pesquisa nova | Selfie e prova de vida criam barreiras; verificação mais rígida contra fraude aprofunda a barreira. Preprint, sem revisão | Lia, passo 4 e pessimista; Notas |
| 14 | [Motherboard, apps de reconhecimento facial deixam pessoas cegas para trás](https://motherboard.vice.com/en_us/article/facial-recognition-apps-are-leaving-blind-people-behind) | s.d. (mais de 5 anos) | Pesquisa nova | Pessoas com deficiência visual têm dificuldade de tirar selfie | Lia, passo 4 |
