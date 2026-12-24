# Áudio da consequência

Entrada: ação ou transição que precisa ser ouvida, silenciada ou misturada,
e a referência sonora aprovada (ou a lacuna explícita).

Com tela, a primeira superfície é a porta. A cama para nela; o avanço
que abre dispara `dash` e fecha com `land` em `beginRun()`. Attract não consome a seed.
A porta também lê a legenda que o mixer ainda guarda — sem isto o fim
existia no áudio e sumia na abertura. Texto no disco não é mix ouvido.

Áudio AAA não é quantidade de arquivos. É mix: o jogador ouve a causa, o
efeito e o espaço, e o silêncio também informa. A referência do jogo define a
estética. Restrições a estilos e fornecedores pertencem à configuração local;
origem, integridade e adequação ao consumidor continuam no recibo.

`context --focus audio` seleciona esta receita. `roles <projeto>` lê os
papéis que o código declara (`const SOUNDS` ou `sounds.json`) e os arquivos
em `public/sfx`. Nomeia o `duckMs` que a tabela já declara. Sem duck a
chave some. Nomear não é mix ouvida. `roles --fill` sugere um id do acervo ou a ficha do
stem do starter que casa; `--apply` copia o id do acervo ou o stem
do starter com créditos — e recoloca o WAV se o recibo já está e
origem e licença casam. `sfx copy` do acervo faz o mesmo e
declara `heard` falso. `sfx copy` continua o caminho explícito.
O starter `canvas-arcade`
já traz design original (CC0) em `public/sfx/<papel>.wav` e carrega no
mixer. O pedido que chega antes do WAV — ou enquanto o contexto
ainda está suspenso — fica na fila e toca quando o buffer entra ou
o gesto retoma, sem segunda legenda. Os stems sobem juntos: collect
não espera dash terminar. Wav no lugar não pede ogg. O gesto
(tecla, toque ou controle) retoma o contexto suspenso. Retomar, fila e
paralelo não são mix ouvido.
Coleta e guarda sobem de tom com a corrente; o erro não herda o tom.
A legenda desses dois papéis nomeia a mesma aposta. Sem o número
o tom falava e a faixa calava. O erro emite `lost`; a faixa nomeia
a corrente que caiu e cala a aposta quando era zero. Não herda
`chain`. Número na legenda não é mix ouvido.
Coleta, queda, raspo, impacto, avanço, o término, a guarda e o fim levam o x do campo; o panner
marca o lugar. Número no panner não é mix ouvido. O término (`land`) é
voz própria, mais curta que o dash; sem o papel o aterrissar é mudo.
`sfx --from` / `--as` desloca a voz no papel que o mixer já toca;
depois de um `note`, `start` e `next` apontam esse comando.
Arquivo ausente é lacuna do verbo, não silêncio deliberado.
O loader marca o primário que esgota as extensões; o painel
nomeia os vazios mesmo quando outro papel já registrou.
A região viva espelha a lacuna na porta e no fim — o convite
some a tabela. Catálogo completo não entra. Relê quando o
fetch termina — pintar só no boot some o que chegou.
Variante ausente não é lacuna. Decode nulo tenta a próxima
extensão; wav ilegível não esconde o ogg nem o pedido.
Nomear o 404 não é mix ouvido.
`heard` é sempre falso. Sem `shared/sfx`, `--fill` nomeia o stem
do starter que casa, `--apply` o copia ou recoloca o WAV se o recibo já está, `sfx search` nomeia o mesmo stem.
`sfx info` lê a chave e nomeia o stem que o recibo lista e o
disco perdeu, `sfx verify` nomeia os stems sem cruzar o
que não existe. `sfx summary` lista todos os stems já no
`public/sfx` e `sfx serve`
recusa. Com sons no acervo, `sfx serve` abre a página de escuta —
se `shared/sfx/ui` faltar, o harness gera a lista e nomeia o
som que o catálogo lista e o disco perdeu. `sfx verify`
nomeia o som que o catálogo lista e o disco perdeu —
não despeja errno. Tocar nessa
página não é mix ouvida no jogo. Isso não
autoriza improvisar licença. Arquivo no disco não é mix ouvido. Crescer o acervo é `sfx import ARQUIVO
--metadata JSON` (ffmpeg) ou `sfx seed` com `selection.json` local.
`sfx info ID` lê a ficha do acervo ou a chave do stem do starter —
o recibo que lista um stem e o disco perdeu não é id desconhecido;
se o inspect já mediu o pico, o `sfx info` nomeia o pico que o inspect já mede. Pico no recibo não é mix ouvida.
`sfx export ID --to PASTA` copia bytes e
créditos do acervo ou do stem do starter que `sfx info`
já nomeia — o recibo que lista um stem e o disco perdeu
não é id desconhecido; exportar não inventa bytes.
`sfx copy` leva o mesmo stem para a pasta do
jogo. `--apply` também leva o stem do starter. Importar e exportar não é ouvir. O acervo compartilhado é ADAPT, não o
primeiro ciclo.

## 1. Nomear a camada

Antes de importar, diga qual papel o som cumpre. Camadas típicas; use só
as que o jogo tem:

- **Ação / Foley** — passos, impactos, recusas, UI que é verbo.
- **Mundo** — ambiente, ocupação do espaço, clima, máquinas.
- **Música** — tensão, exploração, vitória; não papel de parede.
- **Stinger / one-shot** — marco (descoberta, morte, checkpoint).
- **Silêncio** — ausência deliberada após impacto, em menu, na morte.

Um arquivo sem papel e sem consumidor não é áudio do jogo; é lixo no disco.
Token de áudio no Art Bible precisa apontar o consumidor real (bus, evento,
cena), como qualquer outro token.

## 2. Seguir a ação até o mix

Para o verbo ou a transição em pauta:

1. **Disparo** — o que no estado dispara o som? Input, colisão, UI, timer,
   rede? Disparo duplicado (dois listeners, restart sem stop) é o defeito
   mais comum.
2. **Corpo** — ataque, sustain, release. One-shot sem cauda pode parecer
   clique; loop sem fade parece falha.
3. **Ducking** — música e ambiente cedem à ação importante? Stinger come
   a voz do verbo? Prioridade explícita evita volume máximo em tudo.
4. **Espaço** — 2D/3D, oclusão, distância. Só quando o jogo já tem (ou
   precisa de) espacialização; não adicione HRTF para cumprir checklist.
5. **Interrupção** — pause, aba, morte, restart, troca de cena, unfocus.
   Áudio que sobrevive é regressão de [ciclo de vida](lifecycle.md).
6. **Descarte** — montar → desmontar → montar. Voz fantasma ou bus
   duplicado indicam recurso sobrevivente.

Feel e áudio se confirmam: [feel](feel.md) descreve o impacto; esta receita
garante que ele se ouve e se cala na hora certa. O one-shot de impacto
dispara no **mesmo frame** do hit-pause e do flash. Som atrasado não “pesa”
o golpe — denuncia a costura. Som é o juice de maior retorno por esforço;
verbo mudo continua sendo o defeito mais barato de corrigir e o mais caro
de deixar.

### Auditar eventos compostos antes de ampliar camadas

- Uma lista de arquivos não preserva o contrato de um evento composto. Exporte
  filhos, bases, curvas e controles com valores integrais e fonte/versionamento;
  contagens de arrays omitidos não permitem reproduzir seu comportamento.
- Valide ausências, ciclos, profundidade e total de nós fora do gatilho. Preserve
  relações desabilitadas para diagnóstico, filhos compartilhados e zeros explícitos.
  Estrutura válida não prova herança, interpolação, seleção de variantes ou unidades.
- Confronte o grafo com as chamadas manuais existentes antes de ativá-lo. Um filho
  já emitido por outra rota pode duplicar som e custo; resolver nomes e referências
  antecipadamente evita pesquisa recursiva a cada evento.
- Compare clipe-fonte, evento resolvido e chamada real do runtime. A fixture precisa
  respeitar aliases, preparação anterior ao clipe e os limites entre ações. Em tempo
  simulado acelerado, registre separadamente chamadas e vozes admitidas: orçamento
  baseado no relógio de áudio não avança junto com a simulação. Essa prova não mede
  latência física, FPS ou escuta.

## 3. REUSE → ADAPT → CREATE

Ordem:

1. Consumidor e evento já existentes no jogo.
2. `shared/sfx` no laboratório, se a pasta existir na raiz de `--root`.
3. Acervo do próprio projeto (com crédito e licença já registrados).
4. Download ou síntese com lacuna e registro de origem. Geração externa
   distingue preview de asset aprovado; não torna o fornecedor obrigatório.

Adapte pitch, volume e envelope no canônico antes de duplicar o arquivo.
Trocar um wav sem atualizar pivot rítmico, ducking ou interrupção é
regressão.

Registre a direção sonora no design system. Gravação, síntese, chip/lo-fi e outros
estilos são escolhas do projeto; consulte a política local antes de importar.

## 4. Música como design

Música muda comportamento. Defina o que ela informa (perigo, progresso,
calma) e o que a corta (stinger, diálogo, morte). Teste transição: entrar
e sair de combate/menu/cutscene sem clique, sem camada dupla e sem
silêncio acidental de vários segundos, salvo se o silêncio for a direção.

Não use a faixa como prova de atmosfera se o verbo continua mudo. Em
recorte sem música, declare a escolha; não invente trilha para o scanner
ficar verde.

## 5. Provar com e sem

Compare nas mesmas condições, **com som e com mute**. O jogo ainda precisa
ser legível no silêncio quando o recorte exigir acesso ou ambiente ruidoso.
Verifique:

- Ação central audível contra o ambiente.
- Recusa audível e distinta do sucesso.
- Pause/reset sem cauda.
- Save/load ou troca de nível sem overlap.
- Volume relativo: UI não grita sobre o mundo; impacto não estoura.

Teste técnico de decode não aprova mix. Avaliação do agente não é
aprovação do usuário. Sem referência sonora, a lacuna permanece explícita.

Origem: piso de áudio do [README](../README.md),
[qualidade](../references/quality.md),
[ambição](../references/ambition.md) e catálogo `shared/sfx` do laboratório.
O acervo `shared/sfx` do laboratório não vive neste repositório. O
starter `canvas-arcade` inclui design original em `public/sfx`.

## Implementação de referência e degraus

`src/game/audio.js` do starter `canvas-arcade` traz barramentos, prioridade, ducking
só na cama (`music`), limite de vozes, rodízio de variantes e legenda.
O aviso crítico não some o próprio verbo. Os papéis do verbo e a
cama (`bed`, loop no barramento de música; o relógio da sessão dilata
a cama só na partida — o fecho sobe em cima dele), o fecho (`close`, tap e
legenda "últimos segundos"), a prática (`live` com `threat`,
"a ameaça começa" — a porta reusa a voz sem o tap e continua
"a chuva começa"),
a guarda (`stir`, "a folga acaba" — a chuva não some, só
afrouxa),
o orbe perdido (`missed`,
"orbe perdido") têm design original e variante
(`-b`) em `public/sfx`. No `over` a cama solta com fade; pause, title
e aba escondida continuam cortando a cama seco. No campo a pausa
também corta as vozes do verbo que ainda soavam. No fim e na
porta o `hush` não corre: a cortina já venceu e o stinger
precisa atravessar. Arquivo no disco não é mix ouvido. `npm run sfx -- --from dash --as brighter`
desloca a voz no papel que o mixer já toca; `--as` precisa de `--from`.
`npm run peak` relata o pico do
arquivo. `npm run mix` soma as vozes de uma partida simulada com o mesmo
palco, folga, ducking e taxa da corrente do mixer. Nenhum dos dois é mix ouvido. `heard` continua falso. Toda
informação sonora precisa de equivalente visual — requisito de
[acessibilidade](accessibility.md), não recurso extra. Degraus da dimensão `audio_mix`:
[barra de acabamento](../references/production-bar.md#audio_mix--mixagem-não-arquivos).

## Som nos jogos publicados

Som como evento nomeado com mix em banco, música pela fase da partida, voz com portão e som de impacto
que escala com o acerto: [O que os jogos publicados têm em comum](../references/shipped-games.md),
itens 9 e 10.

## Aprendizados de memória e transporte

Casos e limites em [aprendizados de aplicações](../references/sources.md#aprendizados-de-aplicações).

- O tamanho comprimido não mede áudio decodificado. Conte frames, canais e formato
  dos buffers no contexto real; a taxa de saída pode diferir da taxa do arquivo.
  Registre PCM separadamente de heap JavaScript, download e memória total.
- Dividir o transporte e remontar bytes por hash pode atender a um limite individual
  de arquivo sem cortar a gravação. Isso não reduz, por si, a memória após decodificar.
- Desconectar um nó, liberar referências e fechar o contexto são sinais distintos;
  nenhum isoladamente comprova coleta imediata. Teste pausa, reinício e desmontagem.
- Callback de áudio, capacidade de render e silêncio durante um teste técnico não
  demonstram FPS nem aprovação sonora. Medir alocação com canais em zero não é ouvir.
- Streaming é candidato quando o contrato permite; valide continuidade, latência,
  interrupção e qualidade antes de trocar o carregamento integral. Sem esse teste,
  registre a hipótese e o custo atual, sem anunciar ganho ainda não observado.

## Aprendizados de carregamento, formato e entrega

[Origem e limites](../references/sources.md#aprendizados-de-aplicações).
Detalhes de navegador ficam no [pack Web](../packs/platforms/web.md#conteúdo-e-pipeline).

- **O som do verbo não pode chegar depois do verbo.**
  - *Quando aplicar:* sempre que as gravações carregam em segundo plano enquanto o jogo já
    deixa agir. A primeira ação pode sair muda, e nenhum teste de decodificação percebe.
  - *O que fazer:* a cena só começa quando estiver decodificado tudo o que ela pode tocar,
    atrás do mesmo estado de carregamento dos outros assets. Download que falha é repetido.
    Falha persistente vira erro com repetir, não uma cena muda.
  - *O que verificar:* conte, durante o jogo, os pedidos de som sem gravação pronta. Exija
    zero com cache frio e rede lenta, e compare com a versão anterior nas mesmas condições.
  - *O que invalida:* um evento que toca antes da espera (tela sem gate, lobby) ou um som
    fora do conjunto preparado.
  - *Limite:* a garantia aumenta a espera em rede lenta. Meça e reporte esse custo.
  - *Caso:* antes, 114 pedidos mudos em 20 s a 4 Mbit/s; depois, 0.
- **Dividir o acervo por modo, fase ou onda exige medir o que cada contexto toca.** No caso de
  origem, armas, jogador, inimigos e interface se repetiam em todos os modos, e a divisão só
  economizou as caudas de sala das outras arenas (~5%). Toda exclusão precisa de um teste de
  cobertura que chame todo evento sonoro do motor e confira o conjunto preparado. Prove o teste
  retirando de propósito um som necessário.
- **Entrega sem perda antes de entrega com perda.**
  - *Master PCM:* pode viajar num formato sem perdas, com o master como reserva do mesmo take.
  - *Conferência automática:* a do arquivo tem de ser automática; o FLAC traz o MD5 das
    amostras no cabeçalho.
  - *Metadados e tamanho:* confira também canais, taxa, bits e duração; a igualdade de
    samples não prova esses campos. Prefira o derivado apenas quando for menor: cabeçalhos
    podem fazer um take curto crescer. Guardar masters de reserva aumenta o pacote em
    disco, embora reduza a transferência normal; não confunda isso com economia de PCM.
  - *Conferência no destino:* uma vez por plataforma, compare as amostras decodificadas com o
    master.
  - *Formato com perda (Opus, AAC, MP3):* é decisão de produto com escuta humana. AAC e MP3
    ainda criam emenda em loop por atraso do codificador.
  - *Caso:* 11,77 → 6,69 MB, com amostras idênticas em Safari, Chrome e Firefox.
- **A escolha de formato por capacidade declarada precisa de uma saída quando a decodificação
  falha.** Recusa de decodificação troca o formato daquele take e, na sessão, dos seguintes.
  Arquivo ausente só troca aquele take.
- **Prova de cache antigo exige um controle que realmente permaneça antigo.** Arquivos
  grandes podem não ficar armazenados ou ser expulsos durante a carga do jogo. Semeie a
  resposta antiga nas condições de entrega (incluindo compressão), confirme que um fetch
  default a reutiliza sem rede e só então teste a nova visita/revalidação do consumidor.
  Um teste que recebeu a versão nova porque não havia cache não aprova invalidação.
- **Limites de download e decode têm escopos diferentes.** Quando dois bancos compartilham
  um contexto, um teto em cada carregador não limita o trabalho conjunto. Coordene a
  decodificação no escopo necessário sem reduzir automaticamente os downloads paralelos.
  Verifique chamadas reais à API com os bancos concorrentes, falha/retry e descarte;
  compare tempos e amostras PCM sob limites diferentes. Um mock do contador não demonstra
  o pico real. Contextos independentes continuam podendo somar trabalho: declare o escopo
  do teto e prove transições de sessão antes de chamá-lo de limite de toda a aplicação.
- **Rejeitar a espera não cancela um decoder nativo em andamento.** Quando a API não oferece
  interrupção, descarte resultados tardios, mas mantenha a vaga até o trabalho terminar.
  Caso contrário, cancelar e preparar novamente pode ultrapassar o teto. Trabalho ainda
  na fila deve ser removido sem impedir outro consumidor. Prove cancelamento antes e depois
  do início, e liberação única quando callback e promessa notificam o mesmo resultado.
  Limitar tarefas não reduz o PCM final; poucos pontos de RSS não provam pico instantâneo,
  economia fixa de RAM ou desempenho em aparelho não medido.
- **Admissão de eventos e fontes reais são grandezas diferentes.** Uma janela curta de
  admissão pode terminar antes da gravação e cada evento pode iniciar várias camadas.
  Registre fontes agendadas, em execução pelo relógio, em fade e aguardando `ended`;
  conte descarte separadamente. Propague o grupo explicitamente pelas receitas compostas,
  sem depender do último evento global. Identidade ausente permanece desconhecida.
  Confira os registros contra as chamadas reais à API e não retenha histórico ilimitado.
  A contagem temporal não certifica audibilidade, e música transmitida exige ciclo próprio.
- **Disputa de orçamento respeita a composição.** Selecione/verifique as camadas
  antes da admissão, reserve espaço para o conjunto e remova o grupo antigo inteiro,
  incluindo fontes agendadas. Uma decisão por camada pode deixar apenas um detalhe
  tocando; verifique também receitas que chamam outras receitas com admissão própria.
  Reproduza uma vaga restante, rejeição total e saturação de fontes com saída real.
  Consistência do grupo não aprova prioridades, fades ou performance: meça o custo
  e preserve a falha quando o alvo não for atingido.
- **Compare a mixagem com a própria base antes de exigir igualdade binária.** Buffers
  decodificados iguais podem produzir pequenas diferenças de ponto flutuante ao somar
  camadas e processar dinâmica. Repita também cenas densas da mesma versão; fixe e
  registre limites numéricos antes de revalidar o candidato, preservando as falhas.
  Arquivo, agenda, velocidade e término continuam exigindo igualdade quando o contrato
  é preservar o som. Um controle com alteração deliberada deve reprovar o comparador.
  Tolerância numérica não aprova escuta nem serve para justificar corte de camadas.
  Separe o custo da instrumentação do produto; menos nós não prova menor tempo.
- **Reaproveitamento de nós exige propriedade e reset.** Se o perfil apontar custo
  na criação de controles de volume, compare um cache limitado de nós desconectados.
  Um controle não pode pertencer a duas fontes ativas; callback atrasado não pode
  reciclar ou desconectar o nó da próxima reprodução. Cancele a automação anterior
  antes de definir o novo valor e prove fade, cancelamento e loop em sequência.
  O limite do cache restringe retenção ociosa, nunca sons. Descarte deve esvaziá-lo
  e impedir devoluções tardias. Não estenda o resultado a filtros com memória ou
  fontes de uso único. Menos alocações não prova menor p95 ou economia de RAM;
  registre essas grandezas separadamente.
- **Hipóteses com prova pendente:**
  - *Prioridade de vozes:* um teto global que recusa voz nova pode calar o som do próprio
    jogador. A alternativa de middleware é roubar a voz mais distante ou mais baixa. Meça as
    recusas numa cena cheia antes de mudar.
  - *Chave de silêncio:* em plataformas com chave de silêncio, efeitos e música podem obedecer
    a ela de formas diferentes. Teste no aparelho antes de escolher a categoria de sessão.
