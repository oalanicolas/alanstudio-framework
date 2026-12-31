#!/usr/bin/env python3
"""Nega comando sem volta pelo efeito, não pela grafia.

As regras Bash() de `.claude/settings.json` casam o texto que o host vê.
`git -C . clean -fd` e `git push --force-with-lease origin main` escapam
dessa lista. Este hook lê o comando, separa subcomandos e recusa o efeito.
"""
from __future__ import annotations

import json
import shlex
import sys

SEPARATORS = {"&&", "||", ";", "|", "|&", "&", "\n"}
WRAPPERS = {"timeout", "time", "nice", "nohup", "stdbuf", "command", "builtin", "noglob"}
GIT_ARG_OPTS = {
    "-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix",
    "--config-env", "--attr-source", "--exec-path",
}
GIT_FLAG_OPTS = {
    "-p", "-P", "--paginate", "--no-pager", "--bare", "--no-replace-objects",
    "--literal-pathspecs", "--glob-pathspecs", "--noglob-pathspecs",
    "--icase-pathspecs", "--no-optional-locks", "--no-lazy-fetch",
}


def deny(reason: str) -> None:
    json.dump({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }, sys.stdout)
    sys.stdout.write("\n")


def tokens_of(command: str) -> list[str]:
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    return list(lexer)


def segments(tokens: list[str]) -> list[list[str]]:
    found: list[list[str]] = [[]]
    for token in tokens:
        if token in SEPARATORS:
            found.append([])
        else:
            found[-1].append(token)
    return [part for part in found if part]


def strip_prefix(tokens: list[str]) -> list[str]:
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if token in WRAPPERS:
            i += 1
            if token == "timeout" and i < len(tokens) and tokens[i][:1].isdigit():
                i += 1
            continue
        if "=" in token and not token.startswith("-") and token.split("=", 1)[0].isidentifier():
            i += 1
            continue
        break
    return tokens[i:]


def git_subcommand(tokens: list[str]) -> tuple[str, list[str]] | None:
    if not tokens or tokens[0] != "git":
        return None
    i = 1
    while i < len(tokens):
        token = tokens[i]
        if token in GIT_FLAG_OPTS:
            i += 1
            continue
        if token in GIT_ARG_OPTS:
            i += 2
            continue
        if token.startswith("--git-dir=") or token.startswith("--work-tree=") or token.startswith("--namespace="):
            i += 1
            continue
        if token.startswith("-") and token != "-":
            i += 1
            continue
        return token, tokens[i + 1:]
    return None


def short_flags(token: str) -> str:
    if token.startswith("-") and not token.startswith("--") and token != "-":
        return token[1:]
    return ""


def push_is_forced(args: list[str]) -> bool:
    for token in args:
        if token in {"-f", "--force", "--force-with-lease", "--force-if-includes"}:
            return True
        if token.startswith("--force-with-lease=") or token.startswith("--force-if-includes="):
            return True
        if "f" in short_flags(token):
            return True
        if token.startswith("+") and token != "+":
            return True
    return False


def checkout_discards(args: list[str]) -> bool:
    if "--" in args:
        return True
    for token in args:
        if token in {"-f", "--force"} or "f" in short_flags(token):
            return True
    return False


def irreversible(tokens: list[str]) -> str | None:
    tokens = strip_prefix(tokens)
    if not tokens:
        return None

    git = git_subcommand(tokens)
    if git:
        sub, args = git
        if sub == "clean":
            return "git clean descarta trabalho sem volta"
        if sub == "restore":
            return "git restore descarta trabalho sem volta"
        if sub == "reset" and any(token == "--hard" or token.startswith("--hard=") for token in args):
            return "git reset --hard descarta trabalho sem volta"
        if sub == "checkout" and checkout_discards(args):
            return "git checkout que descarta arquivos não tem volta"
        if sub == "stash" and args and args[0] in {"drop", "clear"}:
            return "git stash drop/clear descarta trabalho sem volta"
        if sub == "push" and push_is_forced(args):
            return "push forçado não tem volta"
        return None

    if tokens[0] == "gh":
        rest = tokens[1:]
        if len(rest) >= 2 and rest[0] == "pr" and rest[1] == "merge":
            return "mesclar PR não tem volta"
        if rest and rest[0] == "api" and any("pulls/" in token and token.rstrip("/").endswith("merge") for token in rest[1:]):
            return "mesclar PR não tem volta"
    return None


def command_reason(command: str) -> str | None:
    try:
        parts = segments(tokens_of(command))
    except ValueError:
        return None
    for part in parts:
        reason = irreversible(part)
        if reason:
            return reason
        # bash -c '...' / sh -c '...': o efeito está no argumento.
        stripped = strip_prefix(part)
        if len(stripped) >= 3 and stripped[0] in {"bash", "sh", "zsh"} and stripped[1] == "-c":
            nested = command_reason(stripped[2])
            if nested:
                return nested
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        deny("Hook não leu o comando; recusa por segurança")
        return 0
    command = ""
    if isinstance(payload, dict):
        command = str((payload.get("tool_input") or {}).get("command") or "")
    reason = command_reason(command) if command else None
    if reason:
        deny(reason)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
