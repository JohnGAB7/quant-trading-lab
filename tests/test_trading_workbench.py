from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "site" / "workbench.html"
SCRIPT = ROOT / "site" / "assets" / "workbench.js"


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


def test_workbench_page_and_journal_are_wired():
    parser = WorkbenchParser()
    parser.feed(PAGE.read_text(encoding="utf-8"))
    assert "assets/workbench.js" in parser.scripts
    assert "hypothesis-form" in parser.ids
    assert "hypothesis-list" in parser.ids
    assert "trade-form" in parser.ids
    assert "calculate" in parser.ids
    assert "tax-confirmed" in parser.ids
    assert (ROOT / "site" / "assets" / "workbench.css").exists()


def test_workbench_has_tob_presets_and_risk_gate():
    html = PAGE.read_text(encoding="utf-8")
    js = SCRIPT.read_text(encoding="utf-8")
    assert 'id="tob-preset"' in html
    assert 'value="0.12"' in html and 'value="0.35"' in html and 'value="1.32"' in html
    assert "taxUnknown? " not in js  # tax state is handled explicitly below
    assert "taxUnknown?"Cible +5 % net" in js
    assert "if(loss>risk)" in js
    assert "TOB non incluse" in js
    assert "export-journal" in html
