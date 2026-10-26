"""Test protocol, export backend and real DOCX reading without cloud accounts."""
import asyncio
import json
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from scripts.build_editorial_toolchain_sample import ROOT


async def main():
    params = StdioServerParameters(command=sys.executable, args=["-m", "factory.editorial_mcp"], cwd=str(ROOT))
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            response = await session.list_tools()
            names = [t.name for t in response.tools]
            assert set(names) == {"get_sample_build_report", "read_sample_docx_as_markdown", "export_rotina21_sample"}
            result = await session.call_tool("export_rotina21_sample", {})
            assert not result.isError
            assert json.loads(result.content[0].text)["epubcheck_returncode"] == 0
            result = await session.call_tool("get_sample_build_report", {})
            assert not result.isError
            report = json.loads(result.content[0].text)
            assert report["epubcheck_returncode"] == 0
            result = await session.call_tool("read_sample_docx_as_markdown", {})
            assert not result.isError
            assert "Escolha uma prioridade pequena" in result.content[0].text
    record = {"status": "passed", "initialized": True, "tools": names, "read_calls_checked": 2,
              "export_calls_checked": 1, "export_backend": "PDF/DOCX/EPUB generated through MCP", "cloud_accounts_connected": False}
    (ROOT / "market_research/2026-10-21/editorial_additions/editorial_mcp_runtime.json").write_text(json.dumps(record, indent=2))
    print(json.dumps(record))


if __name__ == "__main__":
    asyncio.run(asyncio.wait_for(main(), timeout=90))
