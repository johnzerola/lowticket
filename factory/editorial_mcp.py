"""BrandOS local document adapters; fixed sample inputs, no cloud accounts."""
import json
import subprocess
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from scripts.build_editorial_toolchain_sample import ROOT, OUTPUT, PYTHON, build

server = FastMCP("brandos-editorial-local")
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)


@server.tool(annotations=READ)
def get_sample_build_report() -> dict:
    """Read the latest local sample production report. Does not publish or access an account."""
    path = OUTPUT / "build.json"
    if not path.exists():
        return {"status": "not_built", "run": "python -m scripts.build_editorial_toolchain_sample"}
    return json.loads(path.read_text())


@server.tool(annotations=READ)
def read_sample_docx_as_markdown() -> str:
    """Convert the fixed BrandOS sample DOCX with local MarkItDown, without URL input or cloud API."""
    path = OUTPUT / "rotina21-amostra.docx"
    if not path.is_file():
        raise ValueError("Build the sample first.")
    return subprocess.run([str(PYTHON), "-m", "markitdown", str(path)],
                          capture_output=True, text=True, check=True, timeout=60).stdout


@server.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False))
def export_rotina21_sample() -> dict:
    """Rebuild fixed sample PDF/DOCX/EPUB into its dedicated local output directory; preserve earlier editions."""
    return build(emit=False)


if __name__ == "__main__":
    server.run(transport="stdio")
