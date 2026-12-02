---
name: production-readiness
description: "Gate release on evidence. Activate when this capability is required by the current frontend task."
---
# Production Readiness

## Scope and activation
Gate release on evidence. Use only when this task calls for production readiness. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Check build, tests, configuration, telemetry and rollback.
2. audit errors and accessibility.
3. review risks.

## Acceptance and test
- No unreported critical failures; release and rollback documented.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/learn/performance/
