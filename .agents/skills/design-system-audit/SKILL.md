---
name: design-system-audit
description: "Detect divergence from shared design system. Activate when this capability is required by the current frontend task."
---
# Design System Audit

## Scope and activation
Detect divergence from shared design system. Use only when this task calls for design system audit. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inventory tokens and variants.
2. find hardcoded values.
3. compare accessible behavior.
4. propose migrations.

## Acceptance and test
- Exceptions have rationale; token mapping and owners recorded.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.designtokens.org/
