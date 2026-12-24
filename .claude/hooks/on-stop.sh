#!/bin/bash
# Hook Stop: em sessão na nuvem, roda scripts/check.py antes de o Claude encerrar o turno.
# Saída 0 deixa encerrar; 2 devolve a falha ao Claude. Saída 1 seria lida como hook quebrado.
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 2

state="$(git rev-parse --absolute-git-dir)/on-stop"
mkdir -p "$state"

# Identidade do conteúdo, com ou sem commit: turno que não mudou arquivo não paga a suíte.
cp "$(git rev-parse --git-path index)" "$state/index" 2>/dev/null
# Se o git não consegue medir (repositório aninhado sem commit, por exemplo), a árvore fica vazia e a suíte roda.
tree="$(export GIT_INDEX_FILE="$state/index"; git add -A >/dev/null 2>&1 && git write-tree 2>/dev/null)"
[ -n "$tree" ] && [ "$tree" = "$(git rev-parse -q --verify 'origin/main^{tree}')" ] && exit 0

warn() { echo '{"systemMessage": "scripts/check.py ainda falha: '"$1"'"}'; exit 0; }

# Mesmo conteúdo da última vez: passou, ou o Claude já viu a falha e explicou em vez de corrigir.
if [ -n "$tree" ] && [ "$tree" = "$(cat "$state/tree" 2>/dev/null)" ]; then
  [ -e "$state/tries" ] && warn "nada mudou desde a última tentativa"
  exit 0
fi

python3 scripts/check.py > "$state/log" 2>&1 < /dev/null
result=$?
# Só depois do resultado: verificação interrompida não pode contar como feita.
echo "$tree" > "$state/tree"
if [ "$result" -eq 0 ]; then
  rm -f "$state/tries"
  exit 0
fi

echo x >> "$state/tries"
if [ "$(wc -l < "$state/tries")" -gt 3 ]; then
  : > "$state/tries"  # zera a conta, mas a falha continua conhecida
  warn "três correções não bastaram"
fi

echo "scripts/check.py falhou:" >&2
tail -n 80 "$state/log" | tail -c 8000 >&2
echo "Se o teste estiver errado ou a causa estiver fora do seu alcance, não contorne: diga o que impede." >&2
echo "Verificação falhou"  # sem stdout, um 'no such file' no log é lido como hook ausente
exit 2
