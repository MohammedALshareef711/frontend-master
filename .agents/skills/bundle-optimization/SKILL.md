---
name: bundle-optimization
description: "Reduce shipped JavaScript responsibly. Activate when this capability is required by the current frontend task."
---
# Bundle Optimization

## Scope and activation
Reduce shipped JavaScript responsibly. Use only when this task calls for bundle optimization. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Analyze bundle.
2. split routes.
3. remove duplicate dependencies.
4. inspect tree shaking.
5. compare build output.

## Acceptance and test
- Size regression quantified; lazy paths handle loading and errors.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://web.dev/learn/performance/
