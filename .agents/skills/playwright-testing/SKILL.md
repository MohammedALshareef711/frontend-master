---
name: playwright-testing
description: "Automate critical user flows. Activate when this capability is required by the current frontend task."
---
# Playwright Testing

## Scope and activation
Automate critical user flows. Use only when this task calls for playwright testing. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Use role locators.
2. isolate fixtures.
3. assert outcomes not sleeps.
4. capture traces on failure.

## Acceptance and test
- Tests repeat reliably; failure screenshots available.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://playwright.dev/docs/intro
