---
name: interaction-design
description: "Specify behavior and feedback. Activate when this capability is required by the current frontend task."
---
# Interaction Design

## Scope and activation
Specify behavior and feedback. Use only when this task calls for interaction design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define state machine and events.
2. map keyboard and pointer inputs.
3. design immediate feedback.
4. handle cancellation.

## Acceptance and test
- Every transition has an expected outcome; no dead controls.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/ARIA/apg/
