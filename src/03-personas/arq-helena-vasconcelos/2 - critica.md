# Atividade 3: Personas, crítica da rodada 1 (Helena Vasconcelos Prado, Arquiteta de Soluções)

Rodada 1 de 3. Meço cada troca pelo objetivo da atividade (personas que representem os usuários reais e sirvam para derivar funcionalidades) somado ao que a equipe já decidiu nas atividades 1 e 2: o piso de segurança, o mínimo de privacidade, o critério de lançamento e os dois primeiros verificadores, banco e plataforma [1][2].

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Cada persona traz o motivo para entrar, e a anotação "o produto tem dois lados" deixa claro que sem verificador não há uso. Isso dá peso ao custo de integração, que é o gargalo técnico da adoção [10].
- A Dona Cida traz celular simples e pouco pacote de dados como necessidade. É a restrição de aparelho que o app precisa respeitar [5].
- A Gerente do funil já pede integrar uma vez, por padrão aberto, e não guardar documento e selfie. Bate com a arquitetura decidida [2][21].

**Críticas**

- Não há persona de quem usa leitor de tela, embora a acessibilidade seja obrigação fora do ranking e critério de lançamento [2][6]. Sem ela, some o conflito entre a proteção contra vídeo injetado e uma captura do rosto acessível [17].
- A necessidade da Bia de "não perder a carteira ao trocar de celular" pode virar pedido de backup da chave, que é "nunca" [2][26]. E nenhuma titular traz o celular sem biometria forte, em que só o bloqueio de tela protege a chave [15].
- Os verificadores não dizem o que "válido" garante e o que não garante, nem a revogação sem consultar o emissor [2][22]. Sem isso, o banco pode ler "válido" como "é a pessoa", e a responsabilidade é dele [9].

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- Separar a idosa do trabalhador de celular de entrada mostra que a dor do golpe e a do aparelho são diferentes, e cada recorte vem com dado.
- As hipóteses dizem como testar. A H6 (celular sem biometria forte) é exatamente o que o time técnico precisa medir [15].
- O Edvaldo já traz o bloqueio de tela no lugar da biometria forte, e o Analista pede um resultado sem ambiguidade [2].

**Críticas**

- A Dona Socorro "empresta o celular" (H1), mas a consequência não aparece: quem segura o celular e conhece o PIN pode confirmar por ela [15]. Isso precisa estar na dor ou na necessidade, porque muda o desenho da confirmação.
- O Rafa, único titular de alta maturidade, não traz roubo, perda ou troca de aparelho. A recuperação refaz o vínculo [2], e essa dor fica sem dono.
- Os verificadores pedem "válido ou inválido sem ambiguidade", mas não o que "válido" não garante, nem a revogação sem consultar o emissor [2][22].

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- O PIN conhecido por quem ajuda a Cida transforma o bloqueio de tela no elo mais fraco do celular sem biometria forte. É modelagem de ameaça dentro da persona [15].
- O Lucas que espera a carteira de volta pelo backup expõe o choque com a chave nunca copiada [2][26]. A dor da recuperação fica real.
- A Bruna diz que "uma prova válida não diz se quem está do outro lado é o dono do aparelho". É o significado exato decidido na atividade 2 [2].

**Críticas**

- A Bruna junta banco e plataforma. O banco recebe a identidade e responde pela Res. CMN 4.753 [9]; a plataforma deve receber só "maior de 18", sem identidade nem rastreio [12][14]. Juntas, as necessidades se confundem.
- No ganho do Lucas, a chave "só sai do hardware com a biometria do dono". A chave não sai do hardware: a biometria só autoriza o uso dentro dele [25]. E no celular sem biometria forte, quem sabe o PIN também a usa [15].
- A Cida quer "desbloquear sem decorar senha nova", sem fonte. No celular sem biometria forte, o piso é um bloqueio de força mínima [2], que pode exigir trocar um PIN curto.

## Defesa e negociação

### Inegociáveis

1. **O piso de segurança aparece nas personas de titular.**
    - **O que é:** as personas trazem o celular sem biometria forte (só o bloqueio de tela libera a chave), quem ajuda e conhece o PIN, e a troca ou perda do aparelho resolvida por novo vínculo, nunca por cópia da chave.
    - **Por que:** é o piso decidido na atividade 2, fora do ranking [2]. Só a biometria Class 3 libera chaves; sem ela vale o bloqueio de tela [15][25]. Chave sincronizada e chave presa ao aparelho são coisas distintas [26].
    - **Importância para o produto:** funcionalidades tiradas de personas sem essas restrições prometem backup, atalho ou "só o dono destrava" onde isso não é verdade. É por aí que entra o caminho mais fraco.
2. **As personas de verificador trazem o que a verificação garante e como ela é feita.**
    - **O que é:** integrar uma vez, por padrão aberto; conferir a assinatura até a AC Raiz e a revogação sem consultar o emissor; saber que "válido" quer dizer assinatura conferida, credencial não revogada e prova ligada à chave do aparelho, e não que a pessoa diante dele é a descrita.
    - **Por que:** decisão da atividade 2 [2], com base em padrões abertos [21][22]. O custo de integrar carteira por carteira recai sobre quem verifica [10] (texto de fornecedor). O banco responde pela verificação [9].
    - **Importância para o produto:** sem isso, o verificador assume uma garantia que a prova não dá e erra a decisão de fraude, ou exige integração própria e não adota.
3. **O vínculo inicial tem quem possa ser barrado e quem opera a rota assistida.**
    - **O que é:** o conjunto traz quem usa leitor de tela ou tem tremor, que a proteção contra câmera virtual e vídeo injetado pode barrar, e quem opera o vínculo assistido na AR.
    - **Por que:** o vínculo é onde a confiança da cadeia nasce [16]; a proteção contra injeção é exigida e deve ser testada com esse público antes de valer, com rota assistida na AR [2][17]. A acessibilidade é obrigação [6].
    - **Importância para o produto:** sem essas personas, o time escolhe entre tirar a proteção (abre fraude) ou barrar quem é legítimo (fere a lei e o critério de lançamento). Com elas, as duas funcionalidades nascem juntas.

### Pontos em disputa

**1. Persona de quem usa leitor de tela**

- **Ponto:** ter ou não uma persona de titular com deficiência visual.
- **Minha resposta:** sim, o Beto, que pode ser barrado pela proteção do vínculo.
- **Por que coloquei:** a captura do rosto com proteção contra injeção é feita para quem enxerga; a persona obriga o time a desenhar a rota acessível e a assistida [2][17].
- **Importância para o produto:** acessibilidade é lei e critério de lançamento [2][6]; sem a persona, ela vira ajuste de tela no fim.
- **Resposta dos demais:** Caio (Lia) e Rafael (Jorge) têm a persona; Marina não criou e pediu que a UXR decidisse.
- **Minha posição:** não cedo (inegociável 3). A forma da persona fica com a UXR.
- **Proposta que eu assinaria:** uma persona de leitor de tela, no formato que a UXR escolher, com tremor como traço possível [2] e a rota assistida na AR nas necessidades.

**2. Divisão da baixa maturidade**

- **Ponto:** uma ou duas personas de baixa maturidade.
- **Minha resposta:** uma, a Lúcia, adulta da classe DE com celular de entrada.
- **Por que coloquei:** pela lente técnica, o aparelho é o mesmo: entrada, sem biometria forte, memória cheia [4][15].
- **Importância para o produto:** define o aparelho mínimo e o desbloqueio.
- **Resposta dos demais:** Caio separa a idosa (Dona Socorro) do trabalhador de entrada (Edvaldo); Marina junta os dois na Dona Cida (60+, classe DE); Rafael tem a Cida, de 50 anos.
- **Minha posição:** cedo. Recortar por idade é da área da UXR, e o argumento dela (golpe, ajuda de terceiros e deficiência crescem com a idade) é bom.
- **Proposta que eu assinaria:** duas personas, a idosa que pede ajuda e o trabalhador de celular de entrada, cada uma com o piso do inegociável 1 (bloqueio sem biometria forte, PIN conhecido por quem ajuda).

**3. Foco do titular de alta maturidade**

- **Ponto:** o que a persona de alta maturidade representa.
- **Minha resposta:** a Carla, que lê permissões e recusa opcionais.
- **Por que coloquei:** ela testa a promessa de privacidade e mostra o limite da desvinculação [2][27].
- **Importância para o produto:** evita prometer mais privacidade do que o mecanismo dá.
- **Resposta dos demais:** Marina (Bia) e Caio (Rafa) mostram a maioria que aceita tudo; Rafael (Lucas) traz roubo, troca de aparelho e expectativa de backup.
- **Minha posição:** cedo em parte. A própria fonte diz que a maioria aceita tudo [20]; a Carla que lê permissões era minoria. Não cedo a recuperação por novo vínculo (inegociável 1).
- **Proposta que eu assinaria:** uma titular de alta maturidade que aceita tudo, usa prova de idade e abertura de conta, e troca ou perde o celular; o limite da desvinculação fica como dor.

**4. Recuperação na troca de aparelho**

- **Ponto:** como a necessidade de "não perder a carteira" é escrita.
- **Minha resposta:** "perder o celular e refazer o vínculo" é dor; a necessidade é voltar a usar por novo vínculo.
- **Por que coloquei:** a chave nunca é copiada e a recuperação refaz o vínculo [2][26].
- **Importância para o produto:** uma necessidade escrita como "não perder" vira, no backlog, backup ou sincronização da chave, que é "nunca".
- **Resposta dos demais:** Marina (Bia: "não perder a carteira ao trocar de celular"); Rafael (Lucas espera o backup, como hipótese e dor); Caio não trata.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** "voltar a usar a carteira no celular novo por novo vínculo, com passo a passo claro" como necessidade; "refazer o vínculo" como dor; a expectativa de backup como hipótese.

**5. Quem é a persona do verificador**

- **Ponto:** decisor de negócio ou integrador técnico.
- **Minha resposta:** o engenheiro que integra (Igor, Paula).
- **Por que coloquei:** é quem implementa a validação da assinatura e da revogação [21][22].
- **Importância para o produto:** define o que a carteira entrega ao verificador.
- **Resposta dos demais:** Marina (Gerente do funil, Lia do checkout) e Caio (Analista, Conformidade) põem quem decide; Rafael põe a desenvolvedora (Bruna).
- **Minha posição:** cedo em parte. Quem decide a adoção é da área da PO e é quem paga [3]. Não cedo o conteúdo do inegociável 2.
- **Proposta que eu assinaria:** a persona é quem decide e responde pela verificação; as necessidades técnicas (padrão aberto, revogação sem consultar o emissor, o que "válido" garante e não garante) ficam no quadrante Necessidades.

**6. Um ou dois verificadores**

- **Ponto:** banco e plataforma juntos ou separados.
- **Minha resposta:** separados (Igor e Paula).
- **Por que coloquei:** o banco recebe identidade e responde pela Res. CMN 4.753 [9]; a plataforma recebe só a idade, sem identidade nem rastreio [12][14].
- **Importância para o produto:** juntas, as necessidades levam a plataforma a pedir a identidade "porque o banco pede".
- **Resposta dos demais:** Marina e Caio separam; Rafael junta na Bruna e já aponta que pode ser preciso separar.
- **Minha posição:** não cedo (inegociável 2).
- **Proposta que eu assinaria:** duas personas de verificador, uma por objetivo, como Marina e Caio já fazem.

**7. Persona da Autoridade de Registro**

- **Ponto:** incluir quem opera o vínculo inicial.
- **Minha resposta:** sim, a Sandra da AR.
- **Por que coloquei:** ela recebe quem foi barrado e conduz o vínculo assistido, auditada pelas regras do ITI [2][16].
- **Importância para o produto:** sem ela, a rota assistida decidida na atividade 2 não tem quem a use do outro lado do balcão.
- **Resposta dos demais:** ninguém criou. Todos citam o vínculo assistido na AR só como necessidade do titular.
- **Minha posição:** cedo em parte. Aceito marcá-la como persona de apoio, fora do núcleo titular e verificador, porque a AR emite e não usa a carteira [2]. Não cedo retirá-la sem que as necessidades dela passem a outra persona (inegociável 3).
- **Proposta que eu assinaria:** a Sandra fica como persona de apoio, marcada assim; se o facilitador a retirar, as necessidades dela (procedimento para quem usa leitor de tela, proteção contra injeção, atestação da chave) vão para a hipótese e para a persona de leitor de tela.

**8. Desbloqueio no celular sem biometria forte**

- **Ponto:** "desbloquear sem senha nova" ou bloqueio de força mínima.
- **Minha resposta:** destravar com o que já usa no celular, desde que o bloqueio tenha a força mínima.
- **Por que coloquei:** sem Class 3, só o bloqueio de tela libera a chave [15]; o piso exige força mínima [2].
- **Importância para o produto:** um PIN curto deixa quem pega o celular confirmar pelo titular.
- **Resposta dos demais:** Rafael (Cida: "desbloquear sem decorar senha nova", sem fonte, mas aponta o PIN curto como hipótese); Caio e Marina não tratam.
- **Minha posição:** não cedo (inegociável 1). Ajustei a minha própria redação, que também omitia a força mínima.
- **Proposta que eu assinaria:** "destravar com o bloqueio do próprio celular, com força mínima e explicação simples quando for preciso trocá-lo"; a troca de um PIN curto vira dor.

### Pontos de acordo

- Personas dos dois lados: titulares e verificadores.
- Titulares variados por maturidade digital e aparelho, não só por papel.
- Banco e plataforma do ECA Digital como os primeiros verificadores.
- Vínculo assistido na AR como rota de quem é barrado.
- A maioria aceita tudo na tela de consentimento [20].
- Golpe com dado pessoal como dor comum [7].
- Integrar uma vez, por padrão aberto, sem integração carteira a carteira.
- Fora por ora: o adolescente e o verificador leigo presencial.
- Aparência, rotina e falas são hipóteses.

## Posição e convergência

- **Cedo:** a divisão da baixa maturidade em idosa e trabalhador de entrada; a titular de alta maturidade passa a representar a maioria que aceita tudo; o verificador passa a ser quem decide e responde.
- **Cedo em parte:** a Sandra da AR vira persona de apoio.
- **Não cedo:** o piso de segurança nos titulares (bloqueio de força mínima, PIN conhecido por quem ajuda, recuperação por novo vínculo); dois verificadores com o que "válido" garante e não garante; a persona de leitor de tela.
- **O que mudou:** de seis para sete personas (entra a Dona Zélia); Carla, Igor e Paula reescritos; corrigi a minha própria omissão da força mínima do bloqueio.

## Versão remontada

Leio as personas pela lente técnica: que aparelho e que recursos cada uma tem, em quem ela confia e o que acontece com os dados dela em cada fluxo. As personas cobrem os dois lados (titular e verificador), mais uma persona de apoio que opera o vínculo inicial. Os titulares variam por maturidade digital e por aparelho [3][5]. O que não tem fonte está marcado como hipótese (H).

### Persona: Lúcia do celular de entrada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lúcia do celular de entrada. Mulher de uns 40 anos, diarista, com Android de entrada de tela trincada e memória quase cheia, que usa o Wi-Fi de casa (H) |
| Perfil | Classe DE, em que 87% acessam a internet só pelo celular [4]; ensino fundamental e habilidade digital baixa, que acompanha escolaridade e aparelho [5]; aparelho provavelmente sem biometria Class 3, em que só o bloqueio de tela libera a chave (H) [15][25]; público do teste no CRAS [2] |
| Comportamento | Usa poucos apps e apaga apps para liberar espaço (H); aceita o que a tela pede para terminar logo [20]; usa PIN curto ou padrão simples (H) |
| Necessidades | Abrir conta sem ir à agência e sem foto do documento [1][9]; app leve, que caiba no aparelho (H); bloqueio de força mínima explicado em palavras simples quando o celular não tem biometria forte [2][15]; entender o que vai sair [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie, alvo de fraude com foto sobreposta [18]; aviso de memória cheia (H) |
| O que eu ouço | "Baixa esse app que é mais fácil" (H) |
| O que eu penso | "Meu celular não aguenta mais um app" (H); "Não sei o que é obrigatório" [20] |
| O que eu falo | "Meu celular não tem digital" (H) |
| Dores | Aparelho limitado e pouca habilidade digital [4][5]; golpe com dado pessoal [7]; ter de trocar o PIN curto por um mais forte (H) |
| Ganhos | Fazer sozinha o compartilhamento no celular simples [2]; entregar só o necessário [1] |

### Persona: Dona Zélia que pede ajuda

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Zélia. Senhora de mais de 60 anos, de óculos para perto, que recebe o benefício pelo banco e chama o neto quando o app pede algo novo (H) |
| Perfil | 60 anos ou mais, com habilidade digital baixa (H) [5]; usa o celular para mensagem e banco (H); público de maturidade baixa, que no Butão precisou de capacitação para adotar a carteira [28] |
| Comportamento | Pede ajuda ao neto ou à atendente, que fica sabendo do PIN (H); empresta o celular (H); desconfia de link e de app novo por medo de golpe [19]; faz o que a tela manda [20] |
| Necessidades | Saber quem pede e ter certeza de que o pedido é verdadeiro [2]; que nada saia sem a confirmação dela, e não de quem segura o celular [2][15]; vínculo inicial com ajuda presencial na AR [2]; apoio no primeiro uso [28] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Avisos de golpe na TV e no WhatsApp [19] |
| O que eu ouço | "Não passa os seus dados para ninguém"; o neto dizendo "deixa que eu faço" (H) |
| O que eu penso | "Isso é do banco ou é golpe?" (H) |
| O que eu falo | "Meu neto é que mexe nisso" (H) |
| Dores | Golpe com dado pessoal [7]; quem ajuda conhece o PIN e pode confirmar por ela (H) [15]; não entender o que autorizou [20] |
| Ganhos | Fazer sozinha [2]; ouvir com clareza quem pede e o que vai sair [2] |

### Persona: Beto do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Beto do leitor de tela. Adulto cego que usa Android de gama média com leitor de tela e fone de ouvido o dia todo (H) |
| Perfil | Pessoa com deficiência visual, amparada pela LBI e pela WCAG [6]; maturidade alta com tecnologia assistiva e baixa tolerância a tela inacessível (H); pode ter tremor, público que o vínculo precisa atender [2] |
| Comportamento | Navega por gestos e voz (H); desiste quando um botão não tem rótulo ou a captura do rosto pede seguir um alvo na tela (H); usa banco pelo celular, como 75% das transações bancárias [8] |
| Necessidades | Vínculo com proteção contra câmera virtual e vídeo injetado testada com leitor de tela antes de valer, ou vínculo assistido na AR [2][17]; tela de consentimento lida em ordem lógica [6]; desbloqueio pela digital, sem depender de ver a tela (H) [25] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo (percebo) | Botões sem rótulo e capturas de selfie que pedem "centralize o rosto" (H) |
| O que eu ouço | O leitor de tela lendo campos fora de ordem (H); "Para sua segurança, vá até uma agência" (H) |
| O que eu penso | "A segurança deles vira barreira para mim" (H) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (H) |
| Dores | Prova de vida feita para quem enxerga (H); a proteção contra vídeo injetado pode barrá-lo se não for testada com o seu público [2][17] |
| Ganhos | Fazer sozinho o vínculo e o compartilhamento [2][6]; ouvir, antes de confirmar, quem pede e o que vai sair [2] |

### Persona: Carla conectada

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Carla conectada. Adulta de uns 28 anos, com celular de ponta e biometria forte, que resolve banco, compras e streaming pelo celular (H) |
| Perfil | Maturidade digital alta [5]; aparelho com biometria Class 3 ou Face ID, que autoriza o uso da chave no hardware [25]; já recebeu tentativa de golpe com dado pessoal, como 32% dos usuários [7]; usa plataformas que não podem aceitar autodeclaração de idade [13] |
| Comportamento | Aceita tudo na tela de consentimento para seguir, como a maioria [20]; usa banco pelo celular [8]; troca de aparelho a cada poucos anos e espera que tudo volte pelo backup (H) |
| Necessidades | Provar "maior de 18" sem revelar quem é [12][14]; abrir conta sem deixar selfie em cada banco [1]; voltar a usar a carteira no celular novo ou após roubo por novo vínculo, com passo a passo claro e sem cópia da chave [2][26]; ver o histórico, guardado só no aparelho [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem CPF e foto para tudo [1]; notícias de golpe [7][19] |
| O que eu ouço | "Faz backup que você não perde nada" (H) |
| O que eu penso | "Se roubarem o celular, levam a minha identidade?" (H); "Por que refazer tudo no aparelho novo?" (H) |
| O que eu falo | "Não dá para sincronizar?" (H) |
| Dores | Refazer o vínculo na troca, perda ou roubo do aparelho [2]; promessa de privacidade maior que o mecanismo: mdoc e SD-JWT não impedem o cruzamento entre verificadores [2][27] |
| Ganhos | Prova de idade ou abertura de conta com um toque e a biometria [2]; chave que só é usada dentro do hardware, depois da biometria dela [25] |

### Persona: Igor do onboarding

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Igor do onboarding. Líder de onboarding digital de um banco de varejo grande, entre o painel de conversão, a prevenção a fraude e o time que integra com sistemas legados (H) |
| Perfil | Banco grande, de maturidade alta, mas preso a legado e conformidade; domina KYC e conhece pouco de credenciais verificáveis [3]; o banco responde pela verificação de identidade na abertura de conta [9]; decide a adoção com o jurídico e o compliance (H) |
| Comportamento | Mede conversão e fraude a cada mudança no cadastro [3]; integra fornecedor por fornecedor e reluta em adicionar mais um (H) [10]; pede especificação e ambiente de teste antes do piloto (H) |
| Necessidades | Integrar uma vez, por protocolo aberto, para todas as carteiras [10][11][21]; validar a assinatura até a AC Raiz e a revogação sem consultar o emissor a cada uso [22]; saber que "válido" garante assinatura, credencial não revogada e chave do aparelho, mas não que a pessoa diante dele é a descrita [2]; menos fraude sem guardar documento e selfie [1][18] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Fraude de documento na abertura de conta, com foto sobreposta [18]; abertura de conta com carteira testada em 13 países europeus [11] |
| O que eu ouço | "Integrar cada carteira e cada emissor é caro" [10]; "Quem responde se a prova estiver errada?" [9] |
| O que eu penso | "A assinatura ICP-Brasil vale o quê no meu processo?" [23]; "E se a carteira mentir sobre a chave do aparelho?" (H) |
| O que eu falo | "Qual padrão vocês seguem?"; "O Banco Central aceita isso?" (H) |
| Dores | Custo de integração [10]; responsabilidade regulatória [9]; documento e selfie guardados que viram passivo [1] |
| Ganhos | Menos fraude cadastral e menos dado sensível guardado [2]; uma integração para várias carteiras [21] |

### Persona: Paula da plataforma

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Responsável pela aferição de idade em uma plataforma online grande, entre o jurídico, o prazo legal e a meta de conversão (H) |
| Perfil | Plataforma grande, de maturidade alta; conhece a obrigação e pouco de ZKP [3]; sujeita ao ECA Digital, com multa de até 10% do faturamento [13]; decide o método com o jurídico (H) |
| Comportamento | Compara fornecedores pelo atrito no cadastro (H); acompanha as orientações preliminares da ANPD [12] |
| Necessidades | Receber só "maior de 18", sem identidade e sem dado que permita rastrear o usuário [12][14]; aceitar a prova sem integrar carteira por carteira [21]; saber o que "válido" garante e o que não garante [2]; baixo atrito para não perder usuário [3] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Autodeclaração que deixou de valer [13]; o modelo europeu de prova de idade sem vincular transações [14] |
| O que eu ouço | "A ANPD cita credenciais verificáveis como exemplo, não como obrigação" [12] |
| O que eu penso | "Se eu guardar o documento, viro alvo de vazamento" (H); "Quantos usuários vão ter a carteira?" (H) |
| O que eu falo | "Preciso de algo que o regulador aceite" (H) |
| Dores | Multa e perda de usuários [3][13]; norma ainda preliminar [12] |
| Ganhos | Conformidade com menos dado guardado [12]; fluxo rápido no celular do usuário (H) |

### Persona: Sandra da AR (persona de apoio)

Persona de apoio: opera o vínculo inicial e a rota assistida. Não é titular nem verificador, porque a AR emite e não usa a carteira [2].

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, que atende no balcão e por videoconferência (H) |
| Perfil | Opera o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [16]; recebe quem foi barrado pela checagem automática, no vínculo assistido [2] |
| Comportamento | Segue o procedimento à risca porque é auditada (H) [16]; confere documento e rosto e desconfia de imagem em vídeo (H) [17] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive para quem usa leitor de tela ou tem tremor [2]; saber que a chave da carteira está no hardware, pela atestação conferida no vínculo [24]; proteção contra câmera virtual e vídeo injetado [17] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Tentativas de fraude de documento e de vídeo injetado no cadastro [17][18] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (H) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (H) [16] |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [16] |
| Dores | Fila de pessoas barradas no app (H); vídeo injetado no canal de captura [17] |
| Ganhos | Vínculo seguro feito uma vez, sem refazer a cada uso [1]; trilha de auditoria que prove o que foi conferido (H) |

### Hipóteses

- Lúcia e Dona Zélia usam celular sem biometria Class 3 e PIN curto. Não achei dado público por faixa de preço; medir em protótipo com aparelhos de entrada e com a base dos primeiros usuários.
- Quem ajuda Dona Zélia conhece o PIN e pode confirmar por ela. Se for verdade, "o titular confirmou" pode ser outra pessoa; levar à modelagem de ameaças e validar no teste do CRAS.
- Os dados por idade (acesso só pelo celular entre os idosos) estão nas fontes de colegas, que não abri; entram nesta versão quando conferidos.
- Beto destrava pela digital e não pelo rosto; a prova de vida atual é feita para quem enxerga. Validar com usuários de leitor de tela.
- Carla espera que a carteira volte pelo backup. Choca com a chave nunca copiada [2][26]; o texto e o fluxo da recuperação precisam tratar isso.
- Igor e Paula decidem com o jurídico, relutam em mais um fornecedor e pedem ambiente de teste. A dor do custo de integração tem fonte [10]; o comportamento não.
- Sandra atende por vídeo, vê fila de barrados e quer trilha de auditoria. Fica como persona de apoio até o facilitador decidir.
- Aparência, rotinas e falas entre aspas sem número de fonte são imaginadas.
- Ficaram de fora, por falta de fonte ou de objetivo: o adolescente barrado pela prova de idade e o verificador leigo presencial, que depende da apresentação sem internet, marcada como "ainda não" [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Público, problema do cadastro com documento e selfie, vínculo só no início | Lúcia, Carla, Igor, Sandra |
| 2 | É, não é, faz e não faz (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança, chave nunca copiada, recuperação por novo vínculo, significado de "válido", vínculo assistido, critério do CRAS, desvinculação "ainda não" | Críticas, inegociáveis, todos os pontos, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Maturidade, valores e temores de bancos, plataformas e cidadãos | Pontos 2 e 5, Igor, Paula |
| 4 | [Cetic.br, TIC Domicílios 2025, resumo executivo](https://www.cetic.br/media/docs/publicacoes/2/pt-br/20260511173151/tic_domicilios_2025_resumoexecutivo%20pt.pdf) | 2026 | Pesquisa nova (versão individual) | 87% da classe DE acessa só pelo celular | Ponto 2, Lúcia |
| 5 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidade digital acompanha escolaridade e aparelho | Crítica a Marina, Lúcia, Dona Zélia, Carla |
| 6 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Crítica a Marina, inegociável 3, ponto 1, Beto |
| 7 | [Cetic.br, Privacidade e Proteção de Dados 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais | Acordos, Lúcia, Dona Zélia, Carla |
| 8 | [Teletime, Pesquisa Febraban de Tecnologia Bancária 2025](https://teletime.com.br/11/06/2025/tres-em-cada-quatro-operacoes-bancarias-sao-feitas-com-celular/) | 2025 | Pesquisa nova (versão individual) | 75% das transações bancárias de 2024 pelo celular | Beto, Carla |
| 9 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Críticas, inegociável 2, ponto 6, Lúcia, Igor |
| 10 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Elogio a Marina, inegociável 2, Igor |
| 11 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta com carteira testada em 13 países | Igor |
| 12 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreabilidade vedada; documento preliminar | Crítica a Rafael, ponto 6, Carla, Paula |
| 13 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | Carla, Paula |
| 14 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor identidade nem vincular transações | Crítica a Rafael, ponto 6, Carla, Paula |
| 15 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria Class 3, o bloqueio de tela libera a chave | Críticas, inegociável 1, pontos 2 e 8, Lúcia, Dona Zélia |
| 16 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Inegociável 3, ponto 7, Sandra |
| 17 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Crítica a Marina, inegociável 3, ponto 1, Beto, Sandra |
| 18 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento na abertura de conta, com foto sobreposta | Lúcia, Igor, Sandra |
| 19 | [Folha PE, validação do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Golpe como dor real na identidade digital | Dona Zélia, Carla |
| 20 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Ponto 3, acordos, Lúcia, Dona Zélia, Carla |
| 21 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Elogio a Marina, inegociável 2, ponto 5, Igor, Paula |
| 22 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação sem consultar o emissor a cada uso | Críticas a Marina e Caio, inegociável 2, ponto 5, Igor |
| 23 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Presunção de veracidade do que é assinado na ICP-Brasil | Igor |
| 24 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | Sandra |
| 25 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a biometria Class 3 libera chaves do Keystore; a chave fica no hardware | Crítica a Rafael, inegociável 1, Lúcia, Beto, Carla |
| 26 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Atividade 2 | Distingue chave sincronizada de chave presa ao aparelho | Críticas a Marina e Rafael, inegociável 1, ponto 4, Carla, Hipóteses |
| 27 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Ponto 3, Carla |
| 28 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Público de maturidade baixa a média exigiu capacitação | Dona Zélia |
