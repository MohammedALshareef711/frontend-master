---
name: navigation-design
description: "Build responsive navigation. Activate when this capability is required by the current frontend task."
---
# Navigation Design

## Scope and activation
Build responsive navigation. Use only when this task calls for navigation design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Map routes and roles.
2. identify active state.
3. support keyboard and mobile disclosure.
4. preserve history and deep links.

## Acceptance and test
- Current route announced; back button works; menu closes predictably.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/
