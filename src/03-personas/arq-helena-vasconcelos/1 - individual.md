# Atividade 3: Personas (versão de Helena Vasconcelos Prado, Arquiteta de Soluções)

Leio as personas pela lente técnica: que aparelho e que recursos cada uma tem, em quem ela confia e o que acontece com os dados dela em cada fluxo. Separei as personas por papel no modelo de credencial verificável (titular, verificador e quem faz o vínculo inicial) e, entre os titulares, por maturidade digital, como pede a pesquisa prévia [3][4][5]. O que não tem fonte está marcado como hipótese (H) e listado em `## Hipóteses`.

## Persona: Lúcia do celular de entrada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lúcia do celular de entrada. Mulher adulta de classe DE, com ensino fundamental, que entra na internet só pelo celular Android de entrada, com tela trincada e memória quase cheia (H) [3] |
| Perfil | Classe DE, onde 87% dos usuários acessam a internet só pelo celular [3]; habilidade digital baixa, que acompanha escolaridade e aparelho [4]; aparelho sem biometria forte (Class 3) é provável, e então vale o bloqueio de tela (H) [15]; público dos testes no CRAS definidos pela equipe [2] |
| Comportamento | Usa poucos apps e pede ajuda a filho ou vizinho (H); aceita o que a tela pede para terminar logo, como a maioria nas telas de consentimento [20]; divide o celular com a família (H) |
| Necessidades | Abrir conta ou provar quem é sem ir a agência e sem tirar foto de documento [1][18]; entender em linguagem simples o que vai sair [2]; destravar a carteira com o que já usa no celular [15]; ter caminho assistido quando o vínculo falhar [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Apps que pedem foto do documento e selfie; mensagens de golpe no celular [7][18] |
| O que eu ouço | "Não passa dado para ninguém"; "Faz pelo aplicativo, é mais fácil" (H) |
| O que eu penso | "Se eu errar, perco o acesso ou caio em golpe" (H); "Não sei o que é obrigatório" [20] |
| O que eu falo | "Meu filho faz isso para mim" (H); "Meu celular não tem digital" (H) |
| Dores | Pouca habilidade digital e aparelho limitado [3][4]; golpe com dado pessoal [7]; celular dividido quebra a ideia de "só eu destravo a chave" (H) |
| Ganhos | Fazer sozinha, em celular simples, o compartilhamento, como exige o critério de lançamento [2]; entregar só o necessário sem precisar entender a tecnologia [1] |

## Persona: Beto do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Beto do leitor de tela. Adulto cego que usa Android de gama média com leitor de tela e fone de ouvido o dia todo (H) |
| Perfil | Pessoa com deficiência visual; maturidade alta com tecnologia assistiva e baixa tolerância a tela inacessível (H); amparado pela LBI e pela WCAG [6] |
| Comportamento | Navega por gestos e voz (H); desiste quando um botão não tem rótulo ou quando a captura do rosto exige seguir um alvo na tela (H); usa banco pelo celular, como 75% das transações bancárias do país [8] |
| Necessidades | Vínculo inicial com captura do rosto e prova de vida que funcionem com leitor de tela, ou vínculo assistido na AR [2]; tela de consentimento lida em ordem lógica pelo leitor de tela [6]; desbloqueio que não dependa de ver a tela (H) |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo (percebo) | Apps com botões sem rótulo e capturas de selfie que pedem "centralize o rosto" (H) |
| O que eu ouço | O leitor de tela lendo campos fora de ordem (H); "Para sua segurança, vá até uma agência" (H) |
| O que eu penso | "A segurança deles vira barreira para mim" (H) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (H) |
| Dores | Prova de vida feita para quem enxerga (H); a proteção contra vídeo injetado pode barrá-lo se não for testada com o seu público [2][17] |
| Ganhos | Fazer sozinho o vínculo e o compartilhamento [2][6]; ouvir, antes de confirmar, quem pede e o que vai sair [2] |

## Persona: Carla desconfiada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Carla desconfiada. Adulta urbana com celular de ponta com biometria forte, que resolve banco, compras e streaming pelo celular (H) [8] |
| Perfil | Maturidade digital alta [4]; já recebeu tentativa de golpe com dado pessoal, como 32% dos usuários de internet [7]; usa plataformas que, pelo ECA Digital, não podem mais aceitar autodeclaração de idade [13] |
| Comportamento | Lê a lista de permissões e recusa o opcional quando consegue (H); compara apps antes de instalar (H); abre conta em mais de um banco (H) |
| Necessidades | Provar "maior de 18" sem revelar quem é [12][14]; abrir conta sem deixar selfie em cada banco [1]; saber quem pediu o quê, no histórico guardado só no aparelho [2]; não ser rastreada entre serviços [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem CPF e foto para tudo [1]; notícias de vazamento e golpe [7][19] |
| O que eu ouço | "Seus dados estão protegidos" sem dizer como (H) |
| O que eu penso | "Quem mais fica sabendo que eu usei isso?"; "Esse dado opcional serve para quê?" (H) |
| O que eu falo | "Só mostro a idade, não o nome" (H) |
| Dores | Promessa de privacidade que o mecanismo não cumpre: mdoc e SD-JWT não impedem o cruzamento entre verificadores [2]; perder o celular e ter de refazer o vínculo [2] |
| Ganhos | Controle e prova do que entregou [2]; recusar opcional sem perder o serviço [2] |

## Persona: Igor da integração bancária

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Igor da integração bancária. Engenheiro do time de identidade e onboarding de um banco de varejo grande, entre sistemas legados e auditoria (H) |
| Perfil | Banco grande, maturidade alta mas presa a legado e conformidade; domina KYC e conhece pouco de credenciais verificáveis [3]; o banco responde pela verificação de identidade na abertura de conta [9] |
| Comportamento | Integra fornecedor por fornecedor e reluta em adicionar mais um (H) [10]; pede documentação e ambiente de teste antes de qualquer piloto (H); leva cada decisão ao jurídico e ao compliance (H) |
| Necessidades | Um protocolo aberto para todas as carteiras, sem integrar uma a uma [10][11][21]; validar a assinatura até a AC Raiz e a revogação sem consultar o emissor a cada uso [22]; saber exatamente o que "válido" garante e o que não garante [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Fraude de documento concentrada na abertura de conta, com foto sobreposta [18]; pilotos europeus de abertura de conta com carteira em 13 países [11] |
| O que eu ouço | "Integrar cada carteira e cada emissor é caro" [10]; "Quem responde se a prova estiver errada?" [9] |
| O que eu penso | "A assinatura ICP-Brasil vale o quê no meu processo?" [23]; "E se a carteira mentir sobre a chave do aparelho?" (H) |
| O que eu falo | "Qual padrão vocês seguem?"; "Me dá a especificação e o ambiente de teste" (H) |
| Dores | Custo de integração [10]; responsabilidade regulatória [9]; guardar documento e selfie que viram passivo [1] |
| Ganhos | Menos fraude cadastral e menos dado sensível guardado [2]; uma integração para várias carteiras [21] |

## Persona: Paula da plataforma

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Responsável técnica pela verificação de idade em uma plataforma online grande, pressionada por prazo legal (H) |
| Perfil | Plataforma grande, maturidade alta; conhece a obrigação e pouco de ZKP [3]; sujeita ao ECA Digital, com multa de até 10% do faturamento [13] |
| Comportamento | Compara fornecedores de aferição de idade pelo atrito no cadastro (H); acompanha as orientações preliminares da ANPD [12] |
| Necessidades | Receber só "maior de 18", sem identidade, com minimização e sem rastreabilidade [12][14]; aceitar a prova sem integrar carteira por carteira [21]; baixo atrito para não perder usuário [3] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Autodeclaração que deixou de valer [13]; o modelo europeu de prova de idade sem vincular transações [14] |
| O que eu ouço | "A ANPD cita credenciais verificáveis como exemplo, não como obrigação" [12] |
| O que eu penso | "Se eu guardar o documento, viro alvo de vazamento" (H); "Quantos usuários vão ter a carteira?" (H) |
| O que eu falo | "Preciso de algo que o regulador aceite" (H) |
| Dores | Multa e perda de usuários [3][13]; norma ainda preliminar [12] |
| Ganhos | Conformidade com menos dado guardado [12]; fluxo rápido no celular do usuário (H) |

## Persona: Sandra da AR

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, que atende no balcão e por videoconferência (H) |
| Perfil | Opera o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [16]; recebe quem foi barrado pela checagem automática, no vínculo assistido [2] |
| Comportamento | Segue o procedimento à risca porque é auditada (H) [16]; confere documento e rosto e desconfia de imagem em vídeo (H) [17] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive para quem usa leitor de tela ou tem tremor [2]; saber que a chave da carteira está no hardware do aparelho, pela atestação conferida no vínculo [24]; proteção contra câmera virtual e vídeo injetado [17] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Tentativas de fraude de documento e deepfake no cadastro [17][18] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (H) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (H) [16] |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [16] |
| Dores | Fila de pessoas barradas no app (H); vídeo injetado no canal de captura [17] |
| Ganhos | Vínculo seguro feito uma vez, sem refazer a cada uso [1]; trilha de auditoria que prove o que foi conferido (H) |

## Hipóteses

- Lúcia divide o celular com a família e pede ajuda para usá-lo. Se for verdade, "só o titular destrava a chave" precisa de outro desenho; validar no teste do CRAS.
- Parte relevante dos celulares de entrada não tem biometria Class 3 ou nem tem bloqueio de tela. Não encontrei dado público por faixa de preço; medir com a base de aparelhos dos primeiros usuários.
- Beto usa Android de gama média e não destrava por rosto. A prova de vida atual é feita para quem enxerga. Validar com usuários de leitor de tela.
- Carla lê permissões e recusa opcionais. A pesquisa mostra que a maioria aceita tudo [20], então ela é minoria.
- Igor reluta em integrar mais um fornecedor e exige ambiente de teste. A dor do custo de integração tem fonte [10], o comportamento não.
- Paula teme guardar documento e se preocupa com a base de usuários da carteira.
- Sandra atende por vídeo, vê fila de barrados e quer trilha de auditoria.
- Aparência, rotinas e falas entre aspas sem número de fonte são imaginadas.
- Ficaram de fora, por falta de fonte ou de objetivo: o adolescente barrado pela prova de idade e o verificador leigo presencial, que depende da apresentação sem internet, marcada como "ainda não" [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Público, problema do cadastro com documento e selfie, vínculo só no início | Lúcia, Carla, Igor, Sandra |
| 2 | É, não é, faz e não faz (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Critério do CRAS, vínculo assistido na AR, significado de "válido", histórico no aparelho, desvinculação "ainda não" | Todas |
| 3 | [Cetic.br, TIC Domicílios 2025, resumo executivo](https://www.cetic.br/media/docs/publicacoes/2/pt-br/20260511173151/tic_domicilios_2025_resumoexecutivo%20pt.pdf) e tabela de visões da pesquisa prévia | 2026 | Pesquisa nova e pesquisa prévia | 65% dos usuários acessam só pelo celular, 87% nas classes DE; maturidade e temores de bancos e plataformas | Lúcia, Igor, Paula |
| 4 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidade digital acompanha escolaridade e aparelho | Lúcia, Carla |
| 5 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Público de maturidade baixa a média exigiu capacitação | Introdução |
| 6 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Beto |
| 7 | [Cetic.br, Privacidade e Proteção de Dados 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais | Lúcia, Carla |
| 8 | [Teletime, Pesquisa Febraban de Tecnologia Bancária 2025](https://teletime.com.br/11/06/2025/tres-em-cada-quatro-operacoes-bancarias-sao-feitas-com-celular/) | 2025 | Pesquisa nova | 75% das transações bancárias de 2024 pelo celular | Beto, Carla |
| 9 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Igor |
| 10 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Igor |
| 11 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) e [Biometric Update](https://www.biometricupdate.com/202511/eudi-wallet-needs-common-standards-applied-rigorously-potential-pilot-finds) | 2025 | Pesquisa prévia | Abertura de conta testada em 13 países; padrões comuns aplicados com rigor | Igor |
| 12 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização, rastreabilidade vedada; documento preliminar | Carla, Paula |
| 13 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | Carla, Paula |
| 14 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor identidade nem vincular transações | Carla, Paula |
| 15 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria Class 3, o bloqueio de tela libera a chave | Lúcia |
| 16 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Sandra |
| 17 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Beto, Sandra |
| 18 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento na abertura de conta, com foto sobreposta | Lúcia, Igor, Sandra |
| 19 | [Folha PE, validação do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Golpe como dor real na identidade digital | Carla |
| 20 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Lúcia, Hipóteses |
| 21 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Igor, Paula |
| 22 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação sem consultar o emissor a cada uso | Igor |
| 23 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Presunção de veracidade do que é assinado na ICP-Brasil | Igor |
| 24 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | Sandra |
