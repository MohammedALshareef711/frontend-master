---
name: component-architecture
description: "Design stable component APIs. Activate when this capability is required by the current frontend task."
---
# Component Architecture

## Scope and activation
Design stable component APIs. Use only when this task calls for component architecture. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define ownership and composition slots.
2. separate primitives from domain.
3. document controlled state.
4. test contract.

## Acceptance and test
- No prop explosion; keyboard and state behavior covered.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://react.dev/learn/thinking-in-react
