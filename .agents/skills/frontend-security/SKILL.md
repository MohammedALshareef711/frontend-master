---
name: frontend-security
description: "Protect client-side trust boundaries. Activate when this capability is required by the current frontend task."
---
# Frontend Security

## Scope and activation
Protect client-side trust boundaries. Use only when this task calls for frontend security. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Threat-model inputs and storage.
2. escape output.
3. avoid unsafe HTML.
4. enforce server authorization.
5. review dependencies.

## Acceptance and test
- No secrets or unsafe sinks; CSP considered; auth not client-only.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://cheatsheetseries.owasp.org/
