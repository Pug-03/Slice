"""Tests for Slice's helper scripts. Run: python3 -m unittest discover tests"""
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGE = os.path.join(ROOT, "scripts", "stage_hunks.py")
HOOK = os.path.join(ROOT, "hooks", "log_prompt.py")
SKILL = os.path.join(ROOT, "SKILL.md")


def run(cwd, *args, stdin=None):
    return subprocess.run(list(args), cwd=cwd, input=stdin, capture_output=True, text=True)


class Repo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = self.tmp.name
        for cmd in (["git", "init", "-q", "-b", "main"],
                    ["git", "config", "user.email", "t@example.com"],
                    ["git", "config", "user.name", "t"],
                    ["git", "config", "commit.gpgsign", "false"]):
            run(self.path, *cmd)

    def write(self, name, text):
        with open(os.path.join(self.path, name), "w") as f:
            f.write(text)

    def git(self, *args):
        return run(self.path, "git", *args)

    def commit_all(self, msg="init"):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)

    def stage(self, *args):
        return run(self.path, sys.executable, STAGE, *args)

    def cached(self):
        return self.git("diff", "--cached").stdout

    def close(self):
        self.tmp.cleanup()


class StageHunks(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.r.write("f.txt", "".join(f"{i}\n" for i in range(1, 31)))
        self.r.commit_all()
        lines = [f"{i}" for i in range(1, 31)]
        lines[1] = "TWO"
        lines.insert(15, "NEW")
        del lines[29]
        self.r.write("f.txt", "\n".join(lines) + "\n")

    def tearDown(self):
        self.r.close()

    def test_list_numbers_hunks(self):
        out = self.r.stage("list", "f.txt").stdout
        self.assertEqual(out.count("--- hunk "), 3)

    def test_stage_non_adjacent_hunks_only(self):
        res = self.r.stage("stage", "f.txt", "1", "3")
        self.assertEqual(res.returncode, 0, res.stderr)
        cached = self.r.cached()
        self.assertIn("+TWO", cached)
        self.assertIn("-29", cached)
        self.assertNotIn("+NEW", cached)
        left = self.r.git("diff").stdout
        self.assertIn("+NEW", left)
        self.assertNotIn("+TWO", left)

    def test_two_commits_rebuild_the_file(self):
        self.r.stage("stage", "f.txt", "1")
        self.r.git("commit", "-q", "-m", "a")
        self.assertEqual(self.r.stage("list", "f.txt").stdout.count("--- hunk "), 2)
        self.r.stage("stage", "f.txt", "1", "2")
        self.r.git("commit", "-q", "-m", "b")
        self.assertEqual(self.r.git("status", "--porcelain").stdout, "")

    def test_out_of_range_is_refused(self):
        res = self.r.stage("stage", "f.txt", "9")
        self.assertNotEqual(res.returncode, 0)
        self.assertEqual(self.r.cached(), "")

    def test_non_integer_is_refused(self):
        self.assertNotEqual(self.r.stage("stage", "f.txt", "x").returncode, 0)


class StageLines(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.r.write("seed", "x\n")
        self.r.commit_all()
        self.r.write("new.py", "def a():\n    return 1\n\n\ndef b():\n    return 2\n")

    def tearDown(self):
        self.r.close()

    def test_stage_part_of_new_file(self):
        res = self.r.stage("lines", "new.py", "1-2")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(self.r.git("show", ":new.py").stdout, "def a():\n    return 1\n")
        self.r.git("commit", "-q", "-m", "a")
        self.assertIn("+def b():", self.r.git("diff", "new.py").stdout)

    def test_refuses_tracked_file(self):
        self.assertNotEqual(self.r.stage("lines", "seed", "1").returncode, 0)

    def test_refuses_missing_file(self):
        res = self.r.stage("lines", "nope.py", "1")
        self.assertNotEqual(res.returncode, 0)
        self.assertNotIn("Traceback", res.stderr)

    def test_refuses_bad_range(self):
        self.assertNotEqual(self.r.stage("lines", "new.py", "5-99").returncode, 0)


class PromptHook(unittest.TestCase):
    def setUp(self):
        self.r = Repo()

    def tearDown(self):
        self.r.close()

    def hook(self, payload):
        return run(self.r.path, sys.executable, HOOK, stdin=payload)

    def test_logs_prompt_inside_git_dir(self):
        res = self.hook(json.dumps({"prompt": "add dark mode", "cwd": self.r.path, "session_id": "s"}))
        self.assertEqual((res.returncode, res.stdout), (0, ""))
        log = os.path.join(self.r.path, ".git", "slice", "prompts.jsonl")
        with open(log) as f:
            entry = json.loads(f.readline())
        self.assertEqual(entry["prompt"], "add dark mode")
        self.assertEqual(self.r.git("status", "--porcelain").stdout, "")

    def test_silent_on_bad_input(self):
        for payload in ("not json", "{}", json.dumps({"prompt": "x", "cwd": "/"})):
            res = self.hook(payload)
            self.assertEqual((res.returncode, res.stdout), (0, ""))


class PersonalNotes(unittest.TestCase):
    """Runs the exclude patterns and the tracked-file check exactly as SKILL.md gives them."""
    PERSONAL = ["CLAUDE.local.md", "a/b/CLAUDE.local.md", "a/todo.local.md",
                ".claude/settings.local.json", "a/.claude/settings.local.json"]
    SHARED = ["CLAUDE.md", "a/local.md", ".claude/settings.json", "settings.local.json"]

    def setUp(self):
        with open(SKILL) as f:
            self.rule = next((l for l in f if l.startswith("- **Personal AI notes**")), "")
        self.assertTrue(self.rule, "SKILL.md has no personal notes rule")
        self.r = Repo()
        self.r.git("config", "core.excludesFile", os.devnull)
        for name in self.PERSONAL + self.SHARED:
            os.makedirs(os.path.dirname(os.path.join(self.r.path, name)), exist_ok=True)
            self.r.write(name, "x\n")

    def tearDown(self):
        self.r.close()

    def test_exclude_patterns_hide_only_personal_files(self):
        patterns = re.search(r"add `([^`]+)` and `([^`]+)`", self.rule).groups()
        common = self.r.git("rev-parse", "--git-common-dir").stdout.strip()
        info = os.path.join(self.r.path, common, "info")
        os.makedirs(info, exist_ok=True)
        with open(os.path.join(info, "exclude"), "a") as f:
            f.write("\n" + "\n".join(patterns) + "\n")
        seen = self.r.git("ls-files", "--others", "--exclude-standard").stdout.split()
        self.assertEqual(sorted(seen), sorted(self.SHARED))

    def test_tracked_check_finds_only_personal_files(self):
        command = shlex.split(re.search(r"`(git ls-files -- [^`]+)`", self.rule).group(1))
        self.assertEqual(run(self.r.path, *command).stdout, "")
        self.r.commit_all()
        found = run(self.r.path, *command).stdout.split()
        self.assertEqual(sorted(found), sorted(self.PERSONAL))


if __name__ == "__main__":
    unittest.main()
