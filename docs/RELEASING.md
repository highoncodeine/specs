# Release procedure

No application or distributable exists. The inactive release template is a design aid, not an approved publishing path. Releases begin with 0.5 distribution work; no tag or installer is created during bootstrap.

1. Use a focused PR from an issue, map requirements and acceptance evidence, update changelog and document schema migrations. Require checks and resolve review conversations. A solo maintainer uses zero required approvals; add a reviewer requirement when collaborators join.
2. Before release, run the full deterministic suite, migration/backup/restore failure cases, export/citation validation, accessibility and supported-OS smoke checks. Record actual hardware, toolchain and limitations. Never substitute mock output for product evidence.
3. Audit dependencies/licenses and tracked files; use synthetic fixtures. Confirm release version, bundle identifier, signing/distribution ownership and license. Credentials stay in Keychain locally and protected environment secrets in CI.
4. Implement and review signing, hardened runtime/sandbox entitlements, notarization, stapling and verification before activating automation. The workflow must run from trusted main, accept only a tested tag on main, and separate read-only validation from privileged publication. Never run an unreviewed build script with signing credentials.
5. Explicit owner authorization is required for tagging/publishing. Build from the reviewed commit, verify artifact signature and notarization, test installation on a clean supported Mac, then create a draft release with checksums, release notes and migration instructions. Publish only after artifact review. Do not rewrite a released tag; fix with a new version.
6. If a release is defective, document impact and recovery, pause distribution when needed and ship a forward fix. Preserve user originals and migrations; do not instruct users to delete databases as recovery.

CI dependency updates are reviewed like source changes. GitHub Actions use immutable commit pins and least permissions. Live model evaluation remains manual, synthetic, explicitly authorized and cost-bounded.
