# Atividade 1: Visão de produto (versão individual de Helena Vasconcelos Prado, Arquiteta de Soluções)

## Lacunas

| Lacuna | O que responder | Minha resposta |
|---|---|---|
| Para | Quem é o cliente final | As pessoas no Brasil (titulares) que precisam provar quem são, ou um atributo seu, a sites e serviços |
| cujo | O problema que precisa ser resolvido | Para provar um único atributo, entregam mais dados do que o serviço precisa: na leitura do QR da CIN, até a leitura parcial mostra CPF e data de nascimento [9]. Além disso, não controlam quem guarda ou cruza esses dados, que incluem a biometria, dado pessoal sensível na LGPD [4] |
| O | O nome do produto | Carteira virtual biométrica (nome de trabalho, já que a descrição do produto não dá outro) |
| é um | A categoria do produto | Carteira de identidade digital de credenciais verificáveis, no modelo emissor, titular e verificador [10][11] |
| que | O benefício-chave, a razão para adquirir o produto | Permite ao titular entregar só o dado ou a prova que o serviço pede [10], depois de um desbloqueio biométrico feito no próprio aparelho, sem que a biometria saia dele |
| diferentemente do | A alternativa da concorrência | Das carteiras e documentos digitais que mostram o documento completo para conferência e dependem de consulta online à base do governo com login gov.br [9]. Também das carteiras estrangeiras equivalentes, ancoradas em marcos legais próprios (eIDAS, Lei NDI) [10][11], que não dão valor jurídico no Brasil |
| O nosso produto | A diferença-chave | Ancora cada credencial na cadeia de confiança da ICP-Brasil, que já tem valor jurídico [6] e um vínculo biométrico regulado [5], e usa padrões abertos de credencial e de apresentação, para que qualquer verificador valide pela assinatura do emissor até a AC Raiz sem receber a biometria |

### Notas da arquiteta para a discussão

- **Termos.** "Divulgação seletiva" não é "prova de conhecimento zero". SD-JWT e mdoc entregam divulgação seletiva, mas a autoridade espanhola de dados e os criptógrafos que analisaram o ARF dizem que eles não garantem desvinculação forte [1][3]. Por isso deixei a desvinculação fora da diferença-chave: ela só vale se a equipe escolher um mecanismo que a cumpra, como BBS [12]. E os elementos seguros que só aceitam ECDSA P-256 podem bloquear esse caminho [2]. Prefiro que a visão não prometa o que a criptografia ainda não garante.
- **Ponte ICP-Brasil e credencial verificável.** A diferença-chave depende de uma ponte entre o certificado X.509 da ICP-Brasil e a credencial verificável, que ainda não existe [8]. **Hipótese:** a ponte é viável com a AC emitindo a credencial assinada sob a cadeia ICP. Isso precisa ser confirmado na arquitetura.
- **Revogação.** A descrição diz que a revogação segue a ICP-Brasil. Se o verificador consultar o OCSP do emissor a cada apresentação, o emissor fica sabendo quem está verificando. É um ponto de privacidade que fica para as próximas atividades, e não muda a visão.
- **Cliente final.** Escolhi o titular porque a descrição centra o produto na pessoa. Os verificadores, de grandes bancos a pequenos comércios, também pagam um custo de integração quando cada carteira e cada emissor exigem integração própria [7]. Daí a escolha de padrões abertos na diferença-chave.
- **Nome.** A descrição não dá nome ao produto. Mantive "Carteira virtual biométrica" até a equipe decidir.

## Frase da visão

Para as pessoas no Brasil que precisam provar quem são, ou um atributo seu, a sites e serviços, e que hoje entregam mais dados do que o pedido exige sem controlar quem os guarda ou cruza, a Carteira virtual biométrica é uma carteira de identidade digital de credenciais verificáveis. Ela permite compartilhar só o dado ou a prova que o serviço pede, depois de um desbloqueio biométrico feito no próprio aparelho. Diferentemente dos documentos digitais que mostram o documento completo e dependem de consulta online à base do governo, ela ancora cada credencial na cadeia de confiança da ICP-Brasil e em padrões abertos, para que qualquer verificador confira a assinatura do emissor sem receber a biometria nem dados além do pedido.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Notas (termos) |
| 2 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros que só aceitam ECDSA P-256 limitam a adoção de ZKP | Notas (termos) |
| 3 | [RWC 2025, Cryptographers' feedback on the ARF](https://iacr.org/submit/files/slides/2025/rwc/rwc2025/95/95_slides.pdf) | 2025 | Pesquisa prévia | O ARF não garante desvinculação. Há risco de rastrear o titular entre emissor e verificador | Notas (termos) |
| 4 | [ANPD, Nota Técnica 23/2025](https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-01-2025/nota-tecnica-no-23-2025-con1-cgn-anpd.pdf) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível na LGPD | Lacuna "cujo" |
| 5 | [ITI, Resolução 114/2015](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [DOC-ICP-05.03 v4.1](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN2020_09_DOCICP05.03_4.1_compilada.pdf) | 2015-2026 | Pesquisa prévia | Base regulada do vínculo inicial biométrico (PSBio) | Lacuna "O nosso produto" |
| 6 | [Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Valor jurídico da assinatura qualificada ICP-Brasil | Lacuna "O nosso produto" |
| 7 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira e cada emissor, um a um, recai sobre quem verifica | Notas (cliente final) |
| 8 | [Pesquisa prévia da equipe, seção 1, divergência 1](../../00-preparation/pesquisa-previa.md) | 2026 | Pesquisa prévia | Ainda não existe ponte entre o X.509 da ICP-Brasil e as credenciais verificáveis | Notas (ponte) |
| 9 | [Gov.br, Verificar validade de QR Code da CIN](https://www.gov.br/pt-br/servicos/verificar-validade-de-qr-code-da-carteira-de-identidade-nacional) | 2026 | Pesquisa nova | A leitura parcial mostra CPF e data de nascimento e não confirma a validade. A leitura completa exige internet e conta gov.br e exibe os dados da CIN para comparação | Lacunas "cujo" e "diferentemente do" |
| 10 | [Comissão Europeia, EUDI Wallet: Security and Privacy](https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/712508927/Security+and+Privacy) | 2025 | Pesquisa nova | A EUDI se descreve com divulgação seletiva ("only share the specific information requested") e ZKP, ainda no futuro ("will"), e não usa o termo desvinculação | Lacunas "é um", "que" e "diferentemente do" |
| 11 | [ToIP, Case Study Bhutan NDI](https://trustoverip.org/wp-content/uploads/Case-Study-Bhutan-NDI-National-Digital-Identity-ToIP-Digital-Trust-Ecosystems-V1.0-2024-05-21.ext_.pdf) | 2024 | Pesquisa prévia | Identidade nacional com credenciais verificáveis e DIDs, regida pela Lei NDI | Lacunas "é um" e "diferentemente do" |
| 12 | [W3C, Data Integrity BBS Cryptosuites (CRD)](https://www.w3.org/TR/2025/CRD-vc-di-bbs-20250403) | 2025 | Pesquisa prévia | Provas desvinculáveis com divulgação seletiva | Notas (termos) |

**Busca sem resultado:** procurei como o Bhutan NDI se descreve no site do operador (DHI). A página `dhi.bt/strategy/.../national-digital-identity-(bhutan-ndi)` retornou 404, então usei só o estudo de caso da ToIP [11], que veio da pesquisa prévia.
