---
name: api-integration
description: "Integrate reliable network requests. Activate when this capability is required by the current frontend task."
---
# Api Integration

## Scope and activation
Integrate reliable network requests. Use only when this task calls for api integration. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Read API contract.
2. validate responses.
3. handle abort, timeout and HTTP errors.
4. retry only safe requests.

## Acceptance and test
- Mocks test error and cancellation; secrets never bundled.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
