# Block editor

Requirements: FR-008 FR-009 FR-013 NFR-004 NFR-005

## Scope
Prototype TextKit; text, headings, list, callout, table, code, divider, reference. Defer advanced equation/image authoring.

## Acceptance criteria
- Insert via slash menu.
- reorder/delete/convert.
- undo/redo.
- text selection and keyboard navigation.
- autosave/reopen.
- regenerate preview does not overwrite edits without confirmation.
- long document typing measured.
- VoiceOver labels present.

## Verification
Add unit/integration tests for logic and failure paths, and manual native UI checks where applicable. Use synthetic fixtures only. Record limitations in PR.
