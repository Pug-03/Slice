#!/usr/bin/env python3
"""Optional Claude Code UserPromptSubmit hook for Slice.

Appends each prompt you send, while working inside a git repository, to
<git-dir>/slice/prompts.jsonl. The log lives inside .git, so it is never
committed or pushed. Slice reads it to rebuild your list of requests even
after a long conversation was compacted.

Prints nothing and always exits 0, so it can never block or alter a prompt.
"""
import json
import os
import subprocess
import sys
import time


def main():
    try:
        data = json.load(sys.stdin)
        prompt = data.get("prompt") or ""
        cwd = data.get("cwd") or os.getcwd()
        if not prompt.strip():
            return
        r = subprocess.run(["git", "-C", cwd, "rev-parse", "--absolute-git-dir"],
                           capture_output=True, text=True, timeout=5)
        if r.returncode != 0:
            return
        folder = os.path.join(r.stdout.strip(), "slice")
        os.makedirs(folder, exist_ok=True)
        entry = {"ts": int(time.time()), "session": data.get("session_id"), "prompt": prompt}
        with open(os.path.join(folder, "prompts.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
