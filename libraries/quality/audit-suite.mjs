import { chromium } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
import { writeFileSync } from "node:fs";
const base="http://127.0.0.1:8765/showcases/";
const routes=["dashboard","saas","chat","arabic","creative","shop","tokens","registry"];
const browser=await chromium.launch();
const results=[];
try{
  const context=await browser.newContext({viewport:{width:1280,height:900}});
  const page=await context.newPage();
  for(const route of routes){
    await page.goto(base+"#"+route);
    if(route==="registry")await page.locator("#results tr").first().waitFor();
    const data=await new AxeBuilder({page}).withTags(["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa"]).analyze();
    results.push({route,violations:data.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)})),incomplete:data.incomplete.map(v=>v.id),passedRules:data.passes.length});
  }
}finally{await browser.close()}
const report={scope:"automated axe checks of eight local prototype routes, desktop viewport; manual WCAG evaluation still required",results,violations:results.reduce((s,r)=>s+r.violations.length,0)};
writeFileSync("../../reports/axe-results.json",JSON.stringify(report,null,2));
console.log(JSON.stringify(report,null,2));process.exitCode=report.violations?1:0;
