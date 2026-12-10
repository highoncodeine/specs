# Bootstrap and next implementation task

Start with M01-01 in [the 0.1 backlog](MILESTONE_0_1.md), with the verified full Xcode installation. Repository initialization does not authorize full app implementation. Review the files and use the prompt below. This pack is not an Xcode project yet. Do not create the full app in one task.

```
Read AGENTS.md, docs/PRODUCT.md, REQUIREMENTS.md, ARCHITECTURE.md,
DESIGN_SYSTEM.md, ROADMAP.md, BOOTSTRAP.md and feature 001.
Audit repository hygiene and propose the smallest macOS foundation plan.
Implement only the native shell and shared core scaffolding for milestone 0.1:
create App/macOS/specs.xcodeproj with shared scheme specs, a local SpecsCore
Swift package, and test targets. Use native SwiftUI sidebar, library content
and Settings scene; no mock AI or placeholder product features. Implement
persistent folder CRUD only if the storage decision is approved; otherwise
stop at a tested storage spike. Verify local build and tests, then activate
macOS CI template if compatible. Do not activate release workflow, commit,
push, or create a remote unless explicitly authorized. Report actual results,
risks, changed files, next task and a Conventional Commit title.
```

Planned source layout (created by Codex as needed): `App/macOS/`, `Packages/SpecsCore/Sources/SpecsCore/`, `Packages/SpecsCore/Tests/`, `Tests/Fixtures/`, app UI test target. Keep Swift files organized by feature or service; no empty scaffolding. Record bundle identifier, deployment target, exact Xcode version and scheme once created. Validate shared scheme tracked, no user state, reproducible package resolution. Run on real Mac before trusting CI.

## Verified development toolchain

Initialization verified Xcode 27.2 (27B52), Swift 6.4.2 and macOS SDK 27.2. The active developer directory is `/Applications/Xcode.app/Contents/Developer`; first-launch checks and a temporary Swift/Foundation compile/run passed. The deployment target remains macOS 15+ Apple Silicon, to be validated in M01-01. No app project, scheme or native application test exists yet; do not confuse the toolchain smoke test with an application build. Select and validate a compatible hosted Xcode version before activating macOS CI in M01-08.
