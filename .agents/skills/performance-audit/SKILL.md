---
name: performance-audit
description: "Investigate performance regression. Activate when this capability is required by the current frontend task."
---
# Performance Audit

## Scope and activation
Investigate performance regression. Use only when this task calls for performance audit. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Capture network and CPU traces.
2. measure LCP/CLS.
3. inspect long tasks.
4. prioritize fixes by impact.

## Acceptance and test
- Reproducible trace and baseline; INP field vs lab clearly labeled.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/vitals/
