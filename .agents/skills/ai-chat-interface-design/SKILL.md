---
name: ai-chat-interface-design
description: "Build robust conversational UI. Activate when this capability is required by the current frontend task."
---
# Ai Chat Interface Design

## Scope and activation
Build robust conversational UI. Use only when this task calls for ai chat interface design. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Model idle, streaming, complete, stopped and error.
2. preserve message order.
3. render safe markdown.
4. separate demo from live API.

## Acceptance and test
- Stop/retry works; no unsafe HTML; screen reader not flooded by token updates.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream
