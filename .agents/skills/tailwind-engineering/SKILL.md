---
name: tailwind-engineering
description: "Use Tailwind with semantic tokens. Activate when this capability is required by the current frontend task."
---
# Tailwind Engineering

## Scope and activation
Use Tailwind with semantic tokens. Use only when this task calls for tailwind engineering. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inspect installed version.
2. define token mapping.
3. compose utilities.
4. avoid dynamic class construction without safelist.

## Acceptance and test
- Production CSS contains expected classes; RTL variants tested.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://tailwindcss.com/docs
