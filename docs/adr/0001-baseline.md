# ADR 0001 — Platform and architecture baseline

Status: proposed technical decisions; product choices confirmed. Date: 2026-12-10.

Context: macOS-first, later iOS, fully local, block editor, optional models and clean native UX. Alternatives: web app, Tauri, native Swift; SwiftData vs SQLite/GRDB; custom editor vs TextKit.

Decision proposal: SwiftUI/AppKit with shared Swift core; SQLite/GRDB subject to spike; macOS 15+ Apple Silicon, build on Xcode 26-compatible toolchain; optional on-device API runtime gated; native TextKit spike before editor commitment. MIT proposed for open-source core; holder and license need owner confirmation before public push. Avoid backend and plugin framework. Consequences: stronger native integration, platform-specific UI work, parser/editor complexity, signing cost and migration responsibility. Record separate ADR if spike changes baseline.
