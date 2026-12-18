#!/usr/bin/env python3
"""Stage chosen hunks of one file, without the interactive `git add -p`.

Usage:
  stage_hunks.py list  FILE           print the file's unstaged hunks, numbered from 1
  stage_hunks.py stage FILE N [N...]  stage only those hunks

Numbers refer to the latest `list` output. After staging, the remaining
hunks are renumbered, so run `list` again before the next `stage`.
Untracked files are marked intent-to-add first so their lines can be split too.
Run from anywhere inside the repository.
"""
import subprocess
import sys


def git(*args, stdin=None):
    return subprocess.run(["git", *args], input=stdin, capture_output=True, text=True)


def ensure_tracked(path):
    if git("ls-files", "--error-unmatch", "--", path).returncode != 0:
        r = git("add", "--intent-to-add", "--", path)
        if r.returncode != 0:
            sys.exit(r.stderr.strip() or f"cannot track {path}")


def split(path):
    out = git("diff", "-U0", "--no-color", "--no-ext-diff", "--", path).stdout
    if not out:
        return "", []
    if "\nBinary files " in out or out.startswith("Binary files "):
        sys.exit(f"{path} is binary: stage the whole file with git add")
    lines = out.splitlines(keepends=True)
    first = next((i for i, l in enumerate(lines) if l.startswith("@@")), None)
    if first is None:
        return "".join(lines), []  # mode change only
    header, hunks = "".join(lines[:first]), []
    for line in lines[first:]:
        if line.startswith("@@"):
            hunks.append([line])
        else:
            hunks[-1].append(line)
    return header, ["".join(h) for h in hunks]


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("list", "stage"):
        sys.exit(__doc__)
    cmd, path, picks = sys.argv[1], sys.argv[2], sys.argv[3:]
    ensure_tracked(path)
    header, hunks = split(path)
    if not hunks:
        print(f"no unstaged hunks in {path}")
        return
    if cmd == "list":
        for n, h in enumerate(hunks, 1):
            print(f"--- hunk {n} ---")
            print(h, end="" if h.endswith("\n") else "\n")
        return
    try:
        chosen = sorted({int(p) for p in picks})
    except ValueError:
        sys.exit("hunk numbers must be integers")
    if not chosen or chosen[0] < 1 or chosen[-1] > len(hunks):
        sys.exit(f"pick hunks between 1 and {len(hunks)}")
    patch = header + "".join(hunks[n - 1] for n in chosen)
    r = git("apply", "--cached", "--unidiff-zero", "-", stdin=patch)
    if r.returncode != 0:
        sys.exit("git apply failed:\n" + r.stderr)
    print(f"staged hunk(s) {', '.join(map(str, chosen))} of {path}")


if __name__ == "__main__":
    main()
