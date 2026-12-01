from html.parser import HTMLParser
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.assets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for attr in ("src", "href"):
            value = attrs.get(attr)
            if value and not value.startswith(("http://", "https://", "#", "mailto:")):
                self.assets.append(value)


def test_local_html_assets_exist():
    parser = AssetParser()
    parser.feed((SITE / "index.html").read_text(encoding="utf-8"))
    for asset in parser.assets:
        assert (SITE / asset).exists(), f"Missing local site asset: {asset}"


def test_dashboard_javascript_selectors_exist_in_html():
    parser = AssetParser()
    parser.feed((SITE / "index.html").read_text(encoding="utf-8"))
    js = (SITE / "assets" / "app.js").read_text(encoding="utf-8")
    ids = set(re.findall(r'querySelector\("#([A-Za-z0-9_-]+)"\)', js))
    assert ids.issubset(parser.ids), f"Missing HTML IDs: {sorted(ids - parser.ids)}"
