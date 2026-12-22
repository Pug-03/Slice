# Changelog

All notable changes to Slice. Versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-22

### Added
- Personal AI notes (`CLAUDE.local.md` in any folder, `.claude/settings.local.json`, `*.local.md`) are never staged and are listed under "Leaving out". Slice offers to hide them through the local `info/exclude` file, touches `.gitignore` only if you agree, and asks before doing anything with one git already tracks.
- Tests that run the exclude patterns and the tracked-file check from `SKILL.md` against a real repo.

## [1.0.2] - 2026-12-20

### Fixed
- Prompt log is safe with several sessions in one repo: Slice finds its own session from the newest log entry, reads only that session's prompts, and lists changes no request in the session explains under "Leaving out" instead of committing them. Tested with two Claude Code sessions in one repo: the other session's `about.html` was left out.
- The run marker is now written per session (`slice/last-run-<session>`) and before pushing, so it is no longer skipped.

### Tested
- Every-request mode in a real Claude Code session: three requests, including a one-line "make it blue" tweak, became three commits and were pushed.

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
