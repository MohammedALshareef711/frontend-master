---
name: saas-product-design
description: "Design multi-role SaaS workflows. Activate when this capability is required by the current frontend task."
---
# Saas Product Design

## Scope and activation
Design multi-role SaaS workflows. Use only when this task calls for saas product design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Identify roles and permissions.
2. map onboarding and settings.
3. design task navigation.
4. distinguish plan limits from errors.

## Acceptance and test
- Role boundaries enforced server-side; core workflow recoverable.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/ARIA/apg/
