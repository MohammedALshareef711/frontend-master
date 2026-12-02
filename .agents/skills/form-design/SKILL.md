---
name: form-design
description: "Build accessible forms and validation. Activate when this capability is required by the current frontend task."
---
# Form Design

## Scope and activation
Build accessible forms and validation. Use only when this task calls for form design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Use explicit labels and autocomplete.
2. validate on submit or blur.
3. preserve values.
4. show inline errors and focus summary.

## Acceptance and test
- Keyboard-only submit works; invalid inputs described; entered data retained.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/tutorials/forms/
