---
name: user-journey-design
description: "Map user goals and failure paths. Activate when this capability is required by the current frontend task."
---
# User Journey Design

## Scope and activation
Map user goals and failure paths. Use only when this task calls for user journey design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define actor and entry point.
2. map actions, emotions and decisions.
3. model errors and recovery.
4. prioritize friction.

## Acceptance and test
- Happy path and recovery path both represented; ownership clear.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/journey-mapping-101/
