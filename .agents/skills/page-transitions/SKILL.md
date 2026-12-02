---
name: page-transitions
description: "Animate navigation without breaking history. Activate when this capability is required by the current frontend task."
---
# Page Transitions

## Scope and activation
Animate navigation without breaking history. Use only when this task calls for page transitions. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Keep route semantics.
2. coordinate entering and exiting.
3. restore focus.
4. support back and reduced motion.

## Acceptance and test
- History and focus remain correct; no flash or blocked navigation.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API
