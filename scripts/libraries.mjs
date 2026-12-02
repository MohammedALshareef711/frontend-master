import { readFileSync, existsSync, writeFileSync } from "node:fs";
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
      // Work around npm Arborist edgesOut crash for the UI graph only; require peer validation and build afterward.
      const peerFlags=name==="ui"?["--legacy-peer-deps"]:[];
      if (existsSync(resolve(cwd,"package-lock.json"))) run(["ci","--ignore-scripts","--no-audit","--no-fund",...peerFlags],cwd);
      else {
        run(["install","--ignore-scripts","--no-audit","--no-fund",...peerFlags],cwd);
        const manifestPath=resolve(cwd,"package.json");
        const manifest=JSON.parse(readFileSync(manifestPath,"utf8"));
        const lock=JSON.parse(readFileSync(resolve(cwd,"package-lock.json"),"utf8"));
        for(const group of ["dependencies","devDependencies"])for(const name of Object.keys(manifest[group]??{})){
          const actual=lock.packages["node_modules/"+name]?.version;
          if(!actual)throw new Error("Unresolved direct dependency "+name);
          manifest[group][name]=actual;
        }
        writeFileSync(manifestPath,JSON.stringify(manifest,null,2)+"\n");
        run(["install","--package-lock-only","--ignore-scripts","--no-audit","--no-fund",...peerFlags],cwd);
      }
      if(name==="ui"){
        const peers=spawnSync(npm,["ls","--all","--json"],{cwd,encoding:"utf8",shell:process.platform==="win32",maxBuffer:16*1024*1024});
        if(peers.status!==0){console.error(peers.stderr);try{console.error(JSON.parse(peers.stdout).problems)}catch{}throw new Error("UI dependency peer check failed");}
        console.log("UI dependency tree validation passed");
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
