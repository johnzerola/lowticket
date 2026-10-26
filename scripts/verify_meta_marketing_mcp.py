"""Initialize a pinned third-party Meta MCP with no credentials; list schemas only."""
import asyncio
import json
import os
import shutil
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]


async def main():
    env = dict(os.environ)
    for name in ("META_ADS_ACCESS_TOKEN", "META_AD_ACCOUNT_ID", "META_APP_ID", "META_APP_SECRET", "META_BUSINESS_ID", "META_PIXEL_ID"):
        env[name] = ""
    env.update(DO_NOT_TRACK="1", NO_UPDATE_NOTIFIER="1")
    params = StdioServerParameters(
        command=shutil.which("node") or "node",
        args=[str(ROOT / ".data/tools/meta-ads-mikusnuz/node_modules/@mikusnuz/meta-ads-mcp/dist/index.js")],
        env=env, cwd=str(ROOT),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            response = await session.list_tools()
            names = [tool.name for tool in response.tools]
            assert len(names) > 0
            assert "create_campaign" in names
            report = {
                "status": "schema_test_passed", "server": init.serverInfo.model_dump(),
                "tool_count": len(names), "tools": names,
                "credentials_empty": True, "account_connected": False,
                "advertising_api_calls": 0, "tool_calls": 0,
                "warning": "Includes write/budget tools. Disabled client example; do not enable with credentials without reviewing scope and spend authorization.",
            }
    output = ROOT / "market_research/2026-10-22/consumer_design/meta_marketing_mcp_runtime.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps({k: v for k, v in report.items() if k != "tools"}, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), timeout=30))
