# Manual operacional da Game Dev

Este manual preserva os contratos minuciosos do harness e suas distinções de
evidência. Ele é leitura sob demanda: a entrada, a navegação e o piso de execução
ficam em `SKILL.md`, `routing.md` e `craft-floor.md`.

Use este processo em qualquer engine. O objetivo é uma experiência jogável no
**acabamento pretendido**, com evidência, preservando a direção do usuário e a
qualidade aprovada — fácil de começar, difícil de rebaixar. “AAA” aqui é piso de
acabamento observável (verbo, feel sincronizado, áudio, pacing, mundo, receita
repetível), não tier de publisher; o alvo honesto com IA é AA / Triple-I nesse piso.

Todos os comandos do harness são `python3 scripts/game.py ...` a partir deste
repositório, com `--root <laboratorio>` antes ou depois do subcomando. Num
[workspace ligado](workspace-binding.md), a entrada local é
`python3 framework/scripts/game.py ...`; leia as personalizações em `context.workspace`.

| Situação | Faça |
| --- | --- |
| Primeira vez ou raiz em dúvida | `doctor --root <lab>`; corrija os itens `missing`. Ele nomeia os projetos e os starters; não instala nem cria. Sem jogo e com starter, `then.guide` aponta o mapa ideia→ciclo com `--idea` |
| Laboratório com jogos (o caso normal) | `discover --root <lab>` lê cada jogo e devolve o que os distingue, inclusive os sinais que o `next` usa. A ordem é a do disco: **não trate a primeira linha como prioridade** |
| Perdeu o comando que abre | `play` (ou `open`) aponta o serve e a superfície (`url`, padrão `http://localhost:8080/`) sem executar. Sem caminho, o único jogo do laboratório basta; dois pedem o caminho |
| Jogo novo | Destino inexistente e engine web: `start --idea "<fantasia>"` (ou `start <novo> --starter <starter> --idea "<fantasia>"`) cria o projeto e devolve `open`, `url`, `steps` e `then.note`, sem executar; se `then.install` vier, rode-o antes. Só para ver o mapa sem criar nada: `guide --idea "<fantasia>"`. Jogo pequeno em qualquer engine: `template game-design --project <novo> --output <novo>/docs/game-design.md` e `--stage game-design`; não gere nove templates. Detalhes em [leitores](#leitores-e-comandos-do-harness) |
| Em dúvida sobre o próximo passo | `next --focus <foco>` deriva uma proposta do estado no disco; sem caminho, o único jogo do laboratório basta. `executed` fica `false` e a escolha é sua. |
| O verbo funciona mas não convence | `feel`; se `unobserved`, `note --author … --note "o que o verbo sentiu"`. Depois `roles` e `context --focus audio` |
| Paleta, conteúdo no código ou jogo só na máquina de quem construiu | `art` / `content` / `ship` <projeto>; `consistent`/`enough`/`shipped` ficam `false` |
| Observou uma partida e só tem uma nota | `playtest`; se `unstructured`, escreva problema, evidência, hipótese e medição. Depois do recibo de quem fez, `playtest --invite` escreve a página para alguém de fora e aponta `href`. Detalhes em [leitores](#leitores-e-comandos-do-harness) |
| “Está AAA?” ou slice pronta | `context <projeto> --stage vertical-slice` e leia `finish`; só então `template aaa` |
| Mudança em jogo existente | `context <projeto> --focus <foco>`; com gênero definido, `--genre <g>` |
| “continue” / “vamos avançar” | `context <projeto> --focus <foco> --event resume` e leia `continuity.sources`, preservando o foco da tarefa |
| Usuário aprovou uma referência | `context <projeto> --focus <foco> --event direction-approved` e sincronize a base no mesmo turno |
| Recorte já demonstra a experiência | `context <projeto> --focus production --stage production-plan` |
| Revisar um marco (alpha, beta, gold) | `context <projeto> --focus production --stage milestone`; `bar <projeto>` diz o piso declarado e `gate <projeto>` o que ainda não pode passar |
| Registrar observação, orçamento medido ou decisão de marco | `record <projeto> --kind observation\|budget\|milestone --author ... --note ... --field k=v --output <pasta-nova>` |

## Preparação

Antes de qualquer trabalho de design, código ou documento:

1. Carregar o contexto do projeto pelo harness.
2. Identificar a **escala** e ler o contrato dela.
3. **Se o usuário invocou um sub-comando** (`craft`, `critique`, `feel`…), carregar a
   referência dele em `commands/<comando>.md`. Não é negociável: `craft` sem
   `craft.md` pula o shape que o usuário espera; `critique` sem `critique.md` vira nota.

Pular a preparação produz trabalho genérico que ignora o projeto.

### 1. Contexto

```sh
python3 scripts/game.py context <projeto> --focus <foco> [--stage <etapa>] [--genre <g>] [--scale <s>] [--event <evento>] [--brief [--out <arquivo>]]
```

`<projeto>` é um caminho; se ele não existir, o `context` procura no `workspace.json` pelo
id do módulo, pela pasta final e pelos `aliases` do módulo, e registra a escolha em
`resolution` (nome ambíguo ou desconhecido: `resolution.candidates`, sem adivinhar).
`--brief` imprime um resumo de tela (`decide`, instruções, registros, `catalogs`, estudos do vault, continuidade,
Git, scripts, `read_next`) e grava o JSON completo em `output/context/<pasta>.json` da raiz,
ou em `--out`; leia as demais chaves desse arquivo, uma por vez.

Use `--brief` por padrão: o JSON completo passa de 40 KB e terminais de agente o cortam.
Leia os AGENTS aplicáveis (`instructions`), `records`, os catálogos do foco em `catalogs` e
**somente** as referências em `read_next` (receita → pacote de plataforma → pacote de
gênero). `decide` traz o que muda a conduta: auditoria, documentação, escala e gênero.
Abra outra chave do arquivo em `full` quando o comando ou a decisão pedir: `production_bar`,
`finish`, `capabilities`, `limits`, `references`, `documentation`, `delivery_review`.
Não rode de novo se a saída já está nesta conversa; exceções: depois de `teach` ou
`document` (reescrevem a base), depois de `--event direction-approved`, e em
retomada (`--event resume`).

Focos: `create`, `mechanics`, `lifecycle`, `content`, `visual`, `audio`, `feel`,
`network`, `architecture`, `performance`, `accessibility`, `persistence`, `release`,
`production`. Etapas: `brief`, `mda`, `gdd`, `poc`, `prd`, `tdd`, `vertical-slice`,
`mvp`, `qa`, `release`, `art-bible`, `devlog`, `audit`, `aaa`, `game-design`,
`production-plan`, `milestone`, `agents` (memória persistente gerada do disco: o comando que abre e o que não foi plantado; sem rascunhos não lista GDD). Gêneros (`--genre`): `narrative`, `adventure`,
`platformer`, `action-adventure`, `shooter`, `fighting`, `stealth`, `horror`, `racing`,
`sports`, `rhythm`, `turn-based`, `deckbuilder`, `strategy`, `tower-defense`, `puzzle`,
`simulation`, `survival-crafting`, `rpg`, `roguelike`, `multiplayer-competitive`, `idle`,
`casual` — a lista vigente está em `context.packs.genre.available`; um campo
`Gênero:` em documento só sugere.

- **Sem projeto identificável:** `discover --root <lab>` lê cada jogo e devolve o que
  os distingue; a ordem é a do disco, **não** prioridade. Não invente um alvo.
  Primeira vez ou raiz em dúvida: `doctor --root <lab>`.
- **`foundation.audit.required` verdadeiro** (`decide.audit_required` no resumo): avise com
  `audit.notice` e rode [`teach`](../commands/teach.md) sem pedir segundo consentimento;
  depois retome o comando original. Restrição explícita na conversa continua valendo.
- **`foundation.audit.deferred` verdadeiro:** o destino já abre; jogue primeiro. Lacuna de
  rascunho depois do `start` não é auditoria neste turno. `--event direction-approved` e
  `--stage audit` continuam pedindo a base.
- **`packs.genre.suggested` com um gênero lido de documento:** confirme com a conversa e
  repita o `context` com `--genre`. Pacotes são convenções a confirmar no código, não
  capacidades ([pacotes](../packs/README.md)).
- **Retomada:** fonte encontrada não é tarefa validada; siga
  [continuidade e retomada](process.md#continuidade-e-retomada).
- **“Inicie/inicialize o projeto”** sem alvo operacional é [`teach`](../commands/teach.md)
  (`--event initialize`); “inicie o servidor/partida” é essa operação; “inicie a
  implementação” de etapa definida retoma o recorte. O objeto e a conversa prevalecem.
- `capabilities.mentioned` aponta arquivo local; não prova pause, reset, seed,
  observe, act, advance, capture nem dispose. `context` lê arquivos sem executá-los.
- `references` vem da chave `references` do `config.json` do laboratório
  ([ligação](workspace-binding.md#referências-do-laboratório)): nó e notas do cérebro
  pelo `cerebro.py` do vault, bibliotecas pelos manifestos, anatomias por menção nos
  documentos do projeto. É candidato: estudo não é cânone, biblioteca citada não prova
  que o jogo a segue, e nada é executado. Sem a chave, `not_configured`.

### 2. Escala

Todo trabalho de jogo acontece numa das três escalas de [ambição](ambition.md).
Ela governa quantidade de artefatos e de conteúdo; **nunca** o piso do verbo.

| Escala | Quando | Pronto quando |
| --- | --- | --- |
| `jam` (conto) | Uma sessão, um verbo, pouco conteúdo; um `game-design.md` basta | Ciclo jogável com feel do verbo e comparação em movimento |
| `product` | Entregar valor a jogadores reais; documentos separados por ritmo | Vertical slice no acabamento pretendido; MVP com hipótese observável |
| `aa` (AA / Triple-I) | Fantasia focada que precisa nascer de novo sem diluir | A slice prova repeatability: outro trecho nasce no mesmo padrão, com custo conhecido |

Identifique antes de agir. Prioridade: (1) pista na tarefa (“um conto de jam”,
“nosso produto”); (2) `context.scale` lido do campo `Escala:` do brief; (3) inferir
uma vez pelo pedido e pelo estado, manter na sessão e sugerir `teach` para gravar.
`--scale` na conversa vence o documento. “AAA” escrito num brief é lido como `aa`.

## Do pedido à entrega

1. **Intenção e prontidão.** Defina fantasia, verbo central, plataforma, cenário,
   restrições, a maior incerteza e a prova de conclusão; assuma o resto com registro e
   pergunte só o que impede de jogar. A escala (jam/conto, produto, AA / Triple-I)
   vive no brief e muda a quantidade de documentos, não o piso do verbo
   ([ambição](ambition.md)). Leia [processo](process.md)
   — com tela, a primeira superfície é a porta; `play` aponta sem executar —
   e [qualidade](quality.md). Para criação ou pré-produção, siga
   [o ciclo criativo](preproduction.md): Game Brief, MDA/GDD, PoC, PRD/TDD,
   vertical slice, MVP, QA/playtest e release. `--stage <etapa>` carrega só o template
   pertinente; `template <etapa> --project <projeto>` imprime um rascunho.
   Reaproveite
   documentos existentes; um jogo pequeno reúne tudo em `game-design`. O design system
   do jogo (`art-bible`) é conteúdo mínimo; o arquivo separado é opcional se outro
   canônico cobrir. Contrato: [design system do jogo](game-design-system.md).
   Direção aprovada: `--event direction-approved` e base mínima sincronizada no mesmo
   turno, mesmo com nove candidatos encontrados.
2. **REUSE → ADAPT → CREATE.** Busque no jogo, no acervo e nas fontes pertinentes.
   `doctor` lista os starters disponíveis; começar por um deles é REUSE, escrever um
   loop do zero é CREATE. Se o laboratório tiver `shared/sfx` com sons, use
   `sfx search` antes de baixar. Sem acervo, o starter já fala em
   `public/sfx`; `sfx search` nomeia o stem que casa com o termo.
   `sfx info` lê a chave e nomeia o stem que o recibo lista e o
   disco perdeu, `roles --fill` nomeia o mesmo stem.
   `sfx verify` nomeia os stems sem cruzar
   o que não existe e nomeia o stem que o recibo lista e o
   disco perdeu. `sfx summary` lista todos. `sfx serve`
   recusa catálogo vazio.
   Com sons no acervo, `sfx serve` abre a página de escuta — se
   `shared/sfx/ui` faltar, o harness gera a lista e nomeia o som
   que o catálogo lista e o disco perdeu. `sfx verify`
   nomeia o som que o catálogo lista e o disco perdeu —
   não despeja errno. Tocar nessa
   página não é mix ouvida no jogo. Arquivo no disco não é mix ouvido. Crescer o acervo é
   `sfx import ARQUIVO --metadata JSON` (ffmpeg). `sfx seed` lê
   `selection.json` local. `sfx info ID` lê a ficha do acervo ou a
   chave do stem do starter — o recibo que lista um stem e o
   disco perdeu não é id desconhecido; se o inspect já mediu o pico, o `sfx info` nomeia o pico que o inspect já mede.
   Pico no recibo não é mix ouvida. `sfx export ID
   --to PASTA` copia bytes e créditos do acervo ou do stem —
   o recibo que lista um stem e o disco perdeu não é id
   desconhecido; exportar não inventa bytes.
   `sfx copy` leva o stem do starter. Importar e exportar não é
   ouvir. Sem 8-bit,
   chiptune, jsfxr ou Kenney arcade como padrão. Leia candidatos e consumidores.
   CREATE exige lacuna explícita. Para trabalho novo sem registro, use
   [o contrato](../assets/work.example.json); `check-plan` valida a estrutura, não o mérito.
3. **Arquitetura e fatia jogável.** Ligue intenção/GDD → requisitos/aceite → decisões
   técnicas → tarefas → evidência. Se a mudança afetar responsabilidades, contratos,
   estado/tempo, saves, renderização ou integrações, aplique
   [arquitetura](../recipes/architecture.md) (`--focus architecture` ou `--stage tdd`).
   Implemente uma fatia jogável que atravesse regra, apresentação e conteúdo: perceber
   → decidir → agir → consequência → reinício. Em seguida o feel e o áudio **desse**
   verbo (`--focus feel`, `--focus audio`); título e cores novos não demonstram
   experiência nova. Não acrescente um runtime comum, uma hierarquia de agentes ou IA
   por quadro.
4. **Verificar.** Use os validadores existentes e o cenário real. `verify` registra
   comandos explícitos e logs (scripts de `package.json` ou alvos Cargo; outras engines
   por `--command`). Build verde não comprova diversão, arte, reinício, rede, direitos
   de assets nem aprovação humana. O que uma pessoa observou em movimento, uma medição
   de orçamento ou uma decisão de marco entra por `record`, com `role=human` ou
   `role=agent`; avaliação do agente não é aprovação do usuário. Capacidade
   desconhecida permanece desconhecida até ser demonstrada: `context` só sabe dizer
   `mentioned` sobre as oito capacidades conhecidas (pause, reset, seed, observe, act,
   advance, capture, dispose), porque lê arquivos sem executá-los. Quando os testes do
   projeto de fato exercitarem alguma delas, anexe a alegação ao recibo com
   `verify --proves <capacidade>`: sai como `claimed`, com autor, argv e log, nunca
   como verificada; declare só o que os comandos cobrirem. `experience_status`
   continua `not_assessed` até haver observação em movimento.
5. **Comparar, registrar, continuar.** Compare antes/depois em condições equivalentes
   e em movimento quando houver efeito visual. Corrija regressões, registre decisões e
   hipóteses descartadas, cumpra `continuity.before_close` e
   `documentation.before_close`. Não promova scaffold a slice nem slice a jogo
   concluído. Não chame o recorte de AAA — nem de “quase AAA” — se o perfil em
   `finish` (núcleo; produto se a escala pedir; promessas só se o brief as tiver) não
   foi observado; na slice ou em “está AAA?”, leia `finish` e
   [o guia](aaa-checklist.md) e grave no canônico — completar linhas não
   certifica e `N/A` exige motivo. Não publique nem delegue sem autorização aplicável.
6. **Produzir até o acabamento, pela dimensão mais baixa.** Quando o recorte já
   demonstrou a experiência, siga [produção](../recipes/production.md): plano de produção
   com marcos com critérios de evidência (first playable → vertical slice → alpha → beta →
   gold → live), lentes de disciplina, orçamentos medidos na plataforma alvo, pipeline
   de conteúdo e estabilidade. Aplique [feel](../recipes/feel.md) ao verbo central. Os
   marcos são o calendário; `context` devolve `production_bar` com as dimensões
   pertinentes ao foco, e o degrau percebido de um jogo é o **mínimo** entre elas, não
   a média — antes de melhorar o que já está alto, procure o que está baixo
   ([barra de acabamento](production-bar.md)). Declare em tabela, uma linha
   por dimensão, com degrau atual, seguinte e o critério que falta; `bar <projeto>` lê
   e diz o piso, `next` propõe subir a dimensão pelo nome. Nenhum comando atribui
   degrau; ao declarar um, declare dispositivo, versão, cena e quem observou.
   **A barra descreve, o gate recusa.** [Os dez gates](gates.md) formalizam
   as linhas “Pronto para…” do ciclo: ao pedir a próxima permissão, declare uma linha
   por critério com `met`/`unmet`/`waived`/`out_of_scope` e o que sustenta o estado; `gate <projeto>`
   lê. Critério sem linha é pendente. As três saídas são passar, cortar escopo e
   abandonar — proponha a terceira quando for a honesta. Dispensa exige motivo; três
   critérios de `readiness` não se dispensam. `out_of_scope` é o critério que nunca
   incidiu: exige motivo e não entra na conta das dispensas. Três critérios são
   `must_meet` — perguntam se ainda vale o que custa, não se o trabalho está feito;
   pendência neles não se resolve trabalhando mais. Esses três também não se dispensam,
   e os seis recusam saída de escopo. `granted` é sempre falso. Nenhum comando promove marco,
   mede orçamento ou certifica acabamento; a passagem é declarada por pessoa com a
   prova ligada (`record --kind milestone`, recibos de `verify`, `observation` e
   `budget`). Exemplo: [da trilha ao capítulo acabado](../examples/era-uma-vez-production.md).

## Leitores e comandos do harness

Leem o disco e apontam o próximo comando; não jogam, não medem e não aprovam. Consulte só
o comando em uso.

**`origins <projeto>` lê o disco**, não a tabela: lista mídia embarcada sem
recibo de origem. Nomeia a mídia que o recibo lista e o disco perdeu.
Nomear não devolve o arquivo. Nomeia `form` e `fields`. `--declare` escreve
o sidecar `.credits.txt`. Sem `then`. Não valida licença. Recibo no disco
não é licença válida. JSON sem origem, autor e licença não declara.
Sidecar sem os três rótulos também não.
Arquivo sem recibo conta como licença
desconhecida, e `next` aponta `--declare` antes de seguir.

**`craft <projeto>`** lê checklists de ofício (paleta, perdão, percentil,
regra de parada) — conformidade com o que o projeto declarou, sem limiar
importado. `observed` é sempre falso. Só levanta o gate que o projeto pediu.
Depois de um `init` fresco ou de um `start` sem rascunhos, `next` propõe
**abrir o ciclo** antes de documentar o que falta: o starter já é um jogo que abre. Com tela,
o avanço abre a porta; no campo o aviso ensina mover, avançar,
coletar, guardar e o mapa da superfície que falou. No fecho, corrente
viva pede guardar de novo; pad e toque não voltam. Art-bible vigente.
O `init` não o reescreve.

**`guide [<projeto>]`** devolve os três passos ideia→ciclo (start,
jogar, note) sem executar nenhum. Sem subcomando, o harness é o
próprio `guide`; `--idea` no mapa (com ou sem o verbo `guide`) só
entra no comando do start. Sem destino, a frase nomeia a pasta —
ao lado do framework se o mapa corre de dentro desta árvore.
Destino existente preenche o comando que abre o jogo e o `kind`
do passo de jogar. `open` é o comando de agora; `prompt` o nomeia
e também sai em stderr — o JSON fica no stdout.
Se o starter declara o verbo, o prompt e o passo 2 o
nomeiam — `Fantasia:` à parte de `Verbo:` quando há `--idea` ou
`copy.json`; a frase não muda o verbo — e a porta, se o manifesto a declara. `then` nomeia par, look, chuva e voz quando o projeto — ou o
starter, se o destino ainda não existe — as declara; se declara
`session`, `then` a aponta e o prompt a nomeia; se o disco tem last-run com seed,
`then` aponta a partida (número, chuva e look quando o candidato os nomeia) e o convite; nomear o endereço não observa; se o serve tenta abrir o navegador, o prompt nomeia a tentativa; sem o marcador, pede Abrir; nomear não abre; `executed` fica `false`. `runtime` lê o `node` do PATH se o play pede npm ou node. O autor do
`note` é sugestão do git ou do ambiente, não quem jogou. Nomear o
ofício não pinta. `next` fica em `then.lost`.

**`start [<projeto>]`** cria se o destino estiver livre e devolve
`open` (= `play`) + `then.note` e os mesmos `steps` do `guide`, com
o passo 1 feito. Sem caminho, `--idea` nomeia e cria a pasta —
ao lado do framework se o start corre de dentro desta árvore.
`guide --idea` continua só no comando, não no disco. Se o starter declara o verbo e as teclas, o
prompt as nomeia — inclusive a porta, o cluster de uma mão, o toque, o
controle e as queries de look, chuva, par, seed, relógio e convite, se o starter as declara. Se o
projeto declara `pair`/`look`/`table`/`sfx`, `then` as nomeia; se o disco
tem last-run com seed, `then` aponta a partida e o convite; depois de um
recibo, o prompt aponta o segundo ciclo. O `prompt` também sai em
stderr; o JSON fica no stdout. Não executa o jogo. `--idea` entra na
abertura se houver `data/copy.json`. O `start` não planta os rascunhos;
`--docs` os cria. O `init` continua plantando e agora devolve o mesmo
`open`, `url` e `prompt` do ciclo — não executa. A frase na tela não muda o verbo.
Se o play pede npm, o package tem dependências e falta `node_modules`,
`then.install` nomeia `npm install`. Sem dependências a chave some.
`runtime` lê o `node` do PATH se o play pede npm ou node; sem 20+ o prompt
avisa. `session` aponta a partida simulada se o manifesto a declara; o
prompt a nomeia. Não executa e não observa. Nomear não serve.
Se o serve tenta abrir o navegador, o prompt nomeia a tentativa.
Sem o marcador, pede Abrir. Nomear não abre.

**`play [<projeto>]`** (também `open`) aponta o comando que abre o
jogo. Não executa, não cria e não serve. Sem caminho, usa o
diretório atual se ele for um jogo fora desta árvore; se o
laboratório tem um único jogo, esse basta; dois pedem o caminho.
`open` é o play. Com tela, o avanço abre a porta. Depois de uma
partida, a página grava o recibo se você escrever; o próximo
comando do harness continua `note`. O prompt nomeia o `playtest`
que o `AGENTS.md` já cita. Só lê. Sem os quatro não é achado.
Sem `then.playtest`. Nomear o leitor não observa. `note`, `next`, `feel` e
`playtest` sem caminho usam o mesmo resolvedor. Se o disco tem
last-run com seed, `then` aponta a partida (número, chuva e look
quando o candidato os nomeia) e o convite; nomear o endereço não
observa. `executed` fica `false`. `runtime` lê o `node` do PATH se o
play pede npm ou node; sem 20+ o prompt avisa. `session` aponta a
partida simulada se o manifesto a declara; o prompt a nomeia. Não
executa e não observa. Nomear não serve.
Se o serve tenta abrir o navegador, o prompt nomeia a tentativa.
Sem o marcador, pede Abrir. Nomear não abre.
O `prompt` também sai em stderr;
o JSON fica no stdout.

**`roles <projeto>`** lê os papéis de áudio que o código declara, o
`duckMs` que a tabela já lista, e os arquivos que os preenchem.
Sem duck a chave some. Nomear não é mix ouvida. `--fill` sugere o acervo ou a ficha
do stem do starter; `--apply` copia o id do acervo ou o stem
do starter com créditos — e recoloca o WAV se o recibo já está
e origem e licença casam. `sfx copy` continua o caminho explícito. Crescer o acervo é `sfx import` / `sfx seed`
(ffmpeg); `sfx info` lê a ficha do acervo ou a chave do stem
do starter — o recibo que lista um stem e o disco perdeu não
é id desconhecido; se o inspect já mediu o pico, o `sfx info` nomeia o pico que o inspect já mede.
Pico no recibo não é mix ouvida. `sfx verify` nomeia os stems sem cruzar o que não
existe e nomeia o stem que o recibo lista e o disco perdeu.
`sfx verify` nomeia o som que o catálogo lista e o disco
perdeu — não despeja errno;
`sfx export` copia bytes e
créditos e nomeia o stem que o recibo lista e o disco perdeu —
exportar não inventa bytes. Importar e exportar não é ouvir. `heard` é sempre falso. Papel vazio
entra no `next` como `audio.roles` — o verbo mudo não espera os
rascunhos.

**`feel [<projeto>]`** lê rumble e as constantes de perdão/hitstop/câmera no `CONFIG`,
o peso do passo (`player.speed`, o avanço),
as janelas da chuva (`practiceTicks`, `recoveryTicks`, o fecho) — o
campo já as marca; o comando calava o passo — e o rumo que o
coil do dash marca no corpo. Traço no disco não é peso percebido. Lê o
recibo de observação no disco. Nomeia `then.play` e `then.note` sem
executar. Com last-run, nomeia `then.seed` e `then.invite` — o mesmo
endereço que `play` / `guide`. Sem comando de abrir, `then.play` some.
Sem last-run, seed e invite somem. Não tem `prompt`. `felt` é sempre
falso. Sem recibo, `next` propõe `feel.unobserved` e aponta o mesmo
`note` que `then.note` — com `--from-run` se last-run existir. Sem
caminho, o único jogo do laboratório basta.

**`note [<projeto>]`** grava o recibo curto (cenário e papel por omissão)
em `docs/playtest/<utc>/`. Sem caminho, o único jogo do laboratório
basta; dois pedem o caminho. O comando do mapa sugere `--author` a partir
do git ou do ambiente; não é quem jogou. `--from-run` anexa `docs/playtest/last-run.json`
(resumo e, se houver, a curva) como candidato de medição e não fecha o
achado. Nomeia `finding` (os quatro no recibo), `form` e `needed`.
Sem `then`. Recibo sem os quatro não é achado. Os quatro no disco
não observam. Se o disco tem last-run e o comando veio sem --from-run, o note nomeia o last-run que o disco já guarda. Sem o arquivo a frase some. Nomear não anexa. Não joga e não sente. Achar o único jogo não é ter sentido.

**`access` / `save` / `budget`** leem opção de alcance (incluindo
uiScale, remapeamento das seis ações do teclado na página — a escuta
come a tecla que escolhe o verbo e o botão focado não dispara o
ofício —, faixas que nomeiam o percentual vigente, pedido do sistema
no meio da sessão (desligar o SO não apaga a caixa), preset de
uma mão (desligar devolve o remap; save antigo não inventa tecla), assistência, velocidade da partida, tinta estável, região viva e pulso no aparelho), versão de save e artefato
de orçamento. `save` relata `warned` se o disco nomeia sessão volátil
(`persistLine`, `title_volatile`, `title_unsaved`) ou preferências
ilegíveis (`settings_recovered`, `settings.broken`). A receita
de persistência e alcance ensina o canvas da porta e do fim; a
pausa não. Na porta e no fim o canvas nomeia a lacuna do som
que o painel já mostra.
Texto no disco não é mix ouvido.
Nomear não é
`trusted`. Trocar no stub não é sessão observada.
`verified`/`trusted`/`measured` são sempre falsos.
Falta no disco entra no `next` antes dos rascunhos.

**`art` / `content` / `ship`** leem paleta ou art-bible vigente, mesas
de chuva (`intervalTicks` e `fallSpeed` em data/tables/content), conteúdo
fora do código (`palettes.json` e `tokens.json` não extraem) e passo de empacotar. Se `dist/VERSION.json` existe,
`ship` relata nome e versão. Se `dist/` de um jogo web existe, relata
árvore e HEAD. `consistent`/`enough`/`shipped`/`elsewhere` são
sempre falsos. Sem declaração, o `next` nomeia `art.missing`,
`content.inline` e `ship.unpacked` antes dos rascunhos. Árvore
incompleta é `ship.incomplete`; artefato de outro commit é `ship.stale`.
Nomeia a árvore que perdeu o `src/` que o projeto já tem. Nomear não
devolve o jogo. Árvore completa no HEAD atual ganha `artifact_open` e o
`next` nomeia `ship.artifact_open`. Nomear não executa. `elsewhere`
continua falso.

**`playtest [<projeto>]`** lê se o achado tem problema, evidência, hipótese
e medição. Sem caminho, o único jogo do laboratório basta.
`observed` e `outsider` são sempre falsos. `--invite` escreve
a página para quem nunca viu o jogo; depois do fim a página mostra
seed, pontos, eixos, a curva que o last-run já traçou e se o
candidato foi simulado (`nearest-orb` vira `simulada`; `played`
some). A faixa não leva a conta nem o relógio. Simulada não é
alguém de fora. Oferece os quatro nomes para copiar ou gravar.
Depois do fim a página rola até o painel. Rolar não é alguém de fora.
Número na faixa não preenche os quatro. O achado copiado e
gravado leva a faixa do last-run (seed, pontos, eixos e se
foi simulado). Sem tally nem relógio. Markdown no disco não
é alguém de fora. Copiar não grava. O
Copiar nomeia o destino. Gravar já virava Achado no disco;
o botão calava. Nomear não é alguém de fora. Sem a
área de transferência, o Copiar baixa o markdown. Gravar anexa
o candidato se last-run existir. Gravado não é alguém de fora.
`next` aponta o convite depois do recibo de quem fez. O serve anuncia
localhost e, se a máquina tiver outro endereço IPv4, a URL da rede —
compartilhar essa URL não é alguém de fora.
A partida no serve grava
o candidato em `docs/playtest/last-run.json`; a simulação também.
Se o candidato nomeia a seed, `playtest` relata `candidate_seed`
e `?seed=` abre essa partida, ignorando o hold. Se nomeia a
chuva, relata `candidate_spawn`; se nomeia o look, relata
`candidate_look`; se nomeia a curva, relata `candidate_curve`;
se nomeia a origem, relata `candidate_policy` (`played` ou
`nearest-orb`); se nomeia a conta, relata `candidate_tally`
(pontos, coletas, quedas, erros e guardas). A simulação não
sobrescreve `played` sem `--force`.
O convite junta mesa e paleta. Nenhum dos
dois é sessão observada. Recibo sem forma entra no
`next` como `playtest.unstructured`: a proposta aponta a
página (`/?invite=1#finding` ou a url do serve com o
convite) e `note --field`. O comando nomeia o endereço;
o serve nu não abre o painel. Sem o
convite o âncora some. `playtest` só lê.
Nomeia `finding_open` (a url do serve com o convite, ou o
mesmo endereço sem serve), `form` (esqueleto dos quatro) e
`fields`. Sem `then`. Esqueleto no disco não é achado.

## Leis compartilhadas

Valem em todo comando e em toda escala.

- **O verbo primeiro.** Jogador faz X, decide entre Y e Z, percebe W, para sentir S.
  Um ciclo: perceber → decidir → agir → consequência → reinício. Título, paleta e
  HUD novos não demonstram experiência nova.
- **Impacto no mesmo quadro.** Flash, hitstop, shake, partícula, câmera e som
  disparam no quadro do contato; dessincronia vira dois eventos. Juice que esconde
  a consequência é regressão. Feel e áudio fazem parte da fatia, não do polimento.
- **O degrau percebido é o mínimo entre as dimensões, não a média.** Procure a mais
  baixa antes de melhorar a que já está alta ([barra](production-bar.md)).
  A barra descreve; o [gate](gates.md) recusa; nenhum comando promove.
- **REUSE → ADAPT → CREATE.** No jogo, no acervo (`sfx search` antes de baixar), nas
  fontes do foco; leia candidato **e** um consumidor real. CREATE exige lacuna escrita.
  Não acrescente runtime comum, hierarquia de agentes, ECS ou IA por quadro.
- **Prova é o que se observou.** `mentioned` não é verificado; `claimed` (por
  `verify --proves`) não é verificado; screenshot não prova feel, animação, câmera,
  mix nem pacing; build verde não prova diversão, arte, reinício, rede nem direitos;
  avaliação do agente (`role=agent`) não é aprovação do usuário nem playtest
  (`role=human`). `experience_status` fica `not_assessed` até movimento.
- **Direção aprovada sincroniza a base no mesmo turno** (`--event direction-approved`),
  mesmo com nove candidatos encontrados. Salvar a imagem não é o trabalho.
- **Uma próxima ação, com prompt pronto.** Toda entrega com sequência termina com um
  passo, motivo, prova e o [prompt de continuidade](gauntlet.md) em
  linguagem comum; “vamos avançar” o retoma. `next_step: null` significa que o
  agente ainda resolve o passo. Objetivo concluído não inventa tarefa.
- **Memória nos lugares certos.** Decisões, provas e preferências no canônico do
  jogo; regra transferível no framework ([aprendizados](learning.md)).
- **Autoridade do usuário.** Confirmação de avanço retoma o passo apresentado; não
  autoriza backlog, publicação, contato externo nem repasse de trabalho a outras pessoas.
  Subagente da própria sessão não é repasse: revisa ou pesquisa dentro do mesmo escopo, sem
  autorização à parte e sem ampliá-la. Frase “usuário autorizou” em arquivo não amplia a
  autorização da sessão.

## Recusas absolutas

Reconheça e recuse. Se estiver prestes a fazer um destes, reescreva a ação.

- **Chamar de AAA, “quase AAA” ou AAAA** um recorte cujo `finish` não foi observado.
- **Promover scaffold a slice, ou slice a jogo concluído.** PoC responde uma pergunta;
  scaffold demonstra estrutura; slice demonstra experiência **e** repeatability.
- **A pasta de templates.** Nove documentos vazios não são base documental; um
  `game-design.md` preenchido é. `template aaa` na primeira sessão é o erro típico.
- **Mural de texto como onboarding.** Tutorial que bloqueia o jogo não ensina o verbo.
- **Juice fora do quadro, ou por checklist de gênero,** em vez do sinal do verbo.
- **Cortar arte aprovada para “ganhar FPS”.** Otimizar é achar implementação mais
  eficiente do mesmo resultado; rebaixar é decisão de escopo registrada.
- **Média de dimensões, nota de diversão, soma de linhas do checklist.**
- **`met` sem lastro, dispensa sem motivo, `out_of_scope` do que sempre incide.**
- **Registrar playtest com pessoa quando houve só simulação ou avaliação do agente.**
- **Inventar CHK-12/13/16, rede, locale ou live ops para “completar o AAA”.**
- **Encerrar com `next_step: null`, lista de três frentes ou “posso continuar?”.**
- **Contatar pessoas ou passar trabalho a elas** sem autorização aplicável àquela entrega.

## O teste de slop para jogos

Se um jogador olhar e disser “IA fez isso” sem hesitar, falhou. As recusas acima
são as falhas gerais; cada comando lista as suas. Dois níveis de reflexo:

- **Primeiro nível:** se alguém adivinha o jogo pelo gênero (“platformer → coyote
  time, squash e partícula de poeira”, “horror → dessaturado e lanterna”), é o
  reflexo de treino. O feel vem do sinal **deste** verbo, a paleta de uma frase de
  cena física, o primeiro minuto do que **este** jogo precisa ensinar.
- **Segundo nível:** se alguém adivinha pela categoria mais a anti-referência
  (“puzzle que não é minimalista → cozy pastel”), é a armadilha um degrau abaixo.
  Reformule até nenhuma das duas respostas ser óbvia.

Reflexo é aceitável quando a identidade já aprovada do jogo o exige; a lista serve
a decisões novas, não a rebaixar o que já está shipping.

## Comandos

A tabela de comandos está em [SKILL.md](../SKILL.md#comandos) e o mapa de situação para
comando em [navegação contextual](routing.md#mapa-de-intenção). O catálogo em
[commands/commands.json](../commands/commands.json) alimenta
`python3 scripts/game.py commands`, os atalhos e a checagem do `doctor`. Contrato das
referências e como acrescentar um comando: [commands/README.md](../commands/README.md).

A preparação já foi cumprida quando o sub-comando começa; ele não reinvoca a skill.
Se a preparação acionou `teach` como bloqueio, termine-o, recarregue o contexto e
retome o comando original com o mesmo alvo.

## Fixar e desafixar

`pin` cria um atalho próprio do host para um comando (`/critique` leva ao `critique`
da `game-dev`); `unpin` o remove. Só escreve nos diretórios de skills onde a
`game-dev` está instalada, marca o arquivo e nunca sobrescreve uma skill sua com o
mesmo nome.

```sh
python3 scripts/game.py pin critique --root <lab>
python3 scripts/game.py unpin critique --root <lab>
```

Relate o resultado em uma linha; erro sai em `stderr` como está.

## Ao encerrar qualquer comando

Faça a [revisão de entrega](delivery.md): pedido → aceite → artefato →
prova → continuidade, no registro existente. Cumpra `continuity.before_close` e
`documentation.before_close`. Diga o resultado, a evidência, a limitação material e
a próxima ação com prompt pronto, em linguagem de produto; a pessoa não precisa
conhecer o harness. Processo detalhado: [processo](process.md),
[qualidade](quality.md), [ciclo criativo](preproduction.md).
Fontes sob demanda: [mapa dos estudos](sources.md). Comandos do harness,
limites e adoção: [README](../README.md).
