---
name: browser-compatibility
description: "Handle browser support explicitly. Activate when this capability is required by the current frontend task."
---
# Browser Compatibility

## Scope and activation
Handle browser support explicitly. Use only when this task calls for browser compatibility. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define target browser matrix.
2. check feature support.
3. use progressive enhancement.
4. run tests on engines.

## Acceptance and test
- Core functionality works in declared matrix; limitations documented.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/CSS
