---
name: css-architecture
description: "Structure scalable CSS. Activate when this capability is required by the current frontend task."
---
# Css Architecture

## Scope and activation
Structure scalable CSS. Use only when this task calls for css architecture. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define cascade layers.
2. use tokens and logical properties.
3. isolate component styles.
4. avoid specificity escalation.

## Acceptance and test
- No global unintended overrides; layout stable at widths.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/CSS/@layer
