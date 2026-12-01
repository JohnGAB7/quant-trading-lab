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
def test_library_topics_search_and_filters():
 js=(SITE/"assets/theory.js").read_text(encoding="utf-8")
 for phrase in ["Moyenne mobile simple (SMA)","AR, MA, ARMA & ARIMA","Walk-forward & robustness",'id="theory-search"','id="theory-category"']:
  assert phrase in js
 assert js.count('["')>=35
def test_library_has_limitations_and_python_examples():
 js=(SITE/"assets/theory.js").read_text(encoding="utf-8")
 assert "Limites & précautions" in js and "Python (illustration)" in js
