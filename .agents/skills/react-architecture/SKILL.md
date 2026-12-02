---
name: react-architecture
description: "Organize React components and state. Activate when this capability is required by the current frontend task."
---
# React Architecture

## Scope and activation
Organize React components and state. Use only when this task calls for react architecture. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Separate render and effects.
2. derive state rather than duplicate.
3. isolate context.
4. profile renders before memoizing.

## Acceptance and test
- No unnecessary effects; stable keys; tests cover state transitions.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://react.dev/learn
