---
name: bidirectional-layout
description: "Handle mixed direction content. Activate when this capability is required by the current frontend task."
---
# Bidirectional Layout

## Scope and activation
Handle mixed direction content. Use only when this task calls for bidirectional layout. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Set document direction.
2. isolate user text with bdi.
3. use dir=auto where appropriate.
4. test punctuation and numerals.

## Acceptance and test
- Arabic/Latin identifiers and punctuation display in correct order.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/International/questions/qa-bidi-unicode-controls
