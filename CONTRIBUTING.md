# Contributing

Start from a GitHub issue describing the requirement and acceptance criteria. Use short-lived branches such as `feat/library-folders`, `fix/pdf-extraction`, `docs/editor-spec`. Open a pull request into `main`; include test evidence and screenshots for UI changes. Prefer squash merge with a conventional PR title as the final commit. Delete merged branches.

## Commit convention

`type(optional-scope): imperative description`

Allowed types: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert. Use lowercase type and scope, no trailing period; keep subject at most 100 characters. `style` is formatting-only, not UI behavior. Breaking changes use `!` and a `BREAKING CHANGE:` footer explaining migration. Examples:

- `feat(reviewer): add configurable source coverage`
- `fix(storage): recover interrupted imports`
- `refactor(editor): isolate block selection`
- `test(generation): cover missing source references`
- `ci: validate pull request titles`
- `chore: initialize repository`

Run `git config core.hooksPath .githooks` to enable local subject checks. CI checks the PR title; squash merge must use that title. Hooks can be bypassed, so branch rules matter. See https://www.conventionalcommits.org/en/v1.0.0/.

After reviewing changes, stage intended files with Git, then run `python3 scripts/check_repo.py` and `python3 -m unittest discover -s scripts/tests -v` before PR. The checker audits tracked paths, common credential patterns, text hygiene, relative Markdown links and action pins; it is not a comprehensive secret scanner. Inspect the staged diff manually before every public push. Avoid personal email in public commits; use your GitHub noreply address. After the app exists also run `scripts/test-macos.sh`. Do not use copyrighted lecture materials as fixtures. Report vulnerabilities privately as described in SECURITY.md.

See [testing](docs/TESTING.md), [release procedure](docs/RELEASING.md) and [0.1 backlog](docs/MILESTONE_0_1.md). Cancellation/recovery tests apply to stateful operations; use deterministic fakes and temporary directories.
