# Repository instructions

- State assumptions before acting; keep changes concise, focused, and verifiable.
- Treat `SKILL.md`, `references/`, `scripts/`, `paper_os/`, `engines/`, and `tests/` as product source.
- Add or update tests for behavior changes; run unit tests and `python3 -m py_compile scripts/*.py` before committing.
- Never commit `PROGRESS.md`, `BLOCKED.md`, API tokens, PDFs, ZIP archives, SQLite/Zotero databases, Obsidian vault content, or Python caches.
- Preserve current behavior unless the task explicitly changes it. Do not weaken, skip, or delete tests to get a green run.
- Main `README.md` is English; Chinese documentation belongs in `README.zh-CN.md`, linked from the English README.

## Monorepo structure (2026-12-11)

- `paper_os/` is the orchestrator package; `engines/paper-notes/paper_notes/` and
  `engines/paper-fetch/src/paper_fetch/` are the absorbed engines.
- `pyproject.toml` publishes three console scripts: `paper-os`, `paper-notes`,
  `paper-fetch`; editable installs must include the engine packages.
- Run the full suite from the repository root with
  `python3 -m pytest -q` (uses `--import-mode=importlib`).
- `engines/paper-notes/tests/fixtures/` intentionally remains untracked: it contains
  local regression metadata and a PDF fixture excluded by the engine `.gitignore`.
  Do not add these fixture files to git. If the fixture directory is missing, restore
  it from the backup `~/.hermes/backups/paper-merge-*/paper-suite-full.tgz`.
- The former standalone `paper-notes` and `paper-fetch` repositories are historical
  archives. New work belongs in this repository.
