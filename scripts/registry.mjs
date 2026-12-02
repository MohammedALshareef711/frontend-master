import {readFileSync,existsSync} from "node:fs";
import {spawnSync} from "node:child_process";
import {resolve,dirname} from "node:path";
import {fileURLToPath} from "node:url";
const root=fileURLToPath(new URL("../",import.meta.url));
const [action,project,reviewFile]=process.argv.slice(2);
if(!["view","add"].includes(action)||!project||!reviewFile)throw Error("Usage: node scripts/registry.mjs view|add PROJECT REVIEW_JSON");
const cwd=resolve(project);
if(cwd===resolve(root))throw Error("Install into a destination app, not the toolkit bundle");
if(!existsSync(resolve(cwd,"components.json")))throw Error("Set up shadcn and provider namespaces in target app first");
const r=JSON.parse(readFileSync(reviewFile,"utf8"));
if(typeof r.component!=="string"||r.component.startsWith("-")||!/^(?:https:\/\/[^ ]+|@[\w.-]+\/[\w./-]+|[\w-]+)$/.test(r.component))throw Error("Invalid component");
if(r.component.startsWith("https://")){
 const u=new URL(r.component);if(!["ui.aceternity.com","magicui.design","reactbits.dev","www.reactbits.dev","animate-ui.com","21st.dev","www.tremor.so","ui.shadcn.com"].includes(u.hostname))throw Error("Unknown registry host: review manually");
}
if(action==="add"&&(!r.approved||!r.license||!r.source||!r.reviewer))throw Error("Explicit license/source review required");
const pkg=resolve(root,"libraries/mcp/node_modules/shadcn/package.json");
if(!existsSync(pkg))throw Error("Install MCP profile first");
const p=JSON.parse(readFileSync(pkg,"utf8"));
if(p.version!=="4.23.1")throw Error("Unexpected shadcn version");
const bin=typeof p.bin==="string"?p.bin:p.bin.shadcn;
const result=spawnSync(process.execPath,[resolve(dirname(pkg),bin),action,r.component],{cwd,stdio:"inherit",env:{...process.env,npm_config_ignore_scripts:"true"}});
process.exitCode=result.status??1;
