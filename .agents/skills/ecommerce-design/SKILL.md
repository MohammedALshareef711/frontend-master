---
name: ecommerce-design
description: "Design transparent shopping and checkout. Activate when this capability is required by the current frontend task."
---
# Ecommerce Design

## Scope and activation
Design transparent shopping and checkout. Use only when this task calls for ecommerce design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Display product price and availability.
2. model cart quantity and totals.
3. handle empty cart.
4. avoid hidden fees and dark patterns.

## Acceptance and test
- Totals correct; cart editable; no simulated payment presented as real.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.w3.org/WAI/tutorials/forms/
