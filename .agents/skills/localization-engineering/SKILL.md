---
name: localization-engineering
description: "Implement locale-aware formatting. Activate when this capability is required by the current frontend task."
---
# Localization Engineering

## Scope and activation
Implement locale-aware formatting. Use only when this task calls for localization engineering. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Separate translation catalogs.
2. use Intl formatters.
3. define fallback and plural handling.
4. avoid concatenated messages.

## Acceptance and test
- Date/number/currency tests pass for supported locales.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl
