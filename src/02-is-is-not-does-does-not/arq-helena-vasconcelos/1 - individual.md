# Atividade 2: O produto é, não é, faz e não faz (versão individual de Helena Vasconcelos Prado, Arquiteta de Soluções)

## É, não é, faz e não faz

**Carteira virtual biométrica** (nome de trabalho) [1]

| Grupo | É | Não é | Faz | Não faz |
|---|---|---|---|---|
| Confiança e normas | Carteira de identidade digital no celular, de credenciais verificáveis (emissor, titular e verificador) [1]. Ancorada na cadeia da ICP-Brasil, que dá presunção de veracidade ao que é assinado [3] | Emissora de identidade: quem confirma e emite é a AR, o PSBio e a AC, não a carteira [2]. Documento oficial de identificação, como a CIN, com a qual convive [15]. Assinador de documentos [16] | Recebe credenciais assinadas sob a cadeia ICP-Brasil [2]. Permite ao verificador conferir a assinatura até a AC Raiz e a revogação por lista de status [2][5] | Avisa o emissor a cada apresentação: o verificador confere a revogação pela lista, sem consultar o emissor no uso [5] |
| Privacidade | Minimizadora de dados por padrão (privacy by design: a privacidade vem do desenho, não de uma configuração) [1][11] | Base biométrica: não guarda biometria fora do aparelho [2][11]. Validação facial remota [1] | Separa o pedido em obrigatório e opcional [2]. Entrega só o dado ou a prova pedida, por divulgação seletiva (revelar só alguns campos assinados) [8]. Prova um atributo, como "maior de 18", sem revelar a identidade [9]. Emite as credenciais em lote, para usar uma por verificador e dificultar o cruzamento entre verificadores [4] (proposta minha) | Envia foto, scan facial ou biometria ao verificador [2]. Garante, por ora, desvinculação forte (impedir que emissor e verificadores juntos rastreiem o titular): mdoc e SD-JWT não a garantem, e o elemento seguro do celular limita a cripto de ZKP [6][7][18] |
| Arquitetura e ciclo de vida | Baseada em padrões abertos de formato e apresentação (SD-JWT VC, mdoc, OpenID4VP) [4]. Independente de uma blockchain específica [13] | Solução proprietária que prende o verificador a um fornecedor [12]. Ledger de dados pessoais [13] | Destrava a chave presa ao hardware por biometria forte local ou, sem ela, por bloqueio de tela com força mínima [14]. Refaz o vínculo inicial na renovação, na troca de aparelho e na recuperação [2] | Copia a chave da credencial para a nuvem ou para outro aparelho [1][14]. Compara o rosto com o cadastro fora do vínculo inicial e da renovação [2] |

### Notas da arquiteta para a discussão

- **"Ainda não" e "nunca".** "Nunca": enviar biometria, avisar o emissor a cada uso e guardar dado pessoal em ledger. "Ainda não": desvinculação forte. Ela só entra quando a equipe escolher um mecanismo que a cumpra, como BBS (assinatura que permite provas desvinculáveis), e o aparelho o suportar [7].
- **Termo.** "Prova de idade" aqui é divulgação seletiva de um atributo assinado ("maior de 18"), e não prova de conhecimento zero (ZKP). Peço que a equipe não use ZKP como sinônimo [6].
- **Credencial em lote.** O HAIP recomenda o lote quando o emissor o oferece, mas não exige uso único [4]. O uso único por verificador é proposta minha (hipótese) e tem custo: mais emissões e mais gestão de status.
- **Ponte X.509 e credencial verificável.** Continua sem padrão definido. **Hipótese:** a AC credenciada emite a credencial assinada com chave sob a cadeia ICP-Brasil.

## Objetivos

1. Dar a bancos e plataformas uma prova de identidade ou de idade com valor jurídico, que cumpra a verificação exigida por norma sem que eles guardem documento e selfie [3][9][10].
2. Reduzir os dados pessoais, em especial a biometria, que circulam e ficam guardados a cada verificação [9][11].
3. Ser aceita por qualquer verificador sem integração emissor a emissor nem carteira a carteira [4][12].

Descartei "adotar ZKP" e "usar a ICP-Brasil": são meios para os objetivos 1 e 2, e não objetivos do negócio.

## Trade-offs

| Categoria | Nível de importância (1 = menos importante) |
|---|---|
| Segurança (da chave, do vínculo e da assinatura) | 8 |
| Conformidade normativa (valor jurídico ICP-Brasil, LGPD, ECA Digital) [3][9][11] | 7 |
| Privacidade (minimização e não correlação) [6][18] | 6 |
| Interoperabilidade por padrões abertos [4][12] | 5 |
| Acessibilidade [17] | 4 |
| Usabilidade | 3 |
| Escalabilidade | 2 |
| Funcionamento offline | 1 |

### Por que essa ordem

- **Segurança em primeiro.** Se a chave vaza ou o vínculo falha, a prova não vale nada, e a privacidade prometida também cai.
- **Conformidade antes de privacidade.** Sem o valor jurídico, o banco não aceita a prova e volta a pedir documento e selfie, o que piora a privacidade [10].
- **Privacidade antes de interoperabilidade.** Prefiro aceitar menos formatos a adotar um que permita rastrear o titular [6][18].
- **Acessibilidade e usabilidade.** Fora da minha área. A acessibilidade é obrigação legal [17], por isso a pus acima da usabilidade; a ordem fina fica com UX e PO.
- **Escalabilidade e offline por último.** A verificação pela lista de status já tira o emissor do caminho de cada uso [5]. O uso offline presencial (mdoc) pode vir depois.

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Nome, categoria, chave presa ao hardware, alternativas da concorrência | Nome, É, Não é, Faz, Não faz |
| 2 | Descrição do produto (`src/00-preparation/descricao-produto.md`) | 2026 | Decisão da equipe | Vínculo com AR, PSBio e AC; obrigatório e opcional; biometria não circula; renovação e recuperação refazem o vínculo | Quadro (todos os grupos) |
| 3 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Declarações assinadas na ICP-Brasil presumem-se verdadeiras em relação aos signatários | É, Objetivo 1, Trade-offs |
| 4 | [OpenID Foundation, HAIP 1.0 Final](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia e pesquisa nova | Formatos e protocolo comuns; a carteira deve usar emissão em lote quando o emissor a oferece | É, Faz, Notas, Objetivo 3, Trade-offs |
| 5 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação por lista, sem consultar o emissor a cada uso | Faz, Não faz, Trade-offs |
| 6 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Não faz, Notas, Trade-offs |
| 7 | [Bormann e Lehmann, EIC 2026](https://hpi.de/oldsite/fileadmin/user_upload/fachgebiete/lehmann/Projects/EIC_anoncreds_26_CB_AL_fin.pdf) | 2026 | Pesquisa prévia | Elementos seguros só com ECDSA P-256 limitam a adoção de ZKP | Não faz, Notas |
| 8 | [IETF, RFC 9901 (SD-JWT)](https://rfc-editor.org/rfc/rfc9901.html) | 2025 | Pesquisa prévia | Divulgação seletiva com vínculo de chave | Faz |
| 9 | [ANPD, Mecanismos confiáveis de aferição de idade: orientações preliminares](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia e pesquisa nova | Autodeclaração é pouco confiável; recomenda credenciais verificáveis e arquiteturas em que o verificador não recebe dados brutos | Faz, Objetivos 1 e 2, Trade-offs |
| 10 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | Obrigação de verificar a identidade na abertura de conta | Objetivo 1, Trade-offs |
| 11 | [ANPD, Nota Técnica 23/2025](https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-01-2025/nota-tecnica-no-23-2025-con1-cgn-anpd.pdf) | 2025 | Pesquisa prévia | Biometria é dado pessoal sensível na LGPD | É, Não é, Objetivo 2, Trade-offs |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira e cada emissor recai sobre quem verifica. Texto de fornecedor | Não é, Objetivo 3, Trade-offs |
| 13 | [Biometric Update, Bhutan migra para Ethereum](https://www.biometricupdate.com/202510/bhutan-begins-migrating-self-sovereign-digital-id-to-ethereum) | 2025 | Pesquisa prévia | O Butão trocou de ledger duas vezes e guarda na cadeia só provas, sem dado pessoal | É, Não é |
| 14 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Só biometria forte libera chaves; sem ela, vale o bloqueio de tela; chave em ambiente isolado | Faz, Não faz |
| 15 | [Gov.br, Decreto 10.977/2022 (CIN)](https://www.gov.br/governodigital/pt-br/identidade/identificacao-do-cidadao-e-carteira-de-identidade-nacional/camara-executiva-federal-de-identificacao-do-cidadao-cefic/D10977.pdf) | 2022 | Pesquisa prévia | A CIN é o documento oficial, com versão digital | Não é |
| 16 | [Planalto, Lei 14.063/2020](https://planalto.gov.br/ccivil_03/_ato2019-2022/2020/Lei/L14063.htm) | 2020 | Pesquisa prévia | Regras da assinatura eletrônica qualificada, que é outro uso da ICP-Brasil | Não é |
| 17 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps de empresas com sede no país | Trade-offs |
| 18 | [RWC 2025, Cryptographers' feedback on the ARF](https://iacr.org/submit/files/slides/2025/rwc/rwc2025/95/95_slides.pdf) | 2025 | Pesquisa prévia | O ARF não garante desvinculação; risco de rastrear o titular entre emissor e verificador | Não faz, Trade-offs |
