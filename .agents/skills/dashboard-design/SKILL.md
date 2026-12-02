---
name: dashboard-design
description: "Build task-oriented analytical dashboards. Activate when this capability is required by the current frontend task."
---
# Dashboard Design

## Scope and activation
Build task-oriented analytical dashboards. Use only when this task calls for dashboard design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Prioritize KPI decisions.
2. specify units and timeframe.
3. connect filters to charts and tables.
4. design empty/error states.

## Acceptance and test
- Filters update all dependent data; sample data labeled; mobile tables scroll.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.nngroup.com/articles/dashboard-design/
