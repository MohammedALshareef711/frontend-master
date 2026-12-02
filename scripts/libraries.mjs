import { readFileSync, existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";
const root = fileURLToPath(new URL("../", import.meta.url));
const profiles = JSON.parse(readFileSync(resolve(root, "libraries/PROFILES.json"), "utf8"));
const [action, id = "all"] = process.argv.slice(2);
if (!["install","verify"].includes(action) || (id !== "all" && !profiles[id])) {
  console.error("Usage: node scripts/libraries.mjs install|verify ui|data|motion|next|quality|mcp|all");
  process.exit(2);
}
const npm = process.platform === "win32" ? "npm.cmd" : "npm";
function run(args, cwd) {
  const r = spawnSync(npm, args, {cwd, stdio:"inherit", shell:process.platform==="win32"});
  if (r.status !== 0) throw new Error("npm "+args.join(" ")+" exit "+r.status);
}
const results=[];
for (const [name, p] of Object.entries(profiles)) {
  if (id !== "all" && id !== name) continue;
  const cwd=resolve(root,p.dir);
  try {
    if (action === "install") {
      if (existsSync(resolve(cwd,"package-lock.json"))) run(["ci","--ignore-scripts","--no-audit","--no-fund"],cwd);
      else {
        if(p.deps.length)run(["install","--save-exact","--ignore-scripts","--no-audit","--no-fund",...p.deps],cwd);
        if(p.dev.length)run(["install","--save-dev","--save-exact","--ignore-scripts","--no-audit","--no-fund",...p.dev],cwd);
      }
      console.log("EXACT DIRECT DEPENDENCIES",name,JSON.stringify(JSON.parse(readFileSync(resolve(cwd,"package.json"),"utf8"))));
    } else {
      for (const script of ["build","test","lint","format:check","css:lint"]) if(p.scripts[script])run(["run",script],cwd);
    }
    results.push({name,status:"PASS",action});
  } catch(e) { results.push({name,status:"FAIL",action,error:e.message}); }
}
console.log(JSON.stringify(results,null,2));
process.exitCode=results.some(x=>x.status==="FAIL")?1:0;
