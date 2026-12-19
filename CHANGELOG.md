# Changelog

All notable changes to Slice. Versions follow [Semantic Versioning](https://semver.org/).

## [1.0.1] - 2026-12-19

### Changed
- Reads `git diff --stat` first and opens diffs one file at a time, only where needed. Lockfiles, generated, minified, vendored and binary files are never read in full. In a test with a 20,005-line `package-lock.json`, Slice ran one `git diff --stat` and never opened the lockfile, then still grouped it with the request that added the dependency.

## [1.0.0] - 2026-12-19

First stable release.

### Added
- One commit per request: Slice reads the conversation, maps each changed file or hunk to the request that caused it, shows a compact plan and waits for one approval.
- Every-request mode: say "every request" (or "แยกทุกคำสั่ง") to give each request its own commit with no merging.
- `scripts/stage_hunks.py`: stages chosen hunks of a file, or chosen lines of a brand-new file, without the interactive `git add -p`.
- Undo: say "undo" before pushing to reset to the starting point with your changes kept.
- Safe push: sets upstream when missing, rebases when the remote moved, stops on conflicts, warns before pushing to `main` in pull-request repos, never force pushes.
- Commit messages follow the repository's existing style, with Conventional Commits as the default.
- Secrets such as `.env` are never staged and are listed under "Leaving out".
- Optional Claude Code hook `hooks/log_prompt.py` that keeps your prompts in `.git/slice/` so the request history survives compaction.
- Works as a standard Agent Skill: tested in Claude Code and Codex.
- Tests and CI on Ubuntu and macOS.
