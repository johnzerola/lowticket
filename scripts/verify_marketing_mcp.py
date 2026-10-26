"""Exercise the real local MCP protocol without calling an advertising platform."""
import asyncio
import json
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]


async def main():
    params = StdioServerParameters(command=sys.executable, args=["-m", "factory.marketing_mcp"], cwd=str(ROOT))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = [tool.name for tool in tools.tools]
            assert set(names) == {"calculate_unit_economics", "get_campaign_draft", "get_research_index"}
            result = await session.call_tool("calculate_unit_economics", {"price": "37", "variable_cost": "7", "refund_loss": "3", "target_profit": "8"})
            assert not result.isError
            economics = json.loads(result.content[0].text)
            assert economics["target_cpa"] == "19"
            result = await session.call_tool("get_campaign_draft", {"product_slug": "rotina21"})
            assert not result.isError
            campaign = json.loads(result.content[0].text)
            assert campaign["state"]["execution_supported"] is False
            assert campaign["state"]["status"] == "DRAFT_ONLY"
            bad = await session.call_tool("get_campaign_draft", {"product_slug": "../secrets"})
            assert bad.isError
            result = await session.call_tool("get_research_index", {})
            assert not result.isError
            index = json.loads(result.content[0].text)
            assert all(report["exists"] for report in index["reports"])
            report = {"status": "passed", "tools": names, "initialized": True,
                      "calls_checked": 4, "unknown_product_rejected": True,
                      "live_ad_account_connected": False, "published": 0}
    output = ROOT / "market_research/2026-10-21/extended_stack/marketing_mcp_runtime.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), timeout=30))
