# Atividade 4: Jornadas dos usuários (versão de Helena Vasconcelos Prado, Arquiteta de Soluções)

Descrevo como cada persona alcança o objetivo **hoje**, sem a carteira. Escolhi as combinações em que a jornada passa pelos pontos de confiança que a arquitetura vai substituir: onde a identidade é conferida, quem recebe o rosto e o documento e o que acontece quando o aparelho falha. Ficam de fora as jornadas de Dona Cida, Lia e Paula: os pontos de falha delas (ajuda de terceiros, captura do rosto sem visão e integração do verificador) aparecem aqui como variações ou anotações, e deixo a priorização final para a junção. O que não tem fonte é hipótese.

## Jornada: Edvaldo do bico e abrir uma conta para receber pagamentos

| Passo | Descrição |
|---|---|
| Ponto de partida | Termina um conserto, e o cliente quer pagar por Pix, mas ele não tem conta própria (hipótese) [1] |
| 1 | Pergunta a um conhecido qual banco "abre conta na hora" (hipótese) [1] |
| 2 | Apaga fotos e apps para liberar espaço e baixa o app do banco (hipótese) [1] |
| 3 | Espera chegar ao Wi-Fi de casa ou do vizinho para continuar [3] |
| 4 | Digita CPF e dados e aceita os termos sem ler [4] |
| 5 | Fotografa o documento e tira a selfie com a câmera do celular barato (hipótese) |
| 6 | Espera o banco conferir a identidade dele [5] |
| 7 | Recebe a conta aprovada e cadastra a chave Pix (hipótese) |
| Objetivo atingido | Passa a chave ao cliente e recebe o pagamento |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** o cadastro reprova a selfie ou o documento sem explicar. Ele tenta outro banco, o que deixa documento e selfie em mais uma empresa, ou desiste e recebe na conta de um parente (hipótese).
- **Excepcional:** descobre que já existe conta aberta no nome dele, porque os desbancarizados são o alvo principal da fraude de documento [6].

**Anotações (visão técnica)**

- O ponto de confiança está no passo 6: cada banco confere sozinho a foto do documento e a selfie, e é aí que entra a foto sobreposta [6]. Cada tentativa espalha o rosto dele por mais um fornecedor.
- Dependências que a jornada já mostra: espaço no aparelho, Wi-Fi e câmera. Se a carteira entrar aqui, o vínculo inicial tem as mesmas dependências e, se falhar, leva à AR [2].
- Na variação excepcional, o vínculo inicial precisa estar preparado para um titular cuja identidade já foi usada por um fraudador.

## Jornada: Bia do Pix e liberar um recurso que pede prova de idade

| Passo | Descrição |
|---|---|
| Ponto de partida | No ônibus para o trabalho, abre um app de jogos ou de rede social para entrar numa live (hipótese) [1] |
| 1 | Toca no recurso, e a plataforma pede que confirme a idade, como fazem quase todos os serviços depois do cadastro [8][7] |
| 2 | Vê as opções: selfie, documento com foto ou cartão de crédito [7] |
| 3 | Escolhe um dos métodos oferecidos [7] |
| 4 | Envia o que o método pede, e a selfie pode vir junto com o documento [7] |
| 5 | Aceita os termos do fornecedor que faz a checagem, sem ler [4][8] |
| 6 | Espera a resposta (hipótese) |
| Objetivo atingido | Entra na live |

**Variações**

- **Otimista:** a plataforma estima a idade pelo jeito como ela navega, e Bia não envia nada [7].
- **Pessimista:** a checagem falha ou demora, e ela desiste do recurso ou vai para outra plataforma (hipótese). A fonte não descreve o caminho de recurso quando a estimativa erra [7].
- **Excepcional:** o fornecedor reaproveita uma idade já confirmada em outra plataforma parceira, e ela não refaz nada [7].

**Anotações (visão técnica)**

- No passo 5, o que ela envia (rosto, documento ou cartão) pode ir para um fornecedor terceirizado, e 11 de 25 serviços já terceirizam [8]. Quem consegue correlacionar: o fornecedor que atende várias plataformas pode saber em quais delas Bia verificou a idade (hipótese).
- A variação excepcional é conveniente, mas é exatamente a correlação entre serviços que a desvinculação forte evitaria, e que o produto ainda não garante [2].
- A checagem por selfie pode ser enganada por deepfake [7][11].

## Jornada: Bia do Pix e voltar a usar banco e serviços depois do roubo do celular

| Passo | Descrição |
|---|---|
| Ponto de partida | Voltando do trabalho à noite, tem o celular roubado, como cerca de 917 mil pessoas em 2024 [10] |
| 1 | Pede emprestado o celular ou o computador de alguém [9] |
| 2 | Entra na conta gov.br e emite o alerta no Celular Seguro, que avisa a operadora e os bancos [9] |
| 3 | Bloqueia o aparelho pela conta Google ou Apple [9] |
| 4 | Liga para a operadora e bloqueia a linha [9] |
| 5 | Registra o boletim de ocorrência online [9] |
| 6 | Troca as senhas de e-mail, redes e banco em outro aparelho [9] |
| 7 | Compra outro celular e recupera o número com um chip novo (hipótese) |
| 8 | Reinstala os apps e refaz no banco a validação do aparelho novo (hipótese) |
| Objetivo atingido | Volta a pagar e a entrar nos serviços pelo celular novo |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** sem outro aparelho e sem conseguir entrar no gov.br, ela depende de uma pessoa de confiança já cadastrada para emitir o alerta [9]. Até lá, quem roubou e conhece o bloqueio de tela usa os apps (hipótese).
- **Excepcional:** o celular é bloqueado só na rede, mas quem roubou o liga num Wi-Fi e ainda abre apps [9].

**Anotações (visão técnica)**

- O passo crítico é o tempo entre o roubo e o passo 2: tudo o que o ladrão faz nesse intervalo vale como se fosse ela. A fonte mostra que o bloqueio do Android só pega quando o aparelho volta à internet [9].
- Há dependência circular: entrar no gov.br pode exigir o próprio celular roubado (hipótese). Para a carteira, a equipe já decidiu que a recuperação refaz o vínculo e que nada pula esse passo [2]. Fica a pergunta de como Bia revoga a credencial antiga nesse intervalo, e quem pode pedir isso por ela.

## Jornada: Gerente do funil e reduzir a fraude na abertura de conta sem perder clientes

| Passo | Descrição |
|---|---|
| Ponto de partida | Na segunda de manhã, vê no painel uma alta de contas abertas com documento falso (hipótese) [1][6] |
| 1 | Reúne a prevenção à fraude para olhar os casos de foto sobreposta e de deepfake [6][11] |
| 2 | Mede o efeito de cada mudança no cadastro sobre conversão e fraude [1] |
| 3 | Leva ao jurídico e ao compliance a dúvida sobre quem responde pela conta fraudulenta [5] |
| 4 | Busca alternativas, e o time técnico pede padrão aberto e ambiente de teste (hipótese) [1] |
| 5 | Roda um piloto com um grupo de clientes (hipótese) |
| Objetivo atingido | Compara conversão e fraude com o fluxo atual e decide o que fica |

**Variações**

- **Principal:** a da tabela.
- **Pessimista:** cada alternativa exige integração própria e o custo recai sobre o banco [12], então o piloto não sai do papel (hipótese).
- **Excepcional:** a auditoria ou o regulador pede ao banco o que ele conferiu e guardou de uma conta fraudulenta (hipótese) [5].

**Anotações (visão técnica)**

- O banco guarda documento e selfie porque é a única evidência de que conferiu [5]. Uma prova assinada só substitui isso se o banco puder guardá-la e conferi-la depois, com a assinatura até a AC Raiz e o estado de revogação na data [2].
- "Válido" não quer dizer que a pessoa diante do celular é a descrita [2]. A gerente precisa saber isso antes do passo 5, para não esperar da prova o que ela não garante.
- A leitura do funil (passo 2) é da PO.

## Dúvidas e premissas

- Não encontrei pesquisa pública com a taxa de abandono na abertura de conta com documento e selfie no Brasil. Os passos 5 e 6 da jornada do Edvaldo são hipóteses para pesquisa com usuários e com bancos.
- Para a pesquisa com usuários: na prova de idade, qual método a Bia prefere, e por quê?
- Como o Edvaldo contesta hoje uma conta aberta no nome dele por fraude, e isso precisa acontecer antes de abrir a dele?
- A página do Mercado Pago sobre documentos para abrir conta não abriu, e não a usei.
- As regras finais da ANPD sobre aferição de idade não estavam nas fontes que li. A jornada da Bia descreve o que as plataformas faziam no início de 2026 [7].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Personas (`src/03-personas/personas.md`) | 2026 | Decisão da equipe | Comportamentos, dores e hipóteses de Edvaldo, Bia e Gerente do funil | Todas as jornadas |
| 2 | Atividade 2, revisão 1 (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Vínculo assistido na AR, recuperação por novo vínculo, significado de "válido", desvinculação "ainda não" | Anotações |
| 3 | [Cetic.br, TIC Domicílios 2024, principais resultados](https://cetic.br/media/analises/tic_domicilios_2024_principais_resultados.pdf) | 2024 | Atividade 3 | 37% das classes DE usam só o Wi-Fi | Edvaldo, passo 3 |
| 4 | [Habib et al., FTC PrivacyCon](https://www.ftc.gov/system/files/ftc_gov/pdf/PrivacyCon-2022-Habib-Li-Young-Cranor-Okay-whatever-An-Evaluation-of-Cookie-Consent-Interfaces.pdf) | 2022 | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Edvaldo, passo 4; Bia (idade), passo 5 |
| 5 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura de conta e responde por ela | Edvaldo, passo 6; Gerente, passo 4 e anotações |
| 6 | [Serasa Experian, uma tentativa de fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento com foto sobreposta; desbancarizados são o alvo principal | Edvaldo, excepcional; Gerente |
| 7 | [Olhar Digital, como as plataformas querem conferir idades](https://olhardigital.com.br/2026/02/11/internet-e-redes-sociais/entenda-como-plataformas-digitais-planejam-conferir-idades/) | 2026 | Pesquisa nova | Opções de selfie, documento ou cartão; estimativa pela navegação; fornecedores terceiros; reuso de idade entre parceiros; risco de deepfake | Bia (idade) |
| 8 | [Cetic.br, Práticas de aferição de idade em 25 serviços digitais](https://cetic.br/media/analises/Ceticbr_Estudo_Afericao_Idade_Servicos_Digitais_Criancas.pdf) | 2025 | Atividade 3 | 21 de 25 serviços não aferem no cadastro; 11 de 25 terceirizam | Bia (idade), passos 1 e 5 |
| 9 | [Exame, perdi o celular: como ativar o bloqueio remoto](https://exame.com/tecnologia/examelab/perdi-o-celular-e-agora-como-ativar-o-bloqueio-remoto-no-android-e-no-iphone/) | 2026 | Pesquisa nova | Passos após o roubo: bloqueio remoto, Celular Seguro com gov.br, operadora, boletim e troca de senhas; pessoa de confiança; Wi-Fi ainda abre apps | Bia (roubo) |
| 10 | [Mobile Time, estelionato digital sobe (Anuário FBSP)](https://www.mobiletime.com.br/noticias/25/07/2025/estelionato-digital-sobe/) | 2025 | Atividade 3 | Cerca de 917 mil celulares roubados ou furtados em 2024 | Bia (roubo), ponto de partida |
| 11 | [Canaltech, fraudes com imagens no gov.br](https://canaltech.com.br/seguranca/fraudes-com-imagens-no-govbr-mostram-por-que-biometria-sozinha-nao-basta/) | 2026 | Atividade 1 | Deepfake contra a validação facial | Bia (idade), anotações; Gerente, passo 1 |
| 12 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | O custo de integrar cada carteira e emissor recai sobre quem verifica. Texto de fornecedor | Gerente, pessimista |
