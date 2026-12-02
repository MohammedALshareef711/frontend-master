---
name: lighthouse-audit
description: "Measure lab quality reproducibly. Activate when this capability is required by the current frontend task."
---
# Lighthouse Audit

## Scope and activation
Measure lab quality reproducibly. Use only when this task calls for lighthouse audit. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Run on production build.
2. fix viewport and throttling.
3. save reports.
4. compare median runs.

## Acceptance and test
- Scores reported with environment; no fabricated field metrics.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.chrome.com/docs/lighthouse/
