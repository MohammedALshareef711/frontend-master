---
name: typescript-best-practices
description: "Use sound TypeScript types. Activate when this capability is required by the current frontend task."
---
# Typescript Best Practices

## Scope and activation
Use sound TypeScript types. Use only when this task calls for typescript best practices. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Enable strict checks.
2. validate unknown inputs.
3. use discriminated unions.
4. avoid unsafe assertions.

## Acceptance and test
- tsc passes; no unjustified any or non-null assertions.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://www.typescriptlang.org/docs/
