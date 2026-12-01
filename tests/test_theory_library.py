from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
class Parser(HTMLParser):
 def __init__(self): super().__init__(); self.ids=set(); self.scripts=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get("id"): self.ids.add(a["id"])
  if tag=="script" and a.get("src"): self.scripts.append(a["src"])
def test_library_mount_and_asset():
 p=Parser(); p.feed((SITE/"index.html").read_text(encoding="utf-8"))
 assert "quant-theory" in p.ids and "assets/theory.js" in p.scripts
 assert (SITE/"assets/theory.js").exists()
def test_academy_structure_and_interactivity():
 js=(SITE/"assets/theory.js").read_text(encoding="utf-8")
 for phrase in ["learning progress","curriculum","Moving Average Explorer","Mark as completed","Quick check","localStorage","addEventListener","drawSMA"]:
  assert phrase.lower() in js.lower()
 assert "Moyenne mobile simple (SMA)" in js and "AR, MA, ARMA & ARIMA" in js and "Walk-forward & robustness" in js
 assert js.count('["')>=35
def test_theory_cards_preserve_educational_fields():
 js=(SITE/"assets/theory.js").read_text(encoding="utf-8")
 for phrase in ["Intuition","Formula / definition","Quant Lab application","Limitations & assumptions","Python example"]:
  assert phrase in js
