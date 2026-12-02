---
name: nextjs-architecture
description: "Design Next.js server/client boundaries. Activate when this capability is required by the current frontend task."
---
# Nextjs Architecture

## Scope and activation
Design Next.js server/client boundaries. Use only when this task calls for nextjs architecture. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Inspect version and router.
2. prefer server components where supported.
3. isolate client interactivity.
4. define caching and error boundaries.

## Acceptance and test
- Secrets server-only; loading/error routes verified; build succeeds.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://nextjs.org/docs
