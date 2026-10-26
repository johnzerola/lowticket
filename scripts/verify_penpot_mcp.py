import asyncio,json
from pathlib import Path
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
async def main():
 async with streamable_http_client('http://127.0.0.1:4401/mcp') as (read,write,_):
  async with ClientSession(read,write) as c:
   await c.initialize();result=await c.list_tools();report={'package':'@penpot/mcp@2.15.4','endpoint':'http://127.0.0.1:4401/mcp','initialize_ok':True,'tools':[t.name for t in result.tools],'design_file_connected':False,'design_operations_executed':False};Path('market_research/2026-10-21/design_orchestration/penpot_runtime.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
asyncio.run(main())
