---
name: advanced-animations
description: "Implement complex motion safely. Activate when this capability is required by the current frontend task."
---
# Advanced Animations

## Scope and activation
Implement complex motion safely. Use only when this task calls for advanced animations. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Storyboard sequence.
2. choose CSS or animation engine.
3. manage cleanup.
4. profile frame costs.
5. provide static fallback.

## Acceptance and test
- No leaking animation loops; motion can be interrupted.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API
