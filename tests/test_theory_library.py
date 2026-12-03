from pathlib import Path
import json
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ACADEMY = SITE / "academy"
PATHS = ["foundations", "econometrics", "time-series", "technical-analysis", "machine-learning", "portfolio-risk", "research"]

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.scripts = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"): self.ids.add(a["id"])
        if tag == "script" and a.get("src"): self.scripts.append(a["src"])
        if tag == "a" and a.get("href"): self.links.append(a["href"])

def test_academy_is_separate_from_main_dashboard():
    p = Parser()
    p.feed((SITE / "index.html").read_text(encoding="utf-8"))
    assert "academy/index.html" in p.links
    assert "quant-theory" not in p.ids

def test_academy_has_landing_and_seven_independent_pages():
    assert (ACADEMY / "index.html").exists()
    for path in PATHS:
        file = ACADEMY / f"{path}.html"
        assert file.exists()
        p = Parser(); p.feed(file.read_text(encoding="utf-8"))
        assert "academy-app.js" in p.scripts
        assert "academy-data.js" in p.scripts
        assert "academy-app" in p.ids

def test_curriculum_data_integrity():
    js = (ACADEMY / "academy-data.js").read_text(encoding="utf-8")
    data = json.loads(js.removeprefix("const ACADEMY_DATA = ").removesuffix(";\n"))
    assert len(data["paths"]) == 7
    assert len(data["topics"]) >= 40
    for path in data["paths"]:
        assert any(t["category"] == path["category"] for t in data["topics"])

def test_academy_interactivity_and_accessibility_hooks():
    app = (ACADEMY / "academy-app.js").read_text(encoding="utf-8")
    for term in ["localStorage", "addEventListener", "Knowledge check", "Mark as completed", "Moving Average Explorer", "input"]:
        assert term.lower() in app.lower()
    assert "data-answer" in app
    assert (ACADEMY / "academy.css").exists()
