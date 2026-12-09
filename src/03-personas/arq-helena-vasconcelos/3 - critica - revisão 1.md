# Atividade 3: Personas, crítica da rodada 2 (Helena Vasconcelos Prado, Arquiteta de Soluções)

Rodada 2 de 3. Meço cada troca pelo objetivo da atividade (personas que representem os usuários reais e sirvam para derivar funcionalidades) somado ao que a equipe já decidiu nas atividades 1 e 2: o piso de segurança, o mínimo de privacidade, o critério de lançamento e os dois primeiros verificadores, banco e plataforma [1][2]. As versões lidas são as remontadas da rodada 1 [29].

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- A Bia passou a precisar de "recuperar a carteira refazendo o vínculo", e o backup virou fala e hipótese. Respeita a chave nunca copiada [2][26].
- O Edvaldo já diz que o celular pode não ter biometria forte e que então vale o bloqueio de tela [2][15].
- A Gerente do funil traz o que o "válido" garante e o que não garante, ao lado da responsabilidade do banco [2][9].

**Críticas**

- O Edvaldo destrava "pelo bloqueio de tela que já usa", sem a força mínima do piso [2]. Com um PIN curto, quem pega o celular confirma por ele [15].
- A Dona Cida e a Bia não dizem que aparelho têm nem o que destrava a chave. Na Dona Cida, a parente que conhece o bloqueio fica só no comportamento, e falta a necessidade de que só ela confirme [2][15].
- A Lia "usa o banco pelo celular, como 78% das transações" repete o erro apontado na minha versão: pela descrição que a própria Marina faz da fonte dela (Febraban 2026), o dado é de transações, e não de pessoas com deficiência. É o mesmo tipo de dado da minha fonte [8].

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A Dona Socorro reúne 60 anos ou mais, a ajuda do parente que conhece o PIN e o bloqueio de tela [2]. O Edvaldo que empresta o celular estende a mesma ameaça ao trabalhador.
- O Rafa precisa "entender por que precisa refazer o vínculo no aparelho novo". É a necessidade escrita do jeito que não vira backup no backlog [2][26].
- As hipóteses H4 e H6 viram protótipo com aparelhos de entrada, que é o teste que o time técnico precisa fazer [15].

**Críticas**

- A Dona Socorro e o Edvaldo destravam "pelo bloqueio de tela", sem a força mínima [2][15].
- A Paula pede só um "resultado claro de válido ou inválido". Falta o que o válido não garante: que quem segura o celular é o titular [2]. Na prova de idade, isso é o adolescente com o celular desbloqueado de um adulto (opinião da minha área).
- Pergunto, sem opinar, porque o recorte de público é da área do Caio: o Rafa tem "uns 22 anos" numa faixa de 18 a 29, e o dado usado é de 16 a 24 anos. Esse recorte sustenta a idade da persona?

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- A Dona Cida junta idade, tremor, a neta que conhece o PIN e o PIN curto. O piso de segurança aparece inteiro numa persona [15].
- O Lucas pergunta "não dá para sincronizar como a passkey?" e precisa recuperar sabendo que o vínculo é refeito. É a distinção entre chave sincronizada e chave presa ao aparelho [26].
- A Sandra fica como secundária com a atestação da chave e o vídeo injetado nas necessidades, que nenhuma outra versão preserva [17][24].

**Críticas**

- O Edvaldo destrava "com o bloqueio que já usa". A hipótese de que o padrão simples é o elo mais fraco não chega à necessidade, e o piso pede força mínima [2].
- A Lia do checkout pede só um "resultado claro de válido ou inválido", sem o que o válido não garante [2]. E o nome colide com a Lia do leitor de tela, que Marina e Caio usam.

## Resposta às críticas recebidas

- **Aceito (Caio, Rafael):** o dado de 75% das transações bancárias pelo celular não descreve quem usa leitor de tela [8]. Saiu da persona.
- **Aceito (Marina, Caio, Rafael):** a Carla que lê permissões era minoria [20]. Já cedido na rodada 1; agora adoto também o nome e o recorte dos colegas (Bia).
- **Aceito (Marina, Rafael):** o Igor e a Paula eram técnicos. Adoto a Gerente do funil, que decide e responde, e mantenho na Paula quem decide o método. As necessidades técnicas ficam nas duas.
- **Aceito em parte (Marina):** a AR emite e não usa a carteira [2], e por isso a Sandra sai do conjunto de personas. Rejeito que ela traga "o processo do emissor" para o produto: a proteção contra vídeo injetado e a conferência da atestação no vínculo são funções da própria carteira, decididas na atividade 2 [2]. Essas necessidades ficam registradas.
- **Aceito (Caio):** faltava persona de 60 anos ou mais. Já corrigido na rodada 1 com a Dona Zélia, agora Dona Cida.

## Defesa e negociação

### Inegociáveis

1. **O piso de segurança aparece nas personas de titular.** Permanece.
    - **O que é:** cada titular diz que aparelho tem e o que destrava a chave; o celular sem biometria forte usa bloqueio de tela **de força mínima**; quem ajuda e conhece o PIN aparece; a troca ou perda do aparelho se resolve por novo vínculo, nunca por cópia da chave.
    - **Por que:** é o piso decidido na atividade 2, fora do ranking [2]. O que destrava a chave em cada aparelho é área e inegociável de Rafael [15][25]. Para a arquitetura, a consequência é que, no celular sem biometria forte, quem conhece o bloqueio de tela consegue confirmar pelo titular, e esse vira o caminho mais fraco da cadeia de confiança. Chave sincronizada e chave presa ao aparelho são coisas distintas [26].
    - **Importância para o produto:** a funcionalidade "destrava com o bloqueio que já usa" aceita um PIN de quatro dígitos que a neta ou o ladrão conhece. É por aí que entra o caminho mais fraco.
2. **As personas de verificador trazem o que a verificação garante e como ela é feita.** Permanece.
    - **O que é:** integrar uma vez, por padrão aberto; saber que "válido" quer dizer assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave do aparelho, e não que a pessoa diante dele é a descrita.
    - **Por que:** decisão da atividade 2 [2], com base em padrões abertos [21][22]. O custo de integrar carteira por carteira recai sobre quem verifica [10] (texto de fornecedor). O banco responde pela verificação [9].
    - **Importância para o produto:** sem isso, o verificador assume uma garantia que a prova não dá e erra a decisão de fraude ou de idade, ou exige integração própria e não adota.
3. **O vínculo inicial tem quem possa ser barrado, e as necessidades de quem opera a rota assistida ficam registradas.** Mudou.
    - **O que é:** o conjunto traz quem usa leitor de tela, que a proteção contra câmera virtual e vídeo injetado pode barrar. As necessidades de quem opera o vínculo assistido na AR ficam registradas, como persona ou como parceira.
    - **O que mudou:** antes eu exigia a persona da AR. O argumento de Marina e Caio se sustenta: a AR emite e não usa a carteira, e não está nos objetivos [2]. O que não cedo são as necessidades, e não a forma.
    - **Por que:** o vínculo é onde a confiança da cadeia nasce [16]; a proteção contra injeção é exigida e deve ser testada com esse público antes de valer, com rota assistida na AR [2][17]. A acessibilidade é obrigação [6].
    - **Importância para o produto:** sem isso, o time escolhe entre tirar a proteção (abre fraude) ou barrar quem é legítimo (fere a lei e o critério de lançamento).

### Pontos em disputa

**1. Força mínima do bloqueio no celular sem biometria forte**

- **Ponto:** a necessidade diz "destravar com o bloqueio que já usa" ou "com o bloqueio que já usa, se tiver a força mínima".
- **Minha resposta:** destravar com o bloqueio do próprio celular, desde que tenha a força mínima, com explicação simples quando for preciso trocá-lo.
- **Por que coloquei:** o mecanismo que libera a chave no celular sem biometria forte é área de Rafael [15]. Para a arquitetura, quem conhece o bloqueio consegue confirmar pelo titular, e um bloqueio fraco vira o caminho mais fraco da cadeia de confiança. Por isso o piso decidido na atividade 2 pede força mínima [2].
- **Importância para o produto:** um PIN curto, conhecido por quem ajuda, deixa outra pessoa confirmar pelo titular. A necessidade sem a força mínima vira, no backlog, aceitar qualquer bloqueio.
- **Resposta dos demais:** Marina, Caio e Rafael escrevem "destravar pelo bloqueio de tela que já usa", sem a força mínima. Rafael registra o PIN curto como elo mais fraco, mas só nas hipóteses.
- **Minha posição:** não cedo (inegociável 1).
- **Proposta que eu assinaria:** necessidade "destravar com o bloqueio do próprio celular, com força mínima, e explicação simples quando for preciso trocá-lo"; dor "ter de trocar o PIN curto por um mais forte" (hipótese). Assim fica a palavra de Marina, Caio e Rafael ("o que já usa") e a força mínima do piso.

**2. Aparelho e destravamento em cada titular**

- **Ponto:** toda persona titular diz que aparelho tem e o que destrava a chave nele.
- **Minha resposta:** sim, um item curto no Perfil de cada titular.
- **Por que coloquei:** o que destrava a chave em cada aparelho é área e inegociável de Rafael [15][25]. Para a arquitetura, isso decide quem consegue confirmar pelo titular e onde fica o caminho mais fraco da cadeia de confiança.
- **Importância para o produto:** sem isso, o time desenha só para o celular de ponta e descobre o celular de entrada no piloto.
- **Resposta dos demais:** Rafael tem o mesmo inegociável e cumpre nas quatro titulares; Caio cumpre nas quatro; Marina cumpre só no Edvaldo.
- **Minha posição:** não cedo (inegociável 1, que coincide com o inegociável 1 de Rafael).
- **Proposta que eu assinaria:** a Dona Cida e a Bia de Marina ganham um item de aparelho (entrada, provavelmente sem Class 3; e ponta, com Class 3 ou Face ID), e a Dona Cida ganha a necessidade "que nada saia sem a confirmação dela, e não de quem segura o celular".

**3. O que o "válido" não garante, na persona da plataforma**

- **Ponto:** a plataforma pede só "resultado claro de válido ou inválido" ou também o que o válido não garante.
- **Minha resposta:** as duas personas de verificador sabem o que o válido garante e o que não garante.
- **Por que coloquei:** é o significado decidido na atividade 2 [2]. A revogação já está dentro dele ("credencial não revogada"), e por isso não peço item à parte para ela.
- **Importância para o produto:** a plataforma que lê "válido" como "o usuário é maior de idade" não prevê o adolescente que usa o celular desbloqueado de um adulto (hipótese, opinião da minha área). A responsabilidade pelo método fica com ela [12][13].
- **Resposta dos demais:** Marina põe as duas metades na Gerente do funil e só "o que o válido garante" na Nina; Caio (Paula) e Rafael (Lia do checkout) põem só o resultado claro.
- **Minha posição:** não cedo (inegociável 2). Cedo o item à parte da revogação sem consultar o emissor, que já é decisão fechada [2] e cabe no significado do válido.
- **Proposta que eu assinaria:** nas duas personas de verificador, "saber o que o 'válido' garante (assinatura conferida até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular)", junto com o "resultado claro" de Caio e Rafael.

**4. Quem opera o vínculo assistido (AR)**

- **Ponto:** a agente da AR é persona, persona secundária ou parceira fora do conjunto.
- **Minha resposta:** na rodada 1, persona de apoio (Sandra).
- **Por que coloquei:** é quem recebe quem foi barrado e confere o vínculo, auditada pelas regras do ITI [2][16].
- **Importância para o produto:** sem as necessidades dela, a rota assistida decidida na atividade 2 não tem procedimento nem capacidade.
- **Resposta dos demais:** Marina põe a AR como parceira, nas anotações; Caio põe nas dúvidas, como secundária se o facilitador confirmar; Rafael mantém como secundária e deixa o escopo com a PO.
- **Minha posição:** cedo em parte (inegociável 3, que mudou). O escopo é da PO. Fica de fora a persona; não cedo as necessidades.
- **Proposta que eu assinaria:** a de Marina, a AR como parceira de operação fora do conjunto de usuários, desde que o registro traga as três necessidades: procedimento para quem usa leitor de tela ou tem tremor, proteção contra câmera virtual e vídeo injetado, e atestação da chave conferida no vínculo [2][17][24].

**5. Nomes e recortes das personas**

- **Ponto:** nomes, idades e foco de cada persona, que hoje divergem entre as versões.
- **Minha resposta:** Lúcia, Dona Zélia, Beto, Carla, Igor e Paula.
- **Por que coloquei:** escolha de forma.
- **Importância para o produto:** nenhuma funcionalidade muda com o nome.
- **Resposta dos demais:** Dona Cida (Marina, Rafael) ou Dona Socorro (Caio); Edvaldo (os três); Lia do leitor de tela (Marina, Caio) ou Beto (Rafael); Bia, Rafa ou Lucas; Gerente do funil (os três); Nina, Paula ou Lia do checkout.
- **Minha posição:** cedo. É preferência.
- **Proposta que eu assinaria:** os nomes da maioria: Dona Cida, Edvaldo do bico, Lia do leitor de tela, Gerente do funil. Para a titular de alta maturidade, Bia do Pix; para a plataforma, Paula ou Nina, indiferente, desde que não seja Lia.

### Pontos de acordo

- Seis personas: quatro titulares (idosa de 60 anos ou mais, trabalhador com celular de entrada, pessoa cega com leitor de tela e titular de alta maturidade) e dois verificadores, um por objetivo.
- Os verificadores são quem decide e responde, com as necessidades técnicas dentro da persona, e integram uma vez, por padrão aberto [10][21].
- A titular de alta maturidade aceita tudo na tela de consentimento [20], usa os dois casos e troca ou perde o celular. A recuperação refaz o vínculo, e o backup fica como fala e hipótese [2][26].
- Quem ajuda pode conhecer o bloqueio da tela: hipótese para a modelagem de ameaças e o teste do CRAS.
- Vínculo assistido na AR como rota de quem a captura barra [2].
- Ficam de fora o adolescente e o verificador presencial, que depende da apresentação sem internet, "ainda não" [2].
- Aparência, rotina e falas sem fonte são hipóteses.

## Posição e convergência

- **Cedo:** os nomes e recortes da maioria; a persona da AR (vira parceira fora do conjunto, como propõe Marina); o item à parte da revogação, coberto pelo significado do "válido".
- **Não cedo:** a força mínima do bloqueio no celular sem biometria forte; o aparelho e o destravamento em cada titular; o que o "válido" não garante nas duas personas de verificador.
- **O que mudou:** de sete para seis personas. Lúcia virou Edvaldo do bico, Dona Zélia virou Dona Cida (com o tremor), Beto virou Lia do leitor de tela (sem o dado de 75%), Carla virou Bia do Pix, Igor virou Gerente do funil; Paula ganhou "outro método para quem não tem a carteira"; a Sandra saiu, e as necessidades dela foram para as Hipóteses.

## Versão remontada

Leio as personas pela lente técnica: que aparelho e que recursos cada uma tem, em quem ela confia e o que acontece com os dados dela em cada fluxo. As personas cobrem os dois lados: quatro titulares, que variam por maturidade digital e por aparelho [3][5], e dois verificadores, um por objetivo [2]. A AR, que opera o vínculo inicial, é parceira e fica fora do conjunto, com as necessidades registradas nas Hipóteses. O que não tem fonte está marcado como hipótese (H).

### Persona: Dona Cida

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada. Recebe o benefício pelo banco e chama a neta quando o app pede algo novo (H) |
| Perfil | 60 anos ou mais, com habilidade digital baixa, que acompanha escolaridade e aparelho (H) [5]; aparelho provavelmente sem biometria Class 3, em que só o bloqueio de tela libera a chave (H) [15][25]; pode ter tremor (H) [2]; público de maturidade baixa, que no Butão precisou de capacitação para adotar a carteira [28] |
| Comportamento | Pede ajuda à neta, que fica sabendo do PIN (H); usa PIN curto ou padrão simples (H); desconfia de link e de app novo por medo de golpe [19]; faz o que a tela manda [20] |
| Necessidades | Saber quem pede e ter certeza de que o pedido é verdadeiro [2]; que nada saia sem a confirmação dela, e não de quem segura o celular [2][15]; bloqueio de força mínima explicado em palavras simples [2][15]; botões grandes e tempo para tocar (H) [6]; vínculo inicial com ajuda presencial na AR e apoio no primeiro uso [2][28] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Avisos de golpe na TV e no WhatsApp [19] |
| O que eu ouço | "Não passa os seus dados para ninguém"; a neta dizendo "deixa que eu faço" (H) |
| O que eu penso | "Isso é do banco ou é golpe?" (H) |
| O que eu falo | "Minha neta é que mexe nisso" (H) |
| Dores | Golpe com dado pessoal [7]; quem ajuda conhece o PIN e pode confirmar por ela (H) [15]; não entender o que autorizou [20]; ter de trocar o PIN curto (H) |
| Ganhos | Fazer sozinha, critério de lançamento [2]; ouvir com clareza quem pede e o que vai sair [2] |

### Persona: Edvaldo do bico

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do bico. Homem de uns 40 anos, faz entregas e consertos, com um Android barato de tela trincada e memória quase cheia, que usa o Wi-Fi de casa (H) |
| Perfil | Classe DE, em que 87% acessam a internet só pelo celular [4]; habilidade digital baixa, que acompanha escolaridade e aparelho [5]; aparelho provavelmente sem biometria Class 3, em que só o bloqueio de tela libera a chave (H) [15][25]; trabalho informal (H); público do teste no CRAS [2] |
| Comportamento | Apaga apps para liberar espaço (H); usa padrão simples ou PIN curto (H); empresta o celular a quem mora com ele (H); aceita o que a tela pede para terminar logo [20] |
| Necessidades | Abrir conta para receber, sem ir à agência e sem foto do documento [1][9]; app leve, que caiba no aparelho (H); destravar com o bloqueio que já usa, com força mínima e explicação simples quando for preciso trocá-lo [2][15]; entender o que vai sair [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie, alvo de fraude com foto sobreposta [18]; aviso de memória cheia (H) |
| O que eu ouço | "Baixa esse app que é mais fácil" (H) |
| O que eu penso | "Meu celular não aguenta mais um app" (H); "Não sei o que é obrigatório" [20] |
| O que eu falo | "Meu celular não tem digital" (H) |
| Dores | Aparelho limitado e pouca habilidade digital [4][5]; nome usado em fraude de documento [18]; ter de trocar o PIN curto por um mais forte (H) |
| Ganhos | Fazer sozinho o compartilhamento no celular simples [2]; entregar só o necessário [1] |

### Persona: Lia do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do leitor de tela. Mulher de uns 30 anos, cega, com Android de gama média, leitor de tela e fone de ouvido de um lado só (H) |
| Perfil | Pessoa com deficiência visual, amparada pela LBI e pela WCAG [6]; maturidade alta com tecnologia assistiva e baixa tolerância a tela inacessível (H); aparelho com digital Class 3, que autoriza o uso da chave no hardware (H) [25] |
| Comportamento | Navega por gestos e voz (H); desiste quando um botão não tem rótulo ou a captura do rosto pede seguir um alvo na tela (H); prefere a digital ao rosto para desbloquear (H) |
| Necessidades | Vínculo com proteção contra câmera virtual e vídeo injetado testada com leitor de tela antes de valer, ou vínculo assistido na AR [2][17]; tela de consentimento lida em ordem lógica [6]; ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]; desbloqueio pela digital, sem depender de ver a tela (H) [25] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo (percebo) | Botões sem rótulo e capturas de selfie que pedem "centralize o rosto" (H) |
| O que eu ouço | O leitor de tela lendo campos fora de ordem (H); "Para sua segurança, vá até uma agência" (H) |
| O que eu penso | "A segurança deles vira barreira para mim" (H) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (H) |
| Dores | Prova de vida feita para quem enxerga (H); a proteção contra vídeo injetado pode barrá-la se não for testada com o seu público [2][17] |
| Ganhos | Fazer sozinha o vínculo e o compartilhamento [2][6]; ouvir, antes de confirmar, quem pede e o que vai sair [2] |

### Persona: Bia do Pix

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Bia do Pix. Adulta de uns 28 anos, com celular de ponta e biometria forte, que resolve banco, compras e streaming pelo celular (H) |
| Perfil | Maturidade digital alta [5]; aparelho com biometria Class 3 ou Face ID, que autoriza o uso da chave dentro do hardware [25]; já recebeu tentativa de golpe com dado pessoal, como 32% dos usuários [7]; usa plataformas que não podem aceitar autodeclaração de idade [13] |
| Comportamento | Aceita tudo na tela de consentimento para seguir, como a maioria [20]; abre conta e passa por prova de idade pelo celular (H); troca de aparelho a cada poucos anos e espera que tudo volte pelo backup (H) |
| Necessidades | Provar "maior de 18" sem revelar quem é [12][14]; abrir conta sem deixar selfie em cada banco [1]; voltar a usar a carteira no celular novo ou após roubo por novo vínculo, com passo a passo claro e sem cópia da chave [2][26]; ver o histórico, guardado só no aparelho [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem CPF e foto para tudo [1]; notícias de golpe [7][19] |
| O que eu ouço | "Faz backup que você não perde nada" (H) |
| O que eu penso | "Se roubarem o celular, levam a minha identidade?" (H); "Por que refazer tudo no aparelho novo?" (H); "Quem mais fica sabendo onde eu usei?" (H) |
| O que eu falo | "Não dá para sincronizar?" (H) |
| Dores | Refazer o vínculo na troca, perda ou roubo do aparelho [2]; promessa de privacidade maior que o mecanismo: mdoc e SD-JWT não impedem o cruzamento entre verificadores [2][27] |
| Ganhos | Prova de idade ou abertura de conta com um toque e a biometria [2]; chave que só é usada dentro do hardware, depois da biometria dela [25] |

### Persona: Gerente do funil

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Gerente de onboarding digital de um banco de varejo grande, entre o painel de conversão, a prevenção à fraude e o time que integra com sistemas legados (H) |
| Perfil | Banco grande, de maturidade alta, mas preso a legado e conformidade; domina KYC e conhece pouco de credenciais verificáveis [3]; o banco responde pela verificação de identidade na abertura de conta [9]; decide a adoção com o jurídico e o compliance (H) |
| Comportamento | Mede conversão e fraude a cada mudança no cadastro [3]; reluta em integrar mais um fornecedor (H) [10]; pede especificação e ambiente de teste antes do piloto (H) |
| Necessidades | Integrar uma vez, por protocolo aberto, para todas as carteiras [10][11][21]; saber o que "válido" garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que a pessoa diante dele é a descrita) [2][22]; menos fraude sem guardar documento e selfie [1][18] |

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
| Apelido e desenho | Paula da plataforma. Gerente de produto responsável pela aferição de idade em uma plataforma online grande, entre o jurídico, o prazo legal e a meta de conversão (H) |
| Perfil | Plataforma grande, de maturidade alta; conhece a obrigação e pouco de ZKP [3]; sujeita ao ECA Digital, com multa de até 10% do faturamento [13]; decide o método e o fornecedor com o jurídico (H) |
| Comportamento | Compara fornecedores pelo atrito no cadastro (H); acompanha as orientações preliminares da ANPD [12] |
| Necessidades | Receber só "maior de 18", sem identidade e sem dado que permita rastrear o usuário [12][14]; aceitar a prova sem integrar carteira por carteira [10][21]; saber o que "válido" garante e o que não garante (que quem segura o celular é o titular) [2]; baixo atrito para não perder usuário [3]; outro método para quem não tem a carteira (H) |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Autodeclaração que deixou de valer [13]; o modelo europeu de prova de idade sem vincular transações [14] |
| O que eu ouço | "A ANPD cita credenciais verificáveis como exemplo, não como obrigação" [12] |
| O que eu penso | "Se eu guardar o documento, viro alvo de vazamento" (H); "Quantos usuários vão ter a carteira?" (H); "E se o adolescente usar o celular de um adulto?" (H) |
| O que eu falo | "Preciso de algo que o regulador aceite" (H) |
| Dores | Multa e perda de usuários [3][13]; norma ainda preliminar [12]; manter mais de um método (H) |
| Ganhos | Conformidade com menos dado guardado [12]; fluxo rápido no celular do usuário (H) |

### Hipóteses

- Dona Cida e Edvaldo usam celular sem biometria Class 3 e PIN curto. Não achei dado público por faixa de preço; medir em protótipo com aparelhos de entrada e com a base dos primeiros usuários.
- Quem ajuda Dona Cida, ou mora com Edvaldo, conhece o PIN e pode confirmar por eles. Se for verdade, "o titular confirmou" pode ser outra pessoa; levar à modelagem de ameaças e validar no teste do CRAS.
- Dona Cida pode ter tremor. Os colegas trazem dados do Censo sobre deficiência e idade, que não abri; entram nesta versão quando conferidos.
- Lia destrava pela digital e não pelo rosto; a prova de vida atual é feita para quem enxerga. Validar com usuários de leitor de tela.
- Bia espera que a carteira volte pelo backup. Choca com a chave nunca copiada [2][26]; o texto e o fluxo da recuperação precisam tratar isso.
- Gerente do funil e Paula decidem com o jurídico, relutam em mais um fornecedor, pedem ambiente de teste e mantêm outro método. A dor do custo de integração tem fonte [10]; o comportamento não.
- Paula teme o adolescente com o celular desbloqueado de um adulto. Decorre do que o "válido" não garante [2]; confirmar em entrevistas com plataformas.
- A AR é parceira de operação, fora do conjunto de usuários [2]. Precisa de procedimento claro para o vínculo assistido, inclusive de quem usa leitor de tela ou tem tremor [2]; de proteção contra câmera virtual e vídeo injetado [17]; e de saber que a chave está no hardware, pela atestação conferida no vínculo [24]. A capacidade para a fila de barrados e quem paga por ela ficam com a PO.
- Aparência, rotinas e falas entre aspas sem número de fonte são imaginadas.
- Ficaram de fora, por falta de fonte ou de objetivo: o adolescente barrado pela prova de idade e o verificador leigo presencial, que depende da apresentação sem internet, marcada como "ainda não" [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Público, problema do cadastro com documento e selfie, vínculo só no início | Dona Cida, Edvaldo, Bia, Gerente do funil |
| 2 | É, não é, faz e não faz (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança, força mínima do bloqueio, chave nunca copiada, recuperação por novo vínculo, significado de "válido", vínculo assistido, critério do CRAS | Críticas, inegociáveis, todos os pontos, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Maturidade, valores e temores de bancos, plataformas e cidadãos | Gerente do funil, Paula |
| 4 | [Cetic.br, TIC Domicílios 2025, resumo executivo](https://www.cetic.br/media/docs/publicacoes/2/pt-br/20260511173151/tic_domicilios_2025_resumoexecutivo%20pt.pdf) | 2026 | Pesquisa nova (versão individual) | 87% da classe DE acessa só pelo celular | Edvaldo |
| 5 | [Cetic.br, TIC Domicílios 2024](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia | Habilidade digital acompanha escolaridade e aparelho | Dona Cida, Edvaldo, Bia |
| 6 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Inegociável 3, Dona Cida, Lia |
| 7 | [Cetic.br, Privacidade e Proteção de Dados 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais | Dona Cida, Bia |
| 8 | [Teletime, Pesquisa Febraban de Tecnologia Bancária 2025](https://teletime.com.br/11/06/2025/tres-em-cada-quatro-operacoes-bancarias-sao-feitas-com-celular/) | 2025 | Pesquisa nova (versão individual) | 75% das transações bancárias de 2024 pelo celular; dado de transações, e não de pessoas | Crítica a Marina, resposta às críticas |
| 9 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Elogio a Marina, inegociável 2, Edvaldo, Gerente do funil |
| 10 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 2, acordos, Gerente do funil, Paula |
| 11 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta com carteira testada em 13 países | Gerente do funil |
| 12 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreabilidade vedada; documento preliminar | Ponto 3, Bia, Paula |
| 13 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | Ponto 3, Bia, Paula |
| 14 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor identidade nem vincular transações | Bia, Paula |
| 15 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria Class 3, o bloqueio de tela libera a chave | Críticas, inegociável 1, pontos 1 e 2, Dona Cida, Edvaldo |
| 16 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Inegociável 3, ponto 4 |
| 17 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Elogio a Rafael, inegociável 3, ponto 4, Lia, Hipóteses |
| 18 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento na abertura de conta, com foto sobreposta | Edvaldo, Gerente do funil |
| 19 | [Folha PE, validação do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Golpe como dor real na identidade digital | Dona Cida, Bia |
| 20 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Resposta às críticas, acordos, Dona Cida, Edvaldo, Bia |
| 21 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Inegociável 2, acordos, Gerente do funil, Paula |
| 22 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação sem consultar o emissor a cada uso | Inegociável 2, Gerente do funil |
| 23 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Presunção de veracidade do que é assinado na ICP-Brasil | Gerente do funil |
| 24 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | Elogio a Rafael, ponto 4, Hipóteses |
| 25 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a biometria Class 3 libera chaves do Keystore; a chave fica no hardware | Inegociável 1, ponto 2, Dona Cida, Edvaldo, Lia, Bia |
| 26 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Atividade 2 | Distingue chave sincronizada de chave presa ao aparelho | Elogios a Marina, Caio e Rafael, inegociável 1, acordos, Bia, Hipóteses |
| 27 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Bia |
| 28 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Público de maturidade baixa a média exigiu capacitação | Dona Cida |
| 29 | Registros da rodada 1 de Marina (`src/03-personas/po-marina-quintela/2 - critica.md`), Caio (`src/03-personas/uxr-caio-brandao/2 - critica - revisão 1.md`) e Rafael (`src/03-personas/dev-rafael-takahashi/2 - critica.md`) | 2026 | Decisão da equipe | Versões remontadas, inegociáveis, críticas e propostas | Elogios e críticas, resposta às críticas, pontos em disputa |
