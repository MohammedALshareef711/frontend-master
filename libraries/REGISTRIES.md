# Component registries

Registry components are source files, not universal npm packages. Use a disposable shadcn-compatible project and inspect each component's code, dependencies, terms and overwrite plan before adding. Do not install Pro items or pay without authorization.

| Source | Official setup | Example install target |
| --- | --- | --- |
| shadcn/ui | https://ui.shadcn.com/docs/installation | `button` |
| Aceternity UI | https://ui.aceternity.com/docs/cli | `https://ui.aceternity.com/registry/bento-grid.json` |
| Magic UI | https://magicui.design/docs/installation | `@magicui/globe` |
| React Bits | https://reactbits.dev/ and https://github.com/DavidHDev/react-bits | `@react-bits/SoundPebble-JS` (confirm free source and terms) |
| Animate UI | https://animate-ui.com/docs/installation | `@animate-ui/icons-lucide-bell` |
| 21st.dev | https://docs.21st.dev/blog/shadcn-add-cli | exact approved component registry URL from component page |
| Tremor Raw | https://www.tremor.so/docs/getting-started/installation | copy approved free component following its official page |

After configuring the registry and installing an exact reviewed shadcn CLI version, run `npx shadcn@VERSION add COMPONENT`. Review diffs and install only selected components. The examples are not claimed installed or license-cleared. Do not use generic unpinned commands in unattended CI.

## Review and install

Use `config/registry-review.example.json` as a template. `node scripts/registry.mjs view /path/to/app REVIEW.json` previews an item using the installed, pinned shadcn CLI. `node scripts/registry.mjs add /path/to/app REVIEW.json` requires explicit approval, source/license and reviewer, does not force overwrite and refuses the toolkit root. Provider namespaces must already be configured in the target app; follow the component-specific official setup. The tool does not bypass licensing or authentication. Review every dependency and resulting diff. Registry sources that prohibit redistribution are never bundled in this toolkit.
