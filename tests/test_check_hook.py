import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@unittest.skipUnless(shutil.which("bash"), "o hook é um script bash")
class StopHookTest(unittest.TestCase):
    """O hook num repositório descartável, com um check.py falso: o verdadeiro rodaria esta suíte."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        (self.repo / "scripts").mkdir()
        (self.repo / "scripts/check.py").write_text(
            "import pathlib, sys\n"
            "log = pathlib.Path('.git/rodadas'); log.write_text((log.read_text() if log.exists() else '') + 'x')\n"
            "print('FAIL: exemplo'); sys.exit(1 if 'quebrado' in pathlib.Path('a.txt').read_text() else 0)\n")
        (self.repo / "a.txt").write_text("base\n")
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "base")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True, text=True).stdout

    def stop(self, remote="true"):
        env = {**os.environ, "CLAUDE_PROJECT_DIR": str(self.repo), "CLAUDE_CODE_REMOTE": remote}
        return subprocess.run(["bash", str(ROOT / ".claude/hooks/on-stop.sh")], cwd=self.repo, env=env,
                              capture_output=True, text=True, stdin=subprocess.DEVNULL)

    def rounds(self):
        log = self.repo / ".git/rodadas"
        return len(log.read_text()) if log.exists() else 0

    def test_runs_only_in_the_cloud_and_only_when_the_content_changed(self):
        self.assertEqual((self.stop().returncode, self.rounds()), (0, 0))
        (self.repo / "a.txt").write_text("quebrado\n")
        self.assertEqual((self.stop(remote="").returncode, self.rounds()), (0, 0))
        (self.repo / "a.txt").write_text("outro\n")
        self.assertEqual((self.stop().returncode, self.rounds()), (0, 1))
        status = self.git("status", "--porcelain")
        self.git("add", "-A")
        self.assertEqual((self.stop().returncode, self.rounds()), (0, 1), "stage não muda o conteúdo")
        self.assertEqual(status, " M a.txt\n", "o hook não pode mexer no index de quem trabalha")

    def test_failure_goes_back_to_claude_and_never_holds_the_session_forever(self):
        (self.repo / "a.txt").write_text("quebrado 0\n")
        first = self.stop()
        self.assertEqual(first.returncode, 2)
        self.assertIn("FAIL: exemplo", first.stderr)
        self.assertTrue(first.stdout.strip())
        same = self.stop()
        self.assertEqual((same.returncode, self.rounds()), (0, 1))
        self.assertIn("nada mudou", json.loads(same.stdout)["systemMessage"])
        codes = []
        for attempt in (1, 2, 3):
            (self.repo / "a.txt").write_text(f"quebrado {attempt}\n")
            last = self.stop()
            codes.append(last.returncode)
        self.assertEqual(codes, [2, 2, 0])
        self.assertIn("três correções", json.loads(last.stdout)["systemMessage"])

    def test_an_interrupted_check_is_not_taken_as_done(self):
        check = self.repo / "scripts/check.py"
        original = check.read_text()
        check.write_text("import os, signal\nos.kill(os.getppid(), signal.SIGKILL)\n")
        self.assertNotIn(self.stop().returncode, (0, 2))
        self.assertFalse((self.repo / ".git/on-stop/tree").exists())
        check.write_text(original)
        (self.repo / "a.txt").write_text("outro\n")
        self.assertEqual((self.stop().returncode, self.rounds()), (0, 1))

    def test_content_git_cannot_measure_is_checked_and_still_lets_go(self):
        nested = self.repo / "aninhado"
        nested.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=nested, check=True)
        (self.repo / "a.txt").write_text("quebrado\n")
        self.assertEqual([self.stop().returncode for _ in range(4)], [2, 2, 2, 0])
        self.assertEqual(self.rounds(), 4)

    def test_giving_up_does_not_erase_the_failure(self):
        for attempt in range(4):
            (self.repo / "a.txt").write_text(f"quebrado {attempt}\n")
            self.stop()
        again = self.stop()
        self.assertEqual((again.returncode, self.rounds()), (0, 4))
        self.assertIn("ainda falha", json.loads(again.stdout)["systemMessage"])

    def test_the_project_settings_point_at_the_hook(self):
        settings = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        hook = settings["hooks"]["Stop"][0]["hooks"][0]
        self.assertTrue(Path(hook["args"][0].replace("${CLAUDE_PROJECT_DIR}", str(ROOT))).is_file())
        deny = settings["hooks"]["PreToolUse"][0]["hooks"][0]
        self.assertTrue(Path(deny["args"][0].replace("${CLAUDE_PROJECT_DIR}", str(ROOT))).is_file())


class IrreversibleHookTest(unittest.TestCase):
    """O bloqueio segue o efeito. A lista Bash() da semana passada deixava passar outra grafia."""

    HOOK = ROOT / ".claude/hooks/deny-irreversible.py"

    def decide(self, command):
        payload = json.dumps({"tool_input": {"command": command}})
        result = subprocess.run(
            ["python3", str(self.HOOK)], input=payload, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        if not result.stdout.strip():
            return None
        body = json.loads(result.stdout)
        return body["hookSpecificOutput"]["permissionDecision"]

    def test_spellings_the_glob_list_missed_are_denied(self):
        blocked = [
            "git -C . clean -fd",
            "git -C . restore .",
            "git -C . checkout -- .",
            "git -C . stash drop",
            "git -C . stash clear",
            "git --git-dir=.git push --force origin main",
            "git push --force-with-lease origin main",
            "git push origin +main",
            "git checkout HEAD -- .",
            "git stash drop",
            "git stash clear",
            "cd /tmp && git clean -fd",
            "bash -c 'git -C . clean -fd'",
            "gh pr merge 11",
        ]
        for command in blocked:
            self.assertEqual(self.decide(command), "deny", command)

    def test_reversible_commands_pass(self):
        allowed = [
            "git status",
            "git push origin main",
            "git checkout main",
            "git stash",
            "git stash pop",
            "git reset HEAD",
            "gh pr view 11",
        ]
        for command in allowed:
            self.assertIsNone(self.decide(command), command)


if __name__ == "__main__":
    unittest.main()
