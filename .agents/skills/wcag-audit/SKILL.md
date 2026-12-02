---
name: wcag-audit
description: "Evaluate against WCAG 2.2 AA. Activate when this capability is required by the current frontend task."
---
# Wcag Audit

## Scope and activation
Evaluate against WCAG 2.2 AA. Use only when this task calls for wcag audit. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inventory pages and criteria.
2. run automated checks.
3. manually test keyboard, zoom and screen reader.
4. document evidence.

## Acceptance and test
- Each criterion marked pass/fail/not tested; no blanket compliance claims.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/TR/WCAG22/
