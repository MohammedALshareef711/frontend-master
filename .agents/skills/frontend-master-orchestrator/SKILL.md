---
name: frontend-master-orchestrator
description: "Route frontend tasks to minimal specialist skills. Activate when this capability is required by the current frontend task."
---
# Frontend Master Orchestrator

## Scope and activation
Route frontend tasks to minimal specialist skills. Use only when this task calls for frontend master orchestrator. Do not activate for unrelated work; respect the project's existing architecture and user constraints.

## Inputs
Product brief, existing code or rendered UI, actual content and supported device/locale matrix. Explicitly label unknowns and sample data.

## Workflow
1. Read the target project's AGENTS.md and DESIGN.md if present; inspect its existing stack. If installed globally and there is no toolkit at the project root, consult this skill's bundled references/DESIGN.md as a starting point, never as an override of project-specific design.
2. Consult the target project's SKILLS_REGISTRY.json if present, otherwise this skill's bundled references/SKILLS_REGISTRY.json. Registry paths describe the source toolkit; discover active skills by name through the host, and never assume an upstream skill is available merely because it is downloaded. Select at most three initial specialist skills, resolving duplicate names in favor of the installed, reviewed variant.
3. plan brief to UX to tokens to components to implementation to verification.
4. activate RTL skills for Arabic.
5. resolve conflicts and record evidence.

## Acceptance and test
- Record skills used, decisions, executed tests and limitations.
- Capture relevant test output or screenshot, record viewport and browser when applicable.
- Never report an unexecuted check as a pass.

## Deliverable
Provide the changed implementation or decision record, evidence for acceptance checks, and remaining limitations. Avoid unrelated refactoring.

## Reference
https://agentskills.io/
