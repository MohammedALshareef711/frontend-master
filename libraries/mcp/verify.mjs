import {existsSync} from "node:fs";
const names=["@playwright/mcp","chrome-devtools-mcp","shadcn","@upstash/context7-mcp"];
for(const name of names){if(!existsSync("node_modules/"+name+"/package.json"))throw Error("missing "+name);console.log(name,"PACKAGE_PRESENT; MCP protocol connection not tested")}
