---
name: frontend-performance
description: "Optimize measured bottlenecks. Activate when this capability is required by the current frontend task."
---
# Frontend Performance

## Scope and activation
Optimize measured bottlenecks. Use only when this task calls for frontend performance. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Measure baseline.
2. inspect waterfall and main thread.
3. reduce work and asset weight.
4. measure after.

## Acceptance and test
- Report lab conditions; distinguish real-user INP from proxies.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/vitals/
