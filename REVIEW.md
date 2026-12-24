# Instruções de revisão

Falha grave aqui é o harness **afirmar o que não observou**: `verified` como status, ou
`observed`, `felt`, `heard`, `granted` e afins com `true`. É sempre Important. Também é
Important apagar ou sobrescrever arquivo do projeto de quem usa o framework.

- Alegação sobre comportamento precisa de arquivo e linha como evidência.
- Se o defeito é parte de um padrão, diga o padrão, para corrigir todos os casos.
- Teste novo que só confirma que uma frase aparece, ou comando que casa o nome em vez de
  verificar a propriedade, é defeito: aponte.
- Mudança em `scripts/slop_baseline.json` para cima precisa de motivo no PR.
- Mudança em frase de `references/` ou `recipes/`: confira se algum `marker_source()` em
  `scripts/game.py` dependia dela.
- Pule o que o CI já cobre: gate anti-slop e suíte.
- Estilo e nome são Nit. No máximo cinco por revisão.
