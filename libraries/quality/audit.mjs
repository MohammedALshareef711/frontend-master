import { chromium } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
const url=process.argv[2]??"http://127.0.0.1:8765/showcases/";
const parsed=new URL(url);
if(!["localhost","127.0.0.1"].includes(parsed.hostname))throw Error("Only local preview URLs are permitted");
const browser=await chromium.launch();
try{const context=await browser.newContext();const page=await context.newPage();await page.goto(url);const result=await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]).analyze();console.log(JSON.stringify(result.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.length})),null,2));process.exitCode=result.violations.length?1:0}finally{await browser.close()}
