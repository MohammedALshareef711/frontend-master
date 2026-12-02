---
name: color-system-design
description: "Design semantic accessible colors. Activate when this capability is required by the current frontend task."
---
# Color System Design

## Scope and activation
Design semantic accessible colors. Use only when this task calls for color system design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define roles for surfaces, text, action and feedback.
2. derive light/dark palettes.
3. measure contrast.
4. add non-color cues.

## Acceptance and test
- Normal text contrast >=4.5:1; status not communicated by color alone.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
