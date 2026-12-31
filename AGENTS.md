# Contribuir com o Alan Studios Framework

Vale para editar **este repositório**. Para criar, mudar ou avaliar um jogo, siga
[SKILL.md](SKILL.md): nada abaixo se aplica ao jogo.

## Comandos

```sh
python3 scripts/check.py                                       # gate anti-slop e suíte inteira, em paralelo
python3 -m unittest tests.test_commands                        # um arquivo
python3 -m unittest tests.test_game.HarnessTest.<nome_do_teste>  # um teste
(cd assets/starters/canvas-arcade && npm test)                 # só se o starter mudou; pede Node 20+
```

Rode os testes do que mudou enquanto trabalha e o `check.py` uma vez, no fim: repetir teste
verde não acrescenta prova. Mudança arriscada no harness pede mais. Em sessão na nuvem, um
hook roda o `check.py` ao encerrar o turno se algum arquivo mudou.
A suíte Python usa só a biblioteca padrão. A suíte inteira (`check.py`) também
roda o starter e pede Node 20+ e npm; não há pacote Python para instalar.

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

- **Comando sem volta é bloqueado** pelo hook `.claude/hooks/deny-irreversible.py`
  (descartar trabalho, forçar push, mesclar PR), inclusive com `git -C` e
  `--force-with-lease`. As regras `Bash()` em `.claude/settings.json` cobrem a
  grafia comum. Ninguém está olhando numa sessão longa. Se um bloqueio
  atrapalhar, diga qual; não procure outra forma de fazer o mesmo.

## Antes de concluir

Leia o [HANDOFF.md](HANDOFF.md) antes de uma mudança de comportamento: critério de aceite,
o que não fazer e o que está aberto. Documentação e mensagens em português; nomes de campo,
chave e ID em inglês. O repositório é público: nenhum nome de projeto, pessoa, conta ou
caminho privado.
