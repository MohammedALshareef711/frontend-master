# Verified test results

Initial run 46996256237: validation and all seven upstream downloads passed; browser installation failed on Ubuntu 26.04.

Run https://github.com/MohammedALshareef711/frontend-master/actions/runs/46996830693: all three jobs passed. Chromium: 32 checks passed, 0 failed, 0 page errors (eight demo interactions and three widths per demo). Validation and seven submodules also passed.

Library run https://github.com/MohammedALshareef711/frontend-master/actions/runs/46996830690: motion, Next.js, quality and MCP package presence passed; data build failed because TanStack Table v9 changed API; UI install failed due to npm edgesOut error. Updated Table to v8, pinned verified direct dependencies and revised package install resolution. Rerun pending. No MCP handshake, full WCAG conformance or performance certification claimed.

Run 46997348133: data corrected and passed, motion/Next/quality/MCP also passed. UI still hit npm internal edgesOut error. Storybook moved into a separate workspace to isolate dependency graphs. Retest pending.

Run 46997609053: 6/7 profiles passed (data, motion, Next, quality, MCP, isolated Storybook). UI still fails internal npm Arborist edgesOut resolution. UI-only legacy peer-resolution workaround added with mandatory npm ls all validation and builds; no peer incompatibility accepted. Retest pending.
