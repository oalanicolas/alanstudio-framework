# Contribuir com o Alan Studios Framework

Vale para editar **este repositório**. Para criar, mudar ou avaliar um jogo, siga
[SKILL.md](SKILL.md): nada abaixo se aplica ao jogo.

## Comandos

```sh
python3 -m unittest discover -s tests -t tests                 # suíte inteira, cerca de 3 min
python3 -m unittest tests.test_commands                        # um arquivo
python3 -m unittest tests.test_game.HarnessTest.<nome_do_teste>  # um teste
python3 scripts/slop_gate.py                                   # gate anti-slop, o mesmo do CI
(cd assets/starters/canvas-arcade && npm test)                 # só se o starter mudou; pede Node 20+
```

Rode os testes do que mudou enquanto trabalha e a suíte inteira uma vez, no fim: ela é
lenta e repetir teste verde não acrescenta prova. Mudança arriscada no harness pede mais.
A suíte usa só a biblioteca padrão do Python; não há dependência para instalar.

## O que o código não deixa óbvio

- **Prosa é lida em execução.** `marker_source()` em `scripts/game.py` casa regex com
  frases de `references/`, `recipes/`, `README.md` e `SKILL.md`. Reescrever uma frase pode
  calar um aviso do harness, então edição de documentação também pede a suíte no fim.
- **Três lugares, um comando.** `commands/commands.json`, `commands/<nome>.md` e a tabela do
  `SKILL.md` precisam concordar. O contrato está em [commands/README.md](commands/README.md).
- **`SKILL.md` entra inteiro em toda invocação** e tem teto de 140 linhas no teste. Detalhe
  vai para a referência que a tarefa carrega.
- **Nenhum leitor afirma o que não observou.** `verified` nunca sai como status, e campos
  como `observed`, `felt`, `heard` e `shipped` são sempre `false`. Lista completa nas
  invariantes do [HANDOFF.md](HANDOFF.md).
- **Texto que só confirma texto não entra.** Não escreva na documentação que um comando
  "nomeia o que outro arquivo já recusa", nem teste que só confirme uma frase. Foi o ciclo
  que levou ao fechamento do PR #6; o gate mede parte disso.
- **Skills do cérebro** vivem em `assets/cerebro/genealogia-jogos/.agents/skills/`;
  `.claude/skills/` ao lado só tem vínculos para elas.

## Antes de concluir

Leia o [HANDOFF.md](HANDOFF.md) antes de uma mudança de comportamento: critério de aceite,
o que não fazer e o que está aberto. Documentação e mensagens em português; nomes de campo,
chave e ID em inglês. O repositório é público: nenhum nome de projeto, pessoa, conta ou
caminho privado.
