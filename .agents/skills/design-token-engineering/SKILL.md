---
name: design-token-engineering
description: "Implement portable design tokens. Activate when this capability is required by the current frontend task."
---
# Design Token Engineering

## Scope and activation
Implement portable design tokens. Use only when this task calls for design token engineering. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define typed semantic token schema.
2. resolve aliases.
3. generate CSS and TS.
4. check themes and references.

## Acceptance and test
- No unresolved alias or hardcoded color in tokenized component.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.designtokens.org/
