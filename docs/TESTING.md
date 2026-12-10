# Testing strategy

- Unit: folder cycles, path safety, normalization, parser limits, stable source IDs, deterministic extraction, template assembly, scheduling, export quoting, migrations.
- Integration: temporary SQLite and managed directory, interrupted imports, duplicate handling, reference invalidation, backup/restore, provider mocks (timeouts, malformed schema, rate limits, cancellation, retry), no-network standard path.
- UI: launch, folder creation, import, generation, editor undo/redo, reopen, export and study; keyboard/VoiceOver and light/dark manual checks. Use synthetic data only.
- Golden fixtures: simple text PDF, digital PPTX/DOCX, repeated headers, ambiguous definitions, image-only slide, invalid ZIP, dense formulas; expected extract text and locator map. Build small fixtures legally; no copied private lecture files.
- CI: deterministic tests, no secrets or network-dependent inference. Run live models only manually with explicit authorization, synthetic inputs and spending limits. Validate quality rubric in AI_GENERATION.md. Record hardware, model version, context and timing.
- Performance targets from REQUIREMENTS.md; record p95 search and UI responsiveness on M2/16GB. Report actual tests, skipped tests and blockers in PR. Release gate includes cold launch, backup/restore, data migration, export verification, no secret leakage and signed/notarized artifact verification when distributed as trusted build.

Bootstrap checks: stage only reviewed files, run `python3 scripts/check_repo.py` and `python3 -m unittest discover -s scripts/tests -v`, then `git diff --cached --check`. When editing workflows, run `actionlint .github/workflows/*.yml .github/workflow-templates/*.yml`; when editing shell scripts, run ShellCheck. These local tools are development aids, not application dependencies. Confirm observed GitHub check runs after publication; local YAML validation does not prove hosted execution.
