---
name: ui-quality-audit
description: "Review interface against task and visual system. Activate when this capability is required by the current frontend task."
---
# Ui Quality Audit

## Scope and activation
Review interface against task and visual system. Use only when this task calls for ui quality audit. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inspect rendered screens.
2. check hierarchy, states and contrast.
3. test key flows.
4. prioritize issues.

## Acceptance and test
- Evidence and severity for findings; unresolved issues listed.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/ten-usability-heuristics/
