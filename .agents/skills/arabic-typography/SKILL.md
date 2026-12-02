---
name: arabic-typography
description: "Choose readable Arabic typography. Activate when this capability is required by the current frontend task."
---
# Arabic Typography

## Scope and activation
Choose readable Arabic typography. Use only when this task calls for arabic typography. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Evaluate glyph coverage and shaping.
2. set line height.
3. avoid letter spacing.
4. test numbers and mixed scripts.

## Acceptance and test
- Diacritics and descenders not clipped; fallback supports Arabic.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://fonts.google.com/
