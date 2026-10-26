"""Local read-only BrandOS research/planning MCP. No ad-platform transport."""
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from factory.campaigns import draft, unit_economics

ROOT = Path(__file__).resolve().parents[1]
server = FastMCP("brandos-marketing-local")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)


@server.tool(annotations=READ_ONLY)
def calculate_unit_economics(price: str, variable_cost: str, refund_loss: str, target_profit: str) -> dict:
    """Calculate per-order economics in one currency from explicit inputs. No forecast or account access."""
    return unit_economics(price, variable_cost, refund_loss, target_profit)


@server.tool(annotations=READ_ONLY)
def get_campaign_draft(product_slug: str) -> dict:
    """Return a local draft for one of five catalog products; never publish, spend, or edit files."""
    products = json.loads((ROOT / "products/catalog.json").read_text())
    product = next((p for p in products if p["slug"] == product_slug), None)
    if product is None:
        raise ValueError("Produto não consta no catálogo.")
    config = json.loads((ROOT / "config/traffic/planning.json").read_text())
    return draft(product, config)


@server.tool(annotations=READ_ONLY)
def get_research_index() -> dict:
    """List existing evidence reports and their limits, not current live data or competitor profits."""
    paths = [
        "market_research/2026-10-21/browser_ads_audit/META_AD_LIBRARY_REPORT.md",
        "market_research/2026-10-21/expanded_study/ESTUDO_ESTRATEGICO.md",
        "market_research/2026-10-21/factory_stack/COMPETITOR_FUNNELS.md",
        "docs/EXTENDED_STACK.md", "docs/PAID_TRAFFIC_WORKFLOW.md",
    ]
    return {"reports": [{"path": p, "exists": (ROOT / p).is_file()} for p in paths],
            "live_account_connected": False,
            "limits": "Saved public research; ad age does not establish continuous delivery, sales, or private ROI."}


if __name__ == "__main__":
    server.run(transport="stdio")
