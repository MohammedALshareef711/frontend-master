---
name: skill-conflict-resolver
description: "Resolve conflicting instructions between specialist skills. Activate when this capability is required by the current frontend task."
---
# Skill Conflict Resolver

## Scope and activation
Resolve conflicting instructions between specialist skills. Use only when this task calls for skill conflict resolver. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Identify conflict and files.
2. apply user and safety requirements before preferences.
3. respect existing contracts and accessibility.
4. prefer reversible changes.
5. document alternatives and test.

## Acceptance and test
- Record selected rule, rejected alternatives and affected behavior.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://agentskills.io/
