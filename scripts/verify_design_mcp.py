"""Prova real MCP de inspeção visual, apenas sobre página local de amostra."""
import asyncio,json,os,re
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.types import ListRootsResult,Root
from mcp.client.stdio import stdio_client
ROOT=Path(__file__).resolve().parents[1]
async def main():
 env=dict(os.environ);env.update(DO_NOT_TRACK='1',NO_UPDATE_CHECKS='1')
 params=StdioServerParameters(command='node',args=[str(ROOT/'.data/tools/design-mcp/node_modules/chrome-devtools-mcp/build/src/bin/chrome-devtools-mcp.js'),'--headless','--isolated','--executablePath','/usr/bin/chromium','--no-usage-statistics','--no-performance-crux','--chromeArg=--no-sandbox'],env=env)
 out=ROOT/'.data/artifacts/rotina21-editorial';out.mkdir(parents=True,exist_ok=True)
 def text(result):return '\n'.join(c.text for c in result.content if hasattr(c,'text'))
 async with stdio_client(params) as (r,w):
  async def roots(_):return ListRootsResult(roots=[Root(uri=ROOT.as_uri(),name='BrandOS')])
  async with ClientSession(r,w,list_roots_callback=roots) as client:
   await client.initialize();listing=await client.list_tools();new=await client.call_tool('new_page',{'url':'http://127.0.0.1:8002/rotina21-editorial/rotina21-editorial.html','timeout':20000});t=text(new)
   ids=re.findall(r'(?m)^\s*(\d+):[^\n]*\[selected\]',t)
   if new.isError or not ids:raise RuntimeError('New page failed: '+t[:450])
   page_id=int(ids[-1]);evaluated=await client.call_tool('evaluate_script',{'pageId':page_id,'function':'async () => {await document.fonts.ready;return {title:document.title,cover:document.querySelector(".cover h1").innerText,fontLoaded:document.fonts.check("16px Fraunces"),sections:document.querySelectorAll("section.level1").length}}'});assert not evaluated.isError
   shot=await client.call_tool('take_screenshot',{'pageId':page_id,'filePath':str(out/'cover-mcp.png'),'fullPage':False});
   if shot.isError:raise RuntimeError(text(shot))
   report={'server':'chrome-devtools-mcp@1.11.0','transport':'stdio','tools_count':len(listing.tools),'new_page_ok':not new.isError,'evaluate_result':text(evaluated),'screenshot_ok':(out/'cover-mcp.png').exists(),'source':'local editorial sample; no buyer data or personal browser profile'}
   (ROOT/'market_research/2026-10-21/design_orchestration/chrome_mcp_runtime.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':asyncio.run(main())
