"""Generate five local campaign drafts. Never publish or contact an ad platform."""
import json
from pathlib import Path
from factory.campaigns import draft

ROOT = Path(__file__).resolve().parents[1]


def main():
    products = json.loads((ROOT / "products/catalog.json").read_text())
    config = json.loads((ROOT / "config/traffic/planning.json").read_text())
    output = ROOT / ".data/campaign-drafts"
    output.mkdir(parents=True, exist_ok=True)
    index = []
    for product in products:
        record = draft(product, config)
        (output / f"{product['slug']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=2))
        index.append({"product": product["slug"], "state": record["state"]})
    (output / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2))
    print(json.dumps({"drafts": len(index), "output": str(output), "published": 0}, ensure_ascii=False))


if __name__ == "__main__":
    main()
