---
name: design-system-architect
description: "Build a maintainable design system. Activate when this capability is required by the current frontend task."
---
# Design System Architect

## Scope and activation
Build a maintainable design system. Use only when this task calls for design system architect. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inventory primitives and patterns.
2. separate primitive and semantic tokens.
3. version component contracts.
4. define migration.

## Acceptance and test
- Theme changes propagate through tokens without component overrides.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.designtokens.org/
