# AGENTS.md

Ultralytics YOLO tutorial notebooks for Colab, Kaggle, and SageMaker Studio Lab.

## Core Principles (CRITICAL)

**Less is more. The simplest solution is the best solution.** The action hierarchy for every change: **Delete > Replace > Add**.

1. **Solve at the owner**: Put behavior in the code path that owns or observes it. For fixes, never guard a symptom with a staleness check, initialization flag, skip-first-call branch, or `try/except` around broken logic; relocate the trigger and delete the wrong path. For features, extend the existing owner rather than creating a parallel abstraction.
2. **Search and reuse first**: Search the whole repository before creating a feature, component, helper, workflow, or utility. Reuse or adapt what exists, consolidate in-scope duplication in the shared owner, and delete duplicate paths. Three similar lines beat a helper nobody else calls.
3. **Delete and modify existing code before creating new code**: Bugfixes are net-negative by default unless deletion and relocation are demonstrably impossible. A new file must first prove it cannot fit cleanly in an existing owner.
4. **Keep scope minimal**: Implement only the simplest complete solution. Avoid impossible-state handling, speculative flags, compatibility shims, policy scaffolding, and unrelated cleanup. Tests are out of scope by default — rely on existing coverage and focused validation; only an uncovered, high-risk regression path justifies minimal new test code.
5. **Ship zero-regression, production-ready changes**: Understand what you remove instead of retaining broken code as insurance. Remove unused imports, functions, types, files, and comments; run relevant cleanup checks; and thoroughly debug and validate the changed owner. Do not break existing features or workflows unless the PR intentionally removes them with evidence.

**Review gate:** for every addition, the reviewer decides whether deleting or changing existing code would have fixed the problem instead — if it would, that is a blocking finding. A missing or thin PR description is never itself a finding.

NEVER push to `main`. NEVER force push. Always start work in a new git worktree (`git worktree add`) on a feature branch and open a PR — never edit the primary checkout directly, it may hold in-flight work.

## PR Workflow

After opening a PR:

1. Wait for the automated PR review and auto-format commit from Ultralytics Actions (`format.yml`), then pull and address every finding.
2. Review the full diff in-session against the Core Principles, performance, and the review gate above, then batch the fixes into one commit and push. After each round of bot or human commits, pull and resume the same reviewer on `<last-reviewed-sha>..HEAD` plus anything that delta could have invalidated. Repeat until the local head matches the live head.
3. Hand off or merge only on a clean final pass: one cold full-diff review returning LGTM with no findings, on a head that is still live at merge time.
4. Never fight other commits: Ultralytics Actions pushes auto-format and header commits, and multiple users may work on the same PR. `git pull --rebase` before pushing; never reset or revert commits you did not author.
5. After the PR merges, clean up: remove local worktrees and branches for it, then `git checkout main && git pull`.

## Commands

```bash
uv venv && uv pip install ultralytics pytest "shapely>=2.0.0"           # as CI installs
pytest -m "not slow" tests/test_notebooks.py --maxfail=1 -p no:warnings # PR CI job
pytest -m "slow" tests/test_notebooks.py --maxfail=1 -p no:warnings     # SAM tests, daily scheduled CI only
pytest tests/test_notebooks.py::test_export_val_results                 # one test
uv run --no-project --with pyyaml python docs/update-readme-table.py    # regenerate README tables (repo root)
```

- CI (`.github/workflows/ci.yml`): `ubuntu-latest`, Python 3.14 only, no matrix or coverage. Formatting (Ruff, Prettier, codespell, Lychee) runs only via the Ultralytics Actions bot (`format.yml`); there is no local lint config.

## Where to look

- Notebooks → `notebooks/*.ipynb` (content only: no package, build, or release; merging to `main` publishes).
- README catalog tables → `docs/notebooks-data.yml` + `docs/update-readme-table.py`, which rewrite the `TABLE_START`/`TABLE_END` blocks in `README.md` and `README.zh-CN.md`.
- Tests → `tests/test_notebooks.py`: calls the `ultralytics` API directly (Solutions, val export, SAM); it never executes the `.ipynb` files.

## Conventions

- Never hand-edit the README tables: edit the YAML and regenerate. `.github/workflows/table.yml` regenerates and commits both tables on any push touching the YAML or script.
- Notebooks install with `%pip install -U ultralytics ...` (active kernel, not `!pip`) and read API keys from env or `getpass`, never hardcoded.
- The eight `how-to-train-*` notebooks carry the same "Export formats" table; keep it identical across all eight and in line with `ultralytics` export formats.

## Pitfalls

- `notebooks/how-to-use-ultralytics-yolo-with-sahi.ipynb` is an intentional deprecation stub pointing to the High Resolution Tiling notebook, so it is deliberately absent from the YAML and README tables.
- All tests hit the network (weights, `coco8`, demo videos from this repo's `v0.0.0` release, which exists only to host assets); downloaded `*.pt` land in the repo root and are gitignored.
