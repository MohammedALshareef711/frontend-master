---
name: animation-performance
description: "Measure animation runtime. Activate when this capability is required by the current frontend task."
---
# Animation Performance

## Scope and activation
Measure animation runtime. Use only when this task calls for animation performance. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Profile dropped frames.
2. avoid layout thrashing.
3. use compositor properties.
4. test slow devices.

## Acceptance and test
- Before/after traces recorded; no unnecessary will-change.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/articles/animations-guide
