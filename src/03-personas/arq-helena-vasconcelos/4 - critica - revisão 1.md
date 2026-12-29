# Atividade 3: Personas, crítica da rodada 3 (Helena Vasconcelos Prado, Arquiteta de Soluções)

Rodada 3 de 3, a última. Meço cada troca pelo objetivo da atividade (personas que representem os usuários reais e sirvam para derivar funcionalidades) somado ao que a equipe já decidiu nas atividades 1 e 2: o piso de segurança, o mínimo de privacidade, o critério de lançamento e os dois primeiros verificadores, banco e plataforma [1][2]. As versões lidas são as remontadas da rodada 2 [30]. Nesta rodada não reabri links externos: o que trago dos colegas e não conferi está marcado em `## Fontes consultadas`.

## Elogios e críticas aos demais

### Marina Quintela Saraiva (PO)

**Elogios**

- Decidiu o escopo da Sandra como persona de apoio, fora do conjunto de usuários. É a decisão da área dela e fecha o ponto que eu mais temia: a rota assistida passa a ter quem a opere [2].
- Cedeu a força mínima do bloqueio por coerência com o próprio inegociável ("nenhuma necessidade contradiz um 'nunca'"). O Edvaldo e a Dona Cida agora respeitam o piso [2][13].
- A Gerente do funil traz as duas metades do "válido" e a medida do objetivo 1, conversão e fraude comparadas ao fluxo atual [2].

**Críticas**

- A Paula só sabe "o que o 'válido' garante". Falta o que ele não garante (que quem segura o celular é o titular), que a Gerente do funil já tem [2].
- A Lia tem "celular intermediário com digital" sem dizer se é Class 3, que é o que Rafael, na área dele, exige para a digital destravar a chave [13][23]. Para a arquitetura, sem isso quem conhece o bloqueio de tela confirma pela Lia, e esse é o caminho mais fraco da cadeia de confiança.

### Caio Brandão Lemos (UX Researcher)

**Elogios**

- A Dona Cida reúne idade, tremor, o PIN conhecido pelo neto, a força mínima e "que nada saia sem a confirmação dela, e não de quem segura o celular". É a persona de titular mais completa pela lente técnica [2][13].
- Cada hipótese traz o teste que a confirma. H4, H6 e H8 viram o plano do protótipo com aparelhos de entrada.
- A Sandra traz a proteção contra câmera virtual e vídeo injetado e a atestação da chave no vínculo [15][22].

**Críticas**

- O Beto não diz que aparelho tem nem o que destrava a chave. Só pede "desbloqueio que não dependa de ver a tela" [13][23].
- Pergunto, sem opinar, porque o recorte de público é da área do Caio: a Bia tem "uns 25 anos", e o dado usado no Perfil é de 16 a 24 anos (fonte 4 dele). Esse recorte sustenta a idade da persona [30]?
- A Paula sabe "o que 'válido' garante e o que não garante", sem dizer o quê. Escrito assim, o item não vira critério de aceite (opinião da minha área).

### Rafael Takahashi Moura (Desenvolvedor Mobile)

**Elogios**

- A Bia precisa "que quem roubar o celular não use a carteira sem o bloqueio dela". É a necessidade que mostra o limite real da chave presa ao aparelho [23]. Adoto.
- A Sandra tem a dor "celular que não passa na atestação e precisa de outro caminho" (hipótese). É o caso que a rota assistida precisa prever [22]. Adoto.
- Todos os titulares trazem aparelho e destravamento no formato curto que propôs, com força mínima [2][13].

**Críticas**

- A Paula e a Gerente do funil sabem "o que 'válido' garante e o que não garante", sem dizer o quê [2].
- O apelido "Bia do app de banco" diverge do "Bia do Pix" que Marina, Caio e eu usamos. É só forma, mas é o último nome sem consenso.
- A dor da Bia "estelionatos de 426.799 em 2018 para 2.166.552 em 2024" é estatística de crime, e não dor da pessoa, como Caio já apontou. A dor é o medo de perder a identidade com o celular [30].

## Resposta às críticas recebidas

As críticas da rodada 2 foram feitas à minha versão da rodada 1. Parte já estava resolvida na minha rodada 2.

- **Aceito (Marina, Caio, Rafael): uma só edição da TIC Domicílios.** Os três usam a 2024, da pesquisa prévia. Troco os 87% (TIC 2025) por 86% (TIC 2024) [4].
- **Aceito (Caio): a idosa sem dado por idade.** Entra o dado de 80% dos usuários de 60 anos ou mais só pelo celular [4], marcado como número dos colegas.
- **Já resolvido na rodada 2 (Marina, Caio, Rafael):** o dado de 75% das transações saiu do Beto, hoje Lia; o Igor virou Gerente do funil com a medida do objetivo 1; a Dona Zélia, hoje Dona Cida, ganhou aparelho e destravamento.

## Defesa e negociação

### Inegociáveis

Os três permanecem, como na rodada 2. Nenhuma fonte nova nem argumento dos colegas mostrou que não se sustentam.

1. **O piso de segurança aparece nas personas de titular.**
    - **O que é:** cada titular diz que aparelho tem e o que destrava a chave; o celular sem biometria forte usa bloqueio de tela **de força mínima**; quem ajuda e conhece o PIN aparece; a troca ou perda do aparelho se resolve por novo vínculo, nunca por cópia da chave.
    - **Por que:** é o piso decidido na atividade 2, fora do ranking [2]; o que destrava a chave em cada aparelho é área e inegociável de Rafael [13][23]. Para a arquitetura, no celular sem biometria forte quem conhece o bloqueio de tela confirma pelo titular, e esse é o caminho mais fraco da cadeia de confiança; chave sincronizada e chave presa ao aparelho são coisas distintas [24].
    - **Importância para o produto:** a funcionalidade "destrava com o bloqueio que já usa" aceita um PIN de quatro dígitos que a neta ou o ladrão conhece. É por aí que entra o caminho mais fraco.
2. **As personas de verificador trazem o que a verificação garante e como ela é feita.**
    - **O que é:** integrar uma vez, por padrão aberto; saber que "válido" quer dizer assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave do aparelho, e não que a pessoa diante dele é a descrita.
    - **Por que:** decisão da atividade 2 [2], com base em padrões abertos [19][20]. O custo de integrar carteira por carteira recai sobre quem verifica [8] (texto de fornecedor). O banco responde pela verificação [7].
    - **Importância para o produto:** sem isso, o verificador assume uma garantia que a prova não dá e erra a decisão de fraude ou de idade, ou exige integração própria e não adota.
3. **O vínculo inicial tem quem possa ser barrado, e as necessidades de quem opera a rota assistida ficam registradas.**
    - **O que é:** o conjunto traz quem usa leitor de tela, que a proteção contra câmera virtual e vídeo injetado pode barrar, e as necessidades de quem opera o vínculo assistido na AR.
    - **Por que:** o vínculo é onde a confiança da cadeia nasce [14]; a proteção contra injeção é exigida e deve ser testada com esse público antes de valer, com rota assistida na AR [2][15]. A acessibilidade é obrigação [5].
    - **Importância para o produto:** sem isso, o time escolhe entre tirar a proteção (abre fraude) ou barrar quem é legítimo (fere a lei e o critério de lançamento).

### Pontos em disputa

**1. Aparelho e destravamento em cada titular**

- **Ponto:** todo titular diz que aparelho tem e o que destrava a chave nele.
- **Minha resposta:** sim, um item curto no Perfil de cada titular.
- **Por que coloquei:** o fluxo de desbloqueio e o piso mudam por aparelho [13][23].
- **Importância para o produto:** sem isso, o time desenha só para o celular de ponta e descobre o celular de entrada no piloto.
- **Resposta dos demais:** Rafael cumpre nos quatro titulares. Marina cumpre em todos, mas a Lia tem "digital" sem Class 3. Caio cumpre em três; o Beto não tem aparelho.
- **Minha posição:** não cedo (inegociável 1, que coincide com o inegociável 1 de Rafael).
- **Proposta que eu assinaria:** a de Rafael, que eu já assino: na persona de leitor de tela, "Android intermediário com digital Class 3, que autoriza o uso da chave no hardware (hipótese)". Não toca inegociável de Caio nem de Marina, que já aceitaram o formato. **Fecha por convergência.**

**2. O que o "válido" não garante, nas duas personas de verificador**

- **Ponto:** a necessidade diz o que o "válido" garante e o que não garante, com as palavras, ou só remete a isso.
- **Minha resposta:** as duas personas trazem o texto: garante assinatura conferida até a AC Raiz, credencial não revogada e prova ligada à chave do aparelho; não garante que quem segura o celular é o titular.
- **Por que coloquei:** é o significado decidido na atividade 2 [2]. A necessidade da persona vira critério de aceite; "saber o que garante e o que não garante" não diz o que testar (opinião da minha área).
- **Importância para o produto:** a plataforma que lê "válido" como "o usuário é maior de idade" não prevê o adolescente com o celular desbloqueado de um adulto (hipótese).
- **Resposta dos demais:** Marina tem as duas metades na Gerente do funil e só "o que garante" na Paula. Caio e Rafael têm "o que garante e o que não garante", sem o conteúdo, nas duas.
- **Minha posição:** não cedo (inegociável 2). Cedo a forma: pode ser um item só, com o texto entre parênteses.
- **Proposta que eu assinaria:** nas duas personas, "saber o que o 'válido' garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular)". É o texto que a Gerente do funil de Marina já tem; ninguém declarou inegociável contra. **Fecha por convergência.**

**3. Sandra da AR**

- **Ponto:** a agente de registro entra como persona de apoio ou fica nas hipóteses.
- **Minha resposta:** na rodada 2, parceira fora do conjunto, com as necessidades nas Hipóteses.
- **Por que coloquei:** cedi a forma à PO, porque a AR emite e não usa a carteira [2]; mantive as necessidades.
- **Importância para o produto:** sem as necessidades dela, a rota assistida decidida na atividade 2 não tem procedimento nem capacidade.
- **Resposta dos demais:** Marina, como dona do escopo, decidiu: entra como persona de apoio, fora do conjunto de usuários. Caio e Rafael assinam o mesmo.
- **Minha posição:** cedo, e assino. A decisão da PO atende ao meu inegociável 3 inteiro.
- **Proposta que eu assinaria:** a de Marina. Sandra da AR como persona de apoio, parceira e não usuária, com procedimento para leitor de tela e tremor, proteção contra vídeo injetado, atestação da chave no vínculo e o celular que não passa na atestação. **Fecha por convergência.**

**4. Edição da TIC Domicílios**

- **Ponto:** 87% (TIC 2025) ou 86% (TIC 2024) da classe DE só pelo celular.
- **Minha resposta:** na rodada 2, 87% da TIC 2025.
- **Por que coloquei:** era a edição mais nova que achei.
- **Importância para o produto:** pequena; os dois números contam a mesma história.
- **Resposta dos demais:** Marina, Caio e Rafael usam a TIC 2024, da pesquisa prévia; o dado sobre usuários é da área do Caio.
- **Minha posição:** cedo. É forma.
- **Proposta que eu assinaria:** TIC Domicílios 2024 em todo o conjunto [4]. **Fecha por convergência.**

**5. Dado de transações nas personas titulares**

- **Ponto:** o percentual de transações bancárias pelo celular como traço de uma pessoa.
- **Minha resposta:** não uso desde a rodada 2.
- **Por que coloquei:** a fonte mede transações, e não pessoas [28].
- **Importância para o produto:** dado mal aplicado faz o time supor que o público já usa banco pelo celular.
- **Resposta dos demais:** Caio e Rafael propõem tirar das titulares e, se Marina quiser, levar para a Gerente do funil. Marina, na revisão 1, tirou da Bia e da Lia e levou o dado para o "O que eu vejo" da Gerente do funil.
- **Minha posição:** não é inegociável meu. Assino a proposta de Caio e Rafael.
- **Proposta que eu assinaria:** o dado sai da Bia; pode ficar na Gerente do funil como contexto do canal. É o que a revisão 1 de Marina já faz. **Fecha por convergência.**

**6. Nomes e recortes**

- **Ponto:** os últimos nomes e idades sem consenso.
- **Minha resposta:** Dona Cida, Edvaldo do bico, Lia do leitor de tela, Bia do Pix, Gerente do funil, Paula da plataforma, Sandra da AR.
- **Por que coloquei:** são os nomes da maioria.
- **Importância para o produto:** nenhuma funcionalidade muda com o nome. A idade importa só quando o dado citado é de outro recorte.
- **Resposta dos demais:** Caio usa Beto para o leitor de tela (Marina, Rafael e eu usamos Lia); Rafael usa "Bia do app de banco" e "Edvaldo do celular de entrada".
- **Minha posição:** cedo em qualquer nome. Peço só que o dado do Perfil caiba na idade da persona.
- **Proposta que eu assinaria:** os nomes da maioria, acima. A idade da Bia fica com a UX Researcher, desde que o dado citado seja da mesma faixa. **Fecha por convergência.**

### Pontos de acordo

- Seis personas de usuário, quatro titulares e dois verificadores, mais a Sandra da AR como persona de apoio, parceira e não usuária.
- No celular sem biometria forte, o bloqueio de tela tem força mínima, e trocar o PIN curto vira dor [2].
- Quem ajuda ou divide o celular pode conhecer o PIN: hipótese para a modelagem de ameaças e para o teste do CRAS.
- A troca, a perda e o roubo do aparelho refazem o vínculo; o backup é fala e hipótese, nunca necessidade [2][24].
- Os verificadores decidem, integram uma vez por padrão aberto e conferem a revogação sem consultar o emissor [2][8][20].
- A maioria aceita tudo na tela de consentimento [18].
- Ficam de fora o adolescente e o verificador presencial, que depende da apresentação sem internet, "ainda não" [2].
- Aparência, rotina e falas sem fonte são hipóteses.

## Posição e convergência

- **Não cedo:** o aparelho e o destravamento em cada titular, com força mínima; o que o "válido" garante e não garante, escrito nas duas personas de verificador.
- **Cedo:** a TIC 2024 em todo o conjunto; os nomes da maioria; a forma do item do "válido". Assino a Sandra como persona de apoio, decidida pela PO.
- **O que mudou:** a Sandra voltou como persona de apoio; o Edvaldo passou a 86% (TIC 2024); a Dona Cida ganhou o dado de 60 anos ou mais e o tremor com o dado do Censo; a Bia ganhou "quem roubar não usa sem o bloqueio"; a Sandra ganhou o celular que não passa na atestação.
- **Impasses:** nenhum. Os seis pontos fecham por convergência. Os pontos 1 e 2 dependem de Caio (aparelho no Beto) e de Marina, Caio e Rafael (texto do "válido") aplicarem o que já aceitaram em outras personas; nenhum deles declarou inegociável contrário.

## Versão remontada

Leio as personas pela lente técnica: que aparelho e que recursos cada uma tem, em quem ela confia e o que acontece com os dados dela em cada fluxo. As personas cobrem os dois lados: quatro titulares, que variam por maturidade digital e por aparelho [3][4], e dois verificadores, um por objetivo [2]. A Sandra da AR é persona de apoio: opera o vínculo inicial e o assistido, e não usa a carteira. O que não tem fonte está marcado como hipótese (H).

### Persona: Dona Cida

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Dona Cida. Senhora de 60 e poucos anos, de óculos para perto, com um Android de entrada. Recebe o benefício pelo banco e chama a neta quando o app pede algo novo (H) |
| Perfil | 60 anos ou mais: 80% dos usuários dessa faixa acessam só pelo celular [4]; habilidade digital baixa, que acompanha escolaridade e aparelho [4]; aparelho provavelmente sem biometria Class 3, em que só o bloqueio de tela, com força mínima, libera a chave (H) [2][13]; a deficiência passa de 10% a partir dos 55 anos, e ela pode ter tremor [29]; público que no Butão precisou de capacitação para adotar a carteira [26] |
| Comportamento | Pede ajuda à neta, que fica sabendo do PIN (H); usa PIN curto ou padrão simples (H); desconfia de link e de app novo por medo de golpe [17]; faz o que a tela manda [18] |
| Necessidades | Saber quem pede e ter certeza de que o pedido é verdadeiro [2]; que nada saia sem a confirmação dela, e não de quem segura o celular [2][13]; destravar com o bloqueio do próprio celular, com força mínima explicada em palavras simples [2][13]; botões grandes e tempo para tocar [5]; vínculo inicial com ajuda presencial na AR e apoio no primeiro uso [2][26] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Avisos de golpe na TV e no WhatsApp [17] |
| O que eu ouço | "Não passa os seus dados para ninguém"; a neta dizendo "deixa que eu faço" (H) |
| O que eu penso | "Isso é do banco ou é golpe?" (H) |
| O que eu falo | "Minha neta é que mexe nisso" (H) |
| Dores | Golpe com dado pessoal [6]; quem ajuda conhece o PIN e pode confirmar por ela (H) [13]; não entender o que autorizou [18]; ter de trocar o PIN curto (H) |
| Ganhos | Fazer sozinha, critério de lançamento [2]; ouvir com clareza quem pede e o que vai sair [2] |

### Persona: Edvaldo do bico

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Edvaldo do bico. Homem de uns 40 anos, faz entregas e consertos, com um Android barato de tela trincada e memória quase cheia, que usa o Wi-Fi de casa (H) |
| Perfil | Classe DE, em que 86% acessam a internet só pelo celular [4]; habilidade digital baixa, que acompanha escolaridade e aparelho [4]; aparelho provavelmente sem biometria Class 3, em que só o bloqueio de tela, com força mínima, libera a chave (H) [2][13]; trabalho informal (H); público do teste no CRAS [2] |
| Comportamento | Apaga apps para liberar espaço (H); usa padrão simples ou PIN curto (H); empresta o celular a quem mora com ele, que passa a conhecer o PIN (H); aceita o que a tela pede para terminar logo [18] |
| Necessidades | Abrir conta para receber, sem ir à agência e sem foto do documento (H) [1]; app leve, que caiba no aparelho (H); destravar com o bloqueio que já usa, com força mínima e explicação simples quando for preciso trocá-lo [2][13]; que nada saia sem a confirmação dele [2]; entender o que vai sair [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem foto do documento e selfie, alvo de fraude com foto sobreposta [16]; aviso de memória cheia (H) |
| O que eu ouço | "Baixa esse app que é mais fácil" (H) |
| O que eu penso | "Meu celular não aguenta mais um app" (H); "Não sei o que é obrigatório" [18] |
| O que eu falo | "Meu celular não tem digital" (H) |
| Dores | Aparelho limitado e pouca habilidade digital [4]; nome usado em fraude de documento [16]; quem usa o celular dele e sabe o PIN pode confirmar por ele (H); ter de trocar o PIN curto por um mais forte (H) |
| Ganhos | Fazer sozinho o compartilhamento no celular simples [2]; entregar só o necessário [1] |

### Persona: Lia do leitor de tela

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Lia do leitor de tela. Mulher de uns 30 anos, cega, com Android de gama média, leitor de tela e fone de ouvido de um lado só (H) |
| Perfil | Pessoa com deficiência visual, amparada pela LBI e pela WCAG [5]; maturidade alta com tecnologia assistiva e baixa tolerância a tela inacessível (H); Android intermediário com digital Class 3, que autoriza o uso da chave no hardware (H) [23] |
| Comportamento | Navega por gestos e voz (H); desiste quando um botão não tem rótulo ou a captura do rosto pede seguir um alvo na tela (H); prefere a digital ao rosto para desbloquear (H) |
| Necessidades | Vínculo com proteção contra câmera virtual e vídeo injetado testada com leitor de tela antes de valer, ou vínculo assistido na AR [2][15]; tela de consentimento lida em ordem lógica [5]; ouvir, antes de confirmar, quem pede, o que sai e o que é opcional [2]; desbloqueio pela digital, sem depender de ver a tela (H) [23] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo (percebo) | Botões sem rótulo e capturas de selfie que pedem "centralize o rosto" (H) |
| O que eu ouço | O leitor de tela lendo campos fora de ordem (H); "Para sua segurança, vá até uma agência" (H) |
| O que eu penso | "A segurança deles vira barreira para mim" (H) |
| O que eu falo | "Se não funciona com leitor de tela, não funciona para mim" (H) |
| Dores | Prova de vida feita para quem enxerga (H); a proteção contra vídeo injetado pode barrá-la se não for testada com o seu público [2][15] |
| Ganhos | Fazer sozinha o vínculo e o compartilhamento [2][5]; ouvir, antes de confirmar, quem pede e o que vai sair [2] |

### Persona: Bia do Pix

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Bia do Pix. Adulta de uns 28 anos, com celular de ponta e biometria forte, que resolve banco, compras e streaming pelo celular (H) |
| Perfil | Maturidade digital alta [4]; aparelho com biometria Class 3 ou Face ID, que autoriza o uso da chave dentro do hardware [23][27]; já recebeu tentativa de golpe com dado pessoal, como 32% dos usuários [6]; usa plataformas que não podem aceitar autodeclaração de idade [11] |
| Comportamento | Aceita tudo na tela de consentimento para seguir, como a maioria [18]; abre conta e passa por prova de idade pelo celular (H); troca de aparelho a cada poucos anos e espera que tudo volte pelo backup (H) |
| Necessidades | Provar "maior de 18" sem revelar quem é [10][12]; abrir conta sem deixar selfie em cada banco [1]; que quem roubar o celular não use a carteira sem a biometria ou o bloqueio dela [23]; voltar a usar a carteira no celular novo ou após roubo por novo vínculo, com passo a passo claro e sem cópia da chave [2][24]; ver o histórico, guardado só no aparelho [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Cadastros que pedem CPF e foto para tudo [1]; notícias de golpe [6][17] |
| O que eu ouço | "Faz backup que você não perde nada" (H) |
| O que eu penso | "Se roubarem o celular, levam a minha identidade?" (H); "Por que refazer tudo no aparelho novo?" (H); "Quem mais fica sabendo onde eu usei?" (H) |
| O que eu falo | "Não dá para sincronizar?" (H) |
| Dores | Refazer o vínculo na troca, perda ou roubo do aparelho [2]; promessa de privacidade maior que o mecanismo: mdoc e SD-JWT não impedem o cruzamento entre verificadores [2][25] |
| Ganhos | Prova de idade ou abertura de conta com um toque e a biometria [2]; chave que só é usada dentro do hardware, depois da biometria dela [23] |

### Persona: Gerente do funil

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Gerente do funil. Gerente de onboarding digital de um banco de varejo grande, entre o painel de conversão, a prevenção à fraude e o time que integra com sistemas legados (H) |
| Perfil | Banco grande, de maturidade alta, mas preso a legado e conformidade; domina KYC e conhece pouco de credenciais verificáveis [3]; o banco responde pela verificação de identidade na abertura de conta [7]; decide a adoção com o jurídico e o compliance (H) |
| Comportamento | Mede conversão e fraude a cada mudança no cadastro [3]; reluta em integrar mais um fornecedor (H) [8]; pede especificação e ambiente de teste antes do piloto (H) |
| Necessidades | Integrar uma vez, por protocolo aberto, para todas as carteiras [8][9][19]; conferir a revogação sem consultar o emissor a cada uso [2][20]; saber o que o "válido" garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que a pessoa diante dele é a descrita) [2]; menos fraude sem guardar documento e selfie [1][16]; conversão e fraude comparadas ao fluxo atual [2] |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Fraude de documento na abertura de conta, com foto sobreposta [16]; abertura de conta com carteira testada em 13 países europeus [9] |
| O que eu ouço | "Integrar cada carteira e cada emissor é caro" [8]; "Quem responde se a prova estiver errada?" [7] |
| O que eu penso | "A assinatura ICP-Brasil vale o quê no meu processo?" [21]; "E se a carteira mentir sobre a chave do aparelho?" (H) |
| O que eu falo | "Qual padrão vocês seguem?"; "O Banco Central aceita isso?" (H) |
| Dores | Custo de integração [8]; responsabilidade regulatória [7]; documento e selfie guardados que viram passivo [1] |
| Ganhos | Menos fraude cadastral e menos dado sensível guardado [2]; uma integração para várias carteiras [19] |

### Persona: Paula da plataforma

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Paula da plataforma. Gerente de produto responsável pela aferição de idade em uma plataforma online grande, entre o jurídico, o prazo legal e a meta de conversão (H) |
| Perfil | Plataforma grande, de maturidade alta; conhece a obrigação e pouco de ZKP [3]; sujeita ao ECA Digital, com multa de até 10% do faturamento [11]; decide o método e o fornecedor com o jurídico (H) |
| Comportamento | Compara fornecedores pelo atrito no cadastro (H); acompanha as orientações preliminares da ANPD [10] |
| Necessidades | Receber só "maior de 18", sem identidade e sem dado que permita rastrear o usuário [10][12]; aceitar a prova sem integrar carteira por carteira [8][19]; conferir a revogação sem consultar o emissor a cada uso [2][20]; saber o que o "válido" garante (assinatura até a AC Raiz, credencial não revogada, prova ligada à chave do aparelho) e o que não garante (que quem segura o celular é o titular) [2]; baixo atrito para não perder usuário [3]; outro método para quem não tem a carteira (H) |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Autodeclaração que deixou de valer [11]; o modelo europeu de prova de idade sem vincular transações [12] |
| O que eu ouço | "A ANPD cita credenciais verificáveis como exemplo, não como obrigação" [10] |
| O que eu penso | "Se eu guardar o documento, viro alvo de vazamento" (H); "Quantos usuários vão ter a carteira?" (H); "E se o adolescente usar o celular de um adulto?" (H) |
| O que eu falo | "Preciso de algo que o regulador aceite" (H) |
| Dores | Multa e perda de usuários [3][11]; norma ainda preliminar [10]; manter mais de um método (H) |
| Ganhos | Conformidade com menos dado guardado [10]; fluxo rápido no celular do usuário (H) |

### Persona: Sandra da AR (persona de apoio, parceira e não usuária)

| Quadrante | Conteúdo |
|---|---|
| Apelido e desenho | Sandra da AR. Agente de registro de uma Autoridade de Registro da ICP-Brasil, no balcão e por videoconferência (H) |
| Perfil | Faz o vínculo inicial com coleta biométrica para o PSBio, pelas regras do ITI [14]; recebe quem foi barrado na checagem automática, no vínculo assistido [2]; não usa a carteira: a AR confirma e emite [2] |
| Comportamento | Segue o procedimento à risca, porque é auditada (H); desconfia de imagem em vídeo [15] |
| Necessidades | Procedimento claro para o vínculo assistido, inclusive de quem usa leitor de tela ou tem tremor [2]; proteção contra câmera virtual e vídeo injetado [2][15]; saber que a chave está no hardware do aparelho, pela atestação conferida no vínculo [2][22]; capacidade para a fila de quem a checagem barra (H) |

| Área | Mapa de empatia |
|---|---|
| O que eu vejo | Fraude de documento no cadastro, com foto sobreposta [16]; vídeo injetado no canal de captura [15] |
| O que eu ouço | "Vim aqui porque o app não me reconheceu" (H) |
| O que eu penso | "Se eu aprovar um fraudador, a AR responde na auditoria" (H) |
| O que eu falo | "Preciso conferir o documento original e coletar a biometria" [14] |
| Dores | Fila de pessoas barradas no app (H); celular que não passa na atestação e precisa de outro caminho (H) [22]; atendimento assistido sem quem pague por ele (H) |
| Ganhos | Vínculo feito uma vez, sem refazer a cada uso [1]; trilha do que conferiu (H) |

### Hipóteses

- Dona Cida e Edvaldo usam celular sem biometria Class 3 e PIN curto. Não achei dado público por faixa de preço; medir em protótipo com aparelhos de entrada e com a base dos primeiros usuários.
- Quem ajuda Dona Cida, ou mora com Edvaldo, conhece o PIN e pode confirmar por eles. Se for verdade, "o titular confirmou" pode ser outra pessoa; levar à modelagem de ameaças e validar no teste do CRAS.
- Os números de acesso só pelo celular (TIC 2024) e o dado de deficiência por idade (Censo 2022) vêm das versões dos colegas e não foram conferidos por mim nesta rodada.
- Lia tem digital Class 3 e destrava por ela, e não pelo rosto; a prova de vida atual é feita para quem enxerga. Validar com usuários de leitor de tela e no protótipo.
- Bia espera que a carteira volte pelo backup. Choca com a chave nunca copiada [2][24]; o texto e o fluxo da recuperação precisam tratar isso. Quem rouba e sabe o bloqueio usa a carteira até a revogação; levar à modelagem de ameaças.
- Gerente do funil e Paula decidem com o jurídico, relutam em mais um fornecedor, pedem ambiente de teste e mantêm outro método. A dor do custo de integração tem fonte [8]; o comportamento não.
- Paula teme o adolescente com o celular desbloqueado de um adulto. Decorre do que o "válido" não garante [2]; confirmar em entrevistas com plataformas.
- Sandra atende por vídeo, tem fila de barrados e recebe celular que não passa na atestação. A capacidade da fila e quem paga por ela ficam com a PO.
- Aparência, rotinas e falas entre aspas sem número de fonte são imaginadas.
- Ficaram de fora, por falta de fonte ou de objetivo: o adolescente barrado pela prova de idade e o verificador leigo presencial, que depende da apresentação sem internet, marcada como "ainda não" [2].

## Fontes consultadas

| N | Fonte (link) | Ano | Origem (pesquisa prévia ou pesquisa nova) | O que trouxe | Onde usei |
|---|---|---|---|---|---|
| 1 | Visão do produto (`src/01-product-vision/product-vision.md`) | 2026 | Decisão da equipe | Público, problema do cadastro com documento e selfie, vínculo só no início | Dona Cida, Edvaldo, Bia, Gerente do funil, Sandra |
| 2 | É, não é, faz e não faz (`src/02-is-is-not-does-does-not/is-is-not-does-does-not - revisão 1.md`) | 2026 | Decisão da equipe | Piso de segurança, força mínima do bloqueio, chave nunca copiada, recuperação por novo vínculo, significado de "válido", revogação sem consultar o emissor, vínculo assistido, atestação no vínculo, critério do CRAS, objetivos e medidas | Elogios e críticas, inegociáveis, todos os pontos, todas as personas |
| 3 | Pesquisa prévia, seções 2 e 3 (`src/00-preparation/pesquisa-previa.md`) | 2026 | Pesquisa prévia | Maturidade, valores e temores de bancos, plataformas e cidadãos | Gerente do funil, Paula |
| 4 | [Cetic.br, TIC Domicílios 2024, resumo executivo](https://cetic.br/media/docs/publicacoes/2/20250512115624/tic_domicilios_2024_resumo_executivo.pdf) | 2025 | Pesquisa prévia; os números 86% e 80% vêm das versões de Marina e Caio, não reabertos por mim | Habilidade digital acompanha escolaridade e aparelho; só pelo celular: 86% das classes DE e 80% dos usuários de 60 anos ou mais | Resposta às críticas, ponto 4, Dona Cida, Edvaldo, Bia |
| 5 | [W3C, WCAG 2.2 pt-BR](https://www.w3.org/Translations/WCAG22-pt-BR/) e LBI, art. 63 | 2015-2025 | Pesquisa prévia | Acessibilidade obrigatória em apps | Inegociável 3, Dona Cida, Lia |
| 6 | [Cetic.br, Privacidade e Proteção de Dados 2025](https://cetic.br/media/docs/publicacoes/2/pt-br/20260831092525/PRIVACIDADE_2025_RE%20PT.pdf) | 2026 | Atividade 1 | 32% tiveram tentativa de golpe com dados pessoais | Dona Cida, Bia |
| 7 | [BCB, Res. CMN 4.753/2019](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50847/Res_4753_v3_P.pdf) | 2019 | Pesquisa prévia | O banco verifica a identidade na abertura e responde por ela | Inegociável 2, Gerente do funil |
| 8 | [Worldline, EUDIW from pilots to real-world impact](https://worldline.com/en/home/main-navigation/resources/blogs/2026/european-digital-identity-wallet-eudiw-from-pilots-to-real-world-impact) | 2026 | Pesquisa prévia | Custo de integrar cada carteira recai sobre quem verifica. Texto de fornecedor | Inegociável 2, acordos, Gerente do funil, Paula |
| 9 | [Gov. Luxemburgo, POTENTIAL](https://gouvernement.lu/en/actualites/toutes_actualites/communiques/2025/11-novembre/27-potential-digitalisation-ctie.html) | 2025 | Pesquisa prévia | Abertura de conta com carteira testada em 13 países | Gerente do funil |
| 10 | [ANPD, Mecanismos confiáveis de aferição de idade](https://www.gov.br/anpd/pt-br/assuntos/eca-digital/mecanismos-confiaveis-de-afericao-de-idade-orientacoes-preliminares.pdf) | 2026 | Pesquisa prévia | Minimização e rastreabilidade vedada; documento preliminar | Bia, Paula |
| 11 | [Agência Senado, ECA Digital entra em vigor](https://www12.senado.leg.br/noticias/materias/2026/03/17/eca-digital-para-protecao-on-line-de-criancas-e-adolescentes-entra-em-vigor) | 2026 | Atividade 1 | Fim da autodeclaração; multa de até 10% do faturamento | Bia, Paula |
| 12 | [Comissão Europeia, blueprint de verificação de idade](https://digital-strategy.ec.europa.eu/en/factpages/blueprint-age-verification-solution-help-protect-minors-online) | 2025 | Pesquisa prévia | Prova de idade sem expor identidade nem vincular transações | Bia, Paula |
| 13 | [Android 16 CDD](https://source.android.com/docs/compatibility/16/android-16-cdd), seções 7.3.10 e 9.11 | 2025 | Atividade 1 | Sem biometria Class 3, o bloqueio de tela libera a chave | Críticas, inegociável 1, ponto 1, Dona Cida, Edvaldo |
| 14 | [ITI, Res. 114](https://mailman.iti.gov.br/images/repositorio/legislacao/resolucoes/em-vigor/RESOLUCAO_114_-_Biometria.pdf) e [IN 05/2021](https://www.gov.br/iti/pt-br/assuntos/legislacao/instrucoes-normativas/IN052021_DOC_05.02__05.03_e_05.05_assinada.pdf) | 2015-2021 | Pesquisa prévia | PSBio, coleta biométrica e emissão por videoconferência | Inegociável 3, Sandra |
| 15 | [CEN/TS 18099:2024](https://standards.iteh.ai/catalog/standards/cen/43336798-87a4-49d1-9a0b-4e74c73345a7/cen-ts-18099-2024) | 2024 | Pesquisa prévia | Ataque que injeta imagem ou vídeo no canal de captura | Elogio a Caio, inegociável 3, Lia, Sandra |
| 16 | [Serasa Experian, fraude de documento a cada 7 minutos](https://www.serasaexperian.com.br/sala-de-imprensa/prevencao-a-fraude/uma-tentativa-de-fraude-de-documento-e-registrada-a-cada-7-minutos-no-brasil-desbancarizados-sao-alvo-principal-revela-serasa-experian/) | 2024 | Atividade 1 | Fraude de documento na abertura de conta, com foto sobreposta | Edvaldo, Gerente do funil, Sandra |
| 17 | [Folha PE, validação do gov.br e golpes](https://www.folhape.com.br/noticias/govbr-validacao-biometrica-de-conta-ouro-dificulta-acao-de-golpistas/402324/) | 2025 | Pesquisa prévia | Golpe como dor real na identidade digital | Dona Cida, Bia |
| 18 | [Graßl et al., Dark and Bright Patterns](https://arxiv.org/pdf/2509.18210) | 2021 (arXiv 2025) | Pesquisa prévia | A maioria aceita tudo nas telas de consentimento | Acordos, Dona Cida, Edvaldo, Bia |
| 19 | [OpenID Foundation, HAIP 1.0](https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html) | 2025 | Pesquisa prévia | Formatos e protocolo comuns de apresentação | Inegociável 2, Gerente do funil, Paula |
| 20 | [W3C, Bitstring Status List v1.0](https://www.w3.org/TR/vc-bitstring-status-list/) | 2025 | Atividade 1 | Revogação sem consultar o emissor a cada uso | Inegociável 2, acordos, Gerente do funil, Paula |
| 21 | [Planalto, MP 2.200-2/2001](https://www.planalto.gov.br/ccivil_03/mpv/antigas_2001/2200-2.htm), art. 10 | 2001 | Atividade 1 | Presunção de veracidade do que é assinado na ICP-Brasil | Gerente do funil |
| 22 | [Android Developers, key attestation](https://developer.android.com/privacy-and-security/security-key-attestation) | 2026 | Atividade 2 | Atestação da chave conferida em servidor de confiança | Elogios a Caio e Rafael, Sandra |
| 23 | [AOSP Biometrics](https://source.android.com/docs/security/biometric) | 2024-2026 | Pesquisa prévia | Só a biometria Class 3 libera chaves do Keystore; a chave fica no hardware | Críticas a Marina e Caio, elogio a Rafael, inegociável 1, ponto 1, Lia, Bia |
| 24 | [FIDO Alliance, WebAuthn Level 3](https://fidoalliance.org/webauthn-level-3-is-now-a-w3c-recommendation/) | 2026 | Atividade 2 | Distingue chave sincronizada de chave presa ao aparelho | Inegociável 1, acordos, Bia, Hipóteses |
| 25 | [AEPD, eIDAS2, the EUDI wallet and the GDPR (II)](https://www.aepd.es/en/press-and-communication/blog/eidas2-the-eudi-wallet-and-the-gdpr-ii) | 2024 | Pesquisa prévia | mdoc e SD-JWT podem não bastar para desvinculação forte | Bia |
| 26 | [Biometric Update, capacitação no Butão](https://www.biometricupdate.com/202504/bhutan-aims-to-upskill-its-citizens-and-grow-awareness-of-national-id-app) | 2025 | Pesquisa prévia | Público de maturidade baixa a média exigiu capacitação | Dona Cida |
| 27 | [Apple Platform Security](https://support.apple.com/guide/security/toc) | 2024-2026 | Pesquisa prévia | Secure Enclave e Face ID protegem chaves | Bia |
| 28 | [Deloitte, Pesquisa Febraban de Tecnologia Bancária 2026](https://www.deloitte.com/br/pt/about/press-room/pesquisa-febraban-2026-volume-1.html) | 2026 | Versão de Marina, não reaberta por mim | 78% das transações de 2025 pelo celular; dado de transações, e não de pessoas (descrição da própria Marina) | Ponto 5 |
| 29 | [Agência Brasil, 14,4 milhões de pessoas com deficiência (Censo 2022)](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2025-05/brasil-tem-144-milhoes-de-pessoas-com-deficiencia) | 2025 | Versões de Caio e Rafael, não reaberta por mim | Deficiência acima de 10% a partir dos 55 anos; 2,7 milhões com dificuldade de manusear objetos | Dona Cida, Hipóteses |
| 30 | Registros da rodada 2 de Marina (`src/03-personas/po-marina-quintela/3 - critica - revisão 1.md`), Caio (`src/03-personas/uxr-caio-brandao/3 - critica.md`) e Rafael (`src/03-personas/dev-rafael-takahashi/3 - critica.md`) | 2026 | Decisão da equipe (em negociação) | Versões remontadas, inegociáveis, críticas e propostas; descrição das fontes dos colegas | Elogios e críticas, resposta às críticas, todos os pontos |
