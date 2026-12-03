from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "site" / "workbench" / "index.html"
SCRIPT = ROOT / "site" / "workbench" / "workbench.js"
STYLE = ROOT / "site" / "workbench" / "workbench.css"


class WorkbenchParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.scripts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])


def test_trade_workbench_page_assets_and_navigation():
    parser = WorkbenchParser()
    parser.feed(PAGE.read_text(encoding="utf-8"))
    assert "workbench.js" in parser.scripts
    assert "../assets/style.css" in parser.links or (ROOT / "site" / "assets" / "style.css").exists()
    assert SCRIPT.exists() and STYLE.exists()
    assert "trade-form" in parser.ids
    assert "net-return" in parser.ids
    assert "tob-rate" in parser.ids


def test_workbench_discloses_unknown_tob_and_uses_rate_caps():
    html = PAGE.read_text(encoding="utf-8")
    js = SCRIPT.read_text(encoding="utf-8")
    assert 'value="unknown" selected' in html
    assert "TOB à confirmer" in js
    assert "1300" in js and "1600" in js and "4000" in js
    assert "stopLoss>riskBudget" in js
    assert "no live" not in html.lower()
