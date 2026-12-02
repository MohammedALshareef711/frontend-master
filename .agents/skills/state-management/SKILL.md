---
name: state-management
description: "Choose appropriate state ownership. Activate when this capability is required by the current frontend task."
---
# State Management

## Scope and activation
Choose appropriate state ownership. Use only when this task calls for state management. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Classify server, URL, local and shared state.
2. remove duplicated derived data.
3. model transitions.
4. test stale requests.

## Acceptance and test
- Race and error cases covered; back navigation preserves relevant filters.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://react.dev/learn/managing-state
