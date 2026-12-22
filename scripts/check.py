#!/usr/bin/env python3
"""check.py — o que precisa passar antes de um PR: gate anti-slop e suíte inteira.

Roda a suíte em processos paralelos, mostra só o que falhou e sai com 1 se algo falhar.
O CI roda as mesmas duas verificações, em série."""
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"


def test_ids(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from test_ids(item)
        else:
            yield item.id()


def main():
    failed = []
    gate = subprocess.run([sys.executable, "scripts/slop_gate.py"], cwd=ROOT, capture_output=True, text=True)
    if gate.returncode:
        print(gate.stdout + gate.stderr)
        failed.append("gate anti-slop")

    loader = unittest.TestLoader()
    ids = list(test_ids(loader.discover(str(TESTS), top_level_dir=str(TESTS))))
    if loader.errors or not ids:
        print("\n".join(loader.errors) or "nenhum teste encontrado")
        failed.append("carregar a suíte")
        ids = []
    workers = max(1, min(8, os.cpu_count() or 1, len(ids)))
    # Um a cada N: os testes lentos vizinhos caem em processos diferentes.
    runs = [subprocess.Popen([sys.executable, "-m", "unittest", *ids[index::workers]], cwd=TESTS, text=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
            for index in range(workers if ids else 0)]
    for run in runs:
        log = run.communicate()[1]
        if run.returncode:
            print(log[log.find("=" * 70):] if "=" * 70 in log else log)
            names = [line for line in log.splitlines() if line.startswith(("FAIL:", "ERROR:"))]
            failed += names or [f"processo de teste saiu com {run.returncode}"]

    print(f"{len(ids)} testes em {len(runs)} processos.")
    print("Falhou:\n  " + "\n  ".join(failed) if failed else "Tudo passou.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
