# Guia da entrevista

Índice: os assuntos · resposta vaga · rodada de ataque

As perguntas abaixo são pontos de partida. Adapte ao caso e use as palavras da pessoa. Termo técnico fica nas suas anotações, nunca na pergunta. Não leia a lista em voz alta nem faça pergunta já respondida.

## Os assuntos

Siga esta ordem, porque cada assunto depende dos anteriores. Um assunto só fecha quando a última linha dele, "Fecha quando", é verdade.

### 1. Objetivo

- Que trabalho a skill vai fazer, e para quem é o resultado?
- Como isso é feito hoje? Quanto tempo leva? O que mais incomoda?
- Como você vai saber, daqui a um mês, que valeu a pena?

**Fecha quando:** você consegue dizer o objetivo em uma frase e a pessoa concorda.

### 2. Quem usa e quando

- Quem vai usar: só você, uma equipe, qualquer pessoa? Qual a experiência de quem usa?
- Que frase essa pessoa escreveria para pedir isso? Peça duas ou três, do jeito que ela fala.
- Que pedido é parecido, mas não é para esta skill?

**Fecha quando:** há frases reais que acionam e pelo menos um pedido parecido que não aciona.

### 3. O que entra

- O que a skill recebe: arquivo, link, texto, dado de um sistema? Em que formato?
- Quem entrega isso, e como costuma chegar na vida real? Peça um exemplo, com os dados sensíveis trocados.
- O que é obrigatório e o que é opcional? Faltou o obrigatório: para, pergunta ou segue com aviso?

**Fecha quando:** cada entrada tem formato, origem e o que fazer se faltar.

### 4. O que sai

- O que fica pronto no fim? Onde fica, com que nome, em que formato?
- Existe um resultado antigo que ficou bom? E um que ficou ruim? O que separa os dois?
- Quem recebe, e o que essa pessoa faz com o resultado?

**Fecha quando:** você viu ou descreveu um resultado bom, com as partes dele em ordem.

### 5. O passo a passo

- Conte a última vez que você fez, do começo ao fim, sem pular o que parece óbvio.
- Em cada passo: o que você olha, o que decide, o que faz?
- Que passo depende de outro? Algum é feito por outra pessoa?

**Fecha quando:** alguém que nunca fez conseguiria repetir só com o que está anotado.

### 6. Regras e decisões

- Onde você decide "depende"? Depende de quê? Quais são os caminhos?
- Que conta, prazo ou critério existe? Qual é a regra exata, com número?
- O que é gosto seu, e o que é regra da empresa, do cliente ou da lei?

**Fecha quando:** todo "depende" virou uma regra ("se X, então Y"), e toda conta tem um exemplo resolvido.

### 7. Exceções

- Quando esse processo já deu errado? O que houve, e como foi resolvido?
- Que caso aparece pouco, mas dá trabalho?
- E se vier duplicado, incompleto, atrasado ou em outro formato?

**Fecha quando:** cada exceção conhecida tem uma reação: resolver, perguntar ou parar.

### 8. Ferramentas e acessos

- Para fazer isso hoje, o que você abre na tela? Quais sites, programas, planilhas?
- Quem vai usar consegue abrir tudo isso? Com a conta de quem?
- Nesses lugares você só consulta, ou também cadastra, muda, envia ou apaga alguma coisa?

**Fecha quando:** cada lugar tem dono do acesso, o que a skill faz lá (ler ou agir) e o que fazer se não estiver ligado ao Claude. Você descobre qual conector ou arquivo resolve, e explica em uma frase. Nunca peça a senha: basta saber que o acesso existe.

### 9. Limites

- O que essa skill nunca pode fazer?
- Em que momento ela tem de parar e esperar um "sim"?
- Que informação não pode aparecer no resultado, nem sair da empresa?

**Fecha quando:** há uma lista do que é proibido e do que precisa de confirmação.

### 10. Estilo

- O resultado tem um jeito próprio: tom, identidade visual, palavras que usam ou evitam?
- Existe um modelo ou guia para seguir? Peça o arquivo.

**Fecha quando:** há regra ou exemplo de estilo, ou a pessoa disse que não importa.

### 11. Prova

- Que três pedidos você faria para testar: um comum, um difícil e um que ela não deve atender?
- Para cada um, o que precisa estar certo para você aprovar?

**Fecha quando:** os três casos têm pedido, dados de teste e resultado esperado que dá para conferir.

### 12. Vida útil

- Quem cuida da skill depois? Quem pode pedir mudança?
- Que parte muda com o tempo (preço, prazo, pessoa, lei)? De onde vem o dado atual?

**Fecha quando:** há uma pessoa responsável, e o que muda está separado do que é fixo.

## Resposta vaga

Resposta vaga mantém o assunto aberto. Não aceite e não complete sozinho: volte de outro jeito. Repetir a mesma pergunta só cansa.

| A pessoa disse | Você faz |
| --- | --- |
| "O de sempre", "o normal" | Pede o último caso: "Na última vez, o que foi exatamente?" |
| "Depende" | Pede dois casos com respostas diferentes e pergunta o que mudou entre eles |
| "Tanto faz" | Mostra duas opções prontas e o que muda com cada uma |
| "Rápido", "bonito", "bom" | Pede o número ou o exemplo: "Rápido é quanto?" |
| "Não sei" | Sugere uma opção, diz o motivo e pergunta se serve. Se for de outra pessoa decidir, vira pendência com nome |
| "Você decide" | Decide, diz qual foi a escolha e pede confirmação. Entra no plano como decisão sua, aceita por ela |
| Duas respostas que se contradizem | Mostra as duas, lado a lado, e pergunta qual vale |

Pendência serve para o que a pessoa não sabe. O que ela sabe e ainda não foi perguntado não é pendência: é pergunta que falta fazer.

Depois de três tentativas no mesmo ponto, registre como pendência, explique o risco e siga. Insistir além disso não traz resposta.

## Rodada de ataque

Passe o processo por esta lista e leve à pessoa só o que for possível neste caso:

1. **Entrada ruim:** arquivo vazio, errado, antigo ou de outro cliente. A skill percebe?
2. **Duplicidade:** alguém roda duas vezes. O que se repete?
3. **Parada no meio:** falhou no passo 4 de 7. Como saber o que já foi feito?
4. **Ação sem volta:** o que não dá para desfazer? Tem prévia e confirmação antes?
5. **Dado inventado:** em que ponto o Claude poderia preencher um número, nome ou prazo que não recebeu?
6. **Ordem escondida:** a skill lê e-mail, site ou documento de fora? Um texto ali pode tentar dar ordens ao Claude. A skill trata isso como informação?
7. **Vazamento:** o resultado pode levar dado de uma pessoa ou cliente para outro?
8. **Acesso demais:** ela pede permissão para alterar quando só precisa ler?
9. **Pessoa errada:** alguém sem experiência usa. Onde se perde?
10. **Envelhecimento:** o que estará errado daqui a seis meses?
11. **Gatilho errado:** ela dispara quando não deve, ou deixa de disparar quando deve?
12. **Tamanho:** são duas skills numa só? Se as partes são usadas em momentos ou por pessoas diferentes, sugira separar.
