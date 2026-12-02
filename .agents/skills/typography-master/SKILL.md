---
name: typography-master
description: "Establish readable typographic hierarchy. Activate when this capability is required by the current frontend task."
---
# Typography Master

## Scope and activation
Establish readable typographic hierarchy. Use only when this task calls for typography master. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Choose fonts by script coverage.
2. set fluid type scale, line height and measure.
3. compare real content.
4. set fallbacks.

## Acceptance and test
- Long headings wrap; body readable at 200% zoom; no clipping.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/CSS/font
