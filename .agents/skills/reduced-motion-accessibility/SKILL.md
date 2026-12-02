---
name: reduced-motion-accessibility
description: "Respect reduced motion preferences. Activate when this capability is required by the current frontend task."
---
# Reduced Motion Accessibility

## Scope and activation
Respect reduced motion preferences. Use only when this task calls for reduced motion accessibility. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Detect prefers-reduced-motion.
2. remove nonessential transforms.
3. keep essential feedback.
4. test preference changes.

## Acceptance and test
- No disruptive animation in reduced mode; content remains usable.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
