---
name: admin-panel-design
description: "Create efficient administration workflows. Activate when this capability is required by the current frontend task."
---
# Admin Panel Design

## Scope and activation
Create efficient administration workflows. Use only when this task calls for admin panel design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Define roles and CRUD tasks.
2. design searchable tables.
3. add destructive confirmation.
4. surface audit information.

## Acceptance and test
- Permission checks server-side; bulk actions explicit; errors recoverable.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/ARIA/apg/patterns/table/
