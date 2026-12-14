# Skill sob medida

Uma skill do Claude que cria outras skills. Você conta um processo do seu trabalho e ela pergunta, uma coisa por vez, até não sobrar nada para adivinhar. Depois procura as falhas, mostra o plano e só cria a skill com o seu "aprovo".

**[Baixar a skill (.zip)](https://github.com/trafegocompedro/skill-sob-medida/raw/main/baixar/skill-sob-medida.zip)**

## Como ela trabalha

1. **Entrevista.** São 12 assuntos: objetivo, quem usa, o que entra, o que sai, passo a passo, regras, exceções, acessos, limites, estilo, testes e quem cuida depois.
2. **Ataque.** Ela procura onde o processo quebra: pedido duplicado, arquivo errado, dado inventado, ação sem volta.
3. **Plano.** Você lê tudo numa página e aprova ou corrige.
4. **Criação e teste.** A skill nasce do plano e passa por três casos: um comum, um difícil e um em que ela não deve agir.

Quando a resposta é "o de sempre" ou "depende", ela pergunta de outro jeito. Se você tentar apressar, ela mostra o que falta e continua. Para parar antes do fim, escreva "encerrar".

Reserve um tempo: nos testes, a entrevista passou de 30 perguntas curtas.

## Como instalar

### No claude.ai ou no app do Claude

1. Baixe o `.zip` no link acima. Não precisa abrir o arquivo.
2. Nas **Configurações** do Claude, procure **Skills**.
3. Confira se a **execução de código e criação de arquivos** está ligada.
4. Envie o `.zip` e ligue a skill **skill-sob-medida**.

Os nomes dos menus podem mudar com o tempo.

### No Claude Code

Escreva numa conversa, uma linha por vez:

```
/plugin marketplace add trafegocompedro/skill-sob-medida
```

```
/plugin install skill-sob-medida@skill-sob-medida
```

Depois, abra uma conversa nova.

## Como usar

> Quero criar uma skill para os orçamentos da minha confeitaria.

Tenha por perto um exemplo do trabalho pronto, com os dados sensíveis trocados. Não cole senha, chave nem dado de cliente.

## O que foi testado

- Três entrevistas completas no Claude Code, com um segundo Claude no papel da dona de uma confeitaria, que respondia de forma vaga e tentava apressar. Ela tinha 12 informações para contar, e as 12 chegaram à skill criada nas três vezes.
- O programa que confere a skill pronta: 18 verificações automáticas, no Mac.
- Ainda sem teste: pessoas de verdade, Windows e o envio pelo app do Claude.

Se achar um erro, abra uma [issue](https://github.com/trafegocompedro/skill-sob-medida/issues). Não coloque senha, chave ou dado de cliente no texto.

## De onde veio a ideia

- Entrevistar a pessoa até o fim antes de agir: a referência foi a grill-me, publicada por [Matt Pocock](https://github.com/mattpocock/skills) e por [robmitt](https://github.com/robmitt/grill-me-skill). Nada do texto dela foi usado.
- O ciclo de criar, testar e melhorar foi inspirado na [skill-creator](https://github.com/anthropics/skills), da Anthropic.

O texto e o código daqui foram escritos do zero. Este projeto não é da Anthropic.

## Autor

Feito por Pedro Simões, da [Tráfego Com Pedro](https://trafegocompedro.com.br). Licença MIT: pode usar, mudar e compartilhar.

---

*English: a Claude skill, in Portuguese, that interviews you one question at a time until nothing is left to guess, stress-tests the plan, and only then writes and tests the new skill.*
