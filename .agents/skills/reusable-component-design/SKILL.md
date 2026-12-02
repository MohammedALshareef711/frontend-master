---
name: reusable-component-design
description: "Generalize only proven component patterns. Activate when this capability is required by the current frontend task."
---
# Reusable Component Design

## Scope and activation
Generalize only proven component patterns. Use only when this task calls for reusable component design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Compare repeated use cases.
2. extract common contract.
3. preserve semantic HTML.
4. supply examples and variants.

## Acceptance and test
- Two real consumers work without special-case flags.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://storybook.js.org/docs
