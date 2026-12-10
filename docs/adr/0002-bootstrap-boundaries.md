# ADR 0002 — Initialization boundary and engineering gates

Status: accepted for repository initialization. Date: 2026-12-10.

Context: the owner authorized environment/repository/GitHub preparation, but explicitly excluded full application implementation. ADR 0001 mixed confirmed product choices with technical hypotheses.

Decision: retain the native Swift 6/SwiftUI modular-monolith direction, one local shared-core package, platform adapters, local managed originals, explicit cloud consent and no backend. The initial compatibility target remains macOS 15+ Apple Silicon, subject to a real Xcode build in M01-01. Do not claim lower-OS runtime testing from a successful current-host build.

Storage implementation, TextKit integration details and bounded Open XML parser selection remain evidence-gated by M01-02/06/07. SQLite/GRDB is a candidate, not an installed dependency or final schema. Separate ADRs record spike results before dependent implementation. No invented modules, Xcode project, fixtures, app code, or release artifacts are created in 0.0.

Repository validation uses Python's standard library and Git. No package manager is needed for the bootstrap checks. GitHub repository checks and a permission-free, checkout-free PR-title workflow on pull_request events are active; application and release templates stay inactive. The title is passed as data through an environment variable, never interpolated into shell code.

Consequences: the repository can be reviewed and published before a working app exists. Milestone 0.0 is not complete until owner license review and remote checks/settings are verified. Milestone 0.1 has an explicit dependency-ordered backlog; the first user-value vertical slice spans 0.1 and 0.2. This ADR does not change product scope, grant license approval or mark technical spikes complete.
