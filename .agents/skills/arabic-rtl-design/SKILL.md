---
name: arabic-rtl-design
description: "Design native Arabic right-to-left interfaces. Activate when this capability is required by the current frontend task."
---
# Arabic Rtl Design

## Scope and activation
Design native Arabic right-to-left interfaces. Use only when this task calls for arabic rtl design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Set lang and dir.
2. use logical spacing and borders.
3. mirror directional icons only.
4. test mixed text and tables.

## Acceptance and test
- RTL reading order correct; no overflow with Arabic content.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/International/questions/qa-html-dir
