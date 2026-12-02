---
name: component-testing
description: "Test component behavior in isolation. Activate when this capability is required by the current frontend task."
---
# Component Testing

## Scope and activation
Test component behavior in isolation. Use only when this task calls for component testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Mount each supported state.
2. query by accessible role.
3. test keyboard and events.
4. avoid implementation details.

## Acceptance and test
- State transitions and callbacks verified; meaningful assertions.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://testing-library.com/docs/
