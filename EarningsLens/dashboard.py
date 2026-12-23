"""Generate a portable research replay from the same Python engine as the CLI."""
from pathlib import Path
import json
from lens import compare, select

CASES = [
    ("July · Renewals", "Aster", "2026-07-31", "renewals", "Did slower renewals reflect contract volume or pricing?"),
    ("October · Renewals", "Aster", "2026-10-15", "renewals", "Did the recovery offset lower distributor orders?"),
    ("July · Freight", "Aster", "2026-07-31", "freight", "How much did lower freight costs affect margins?"),
    ("July · Orders", "Birch", "2026-07-31", "orders", "Was inventory reduction temporary?"),
    ("Missing topic", "Aster", "2026-07-31", "dividends", "Request a disclosure that addresses dividends."),
    ("Early cutoff", "Aster", "2026-07-14", "renewals", "Wait for a second report before comparing periods."),
]

def replay(case):
    label, issuer, day, topic, question = case
    packet = compare(issuer, day)
    quotes = {}
    state = "Insufficient history"
    if packet["status"] == "ready":
        try:
            quotes = select(packet, topic)
            state = "Two verified excerpts"
        except ValueError:
            state = "Evidence withheld"
    return dict(label=label, issuer=issuer, day=day, topic=topic, question=question,
                state=state, quotes=quotes, packet=packet)

def render():
    data = json.dumps(list(map(replay, CASES))).replace("<", r"\u003c")
    return TEMPLATE.replace("DATA_HERE", data)

TEMPLATE = """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1">
<title>EarningsLens | Research replay</title>
<style>
*{box-sizing:border-box}body{background:#f4f5ef;color:#152f32;margin:auto;max-width:930px;padding:4vw;font:17px/1.5 system-ui}
header,section,footer{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
header{border-bottom:1px solid #b7c7bf;padding-bottom:20px}b{font-size:22px}
small,label{font: bold 12px monospace;letter-spacing:1px;text-transform:uppercase}
select,button{font:inherit;border:1px solid #a7bcb4;padding:10px;background:white;border-radius:6px;color:inherit;cursor:pointer}
h1{font:normal clamp(30px,5vw,46px) Georgia;margin:26px 0 8px}
main{background:#12383b;color:white;padding:26px;margin:22px 0;border-radius:12px}
strong{font-size:36px;color:#baf3d9}article{background:white;padding:20px;border-radius:10px;flex:1;min-width:240px;align-self:stretch}
blockquote{font:24px/1.35 Georgia;margin:16px 0}aside{border-left:4px solid #ce8234;padding-left:14px;margin:24px 0}
pre{white-space:pre-wrap;overflow-wrap:anywhere}footer{margin-top:32px;color:#426563;font-size:14px}
</style>
<header><b>EarningsLens</b><label>Replay <select id="cases"></select></label></header>
<div aria-live=polite>
<h1 id="title"></h1><small id="cutoff"></small>
<main><section><div>Reported revenue<div id="values"></div></div><strong id="delta"></strong></section></main>
<p id="status"></p><section id="cards"></section>
<aside><small>Analyst follow-up</small><div id="question"></div></aside></div>
<details><summary>Inspect source records</summary><pre id="raw"></pre></details>
<footer>Fictional reports · Offline keyword replay · Sai Uppala<button id="save">Export review JSON</button></footer>
<script>
const cases=DATA_HERE, el=id=>document.getElementById(id);
cases.forEach((c,i)=>el('cases').add(new Option(c.label,i)));
function show(){
 const c=cases[el('cases').value], p=c.packet;
 el('title').textContent=c.issuer+' / '+c.topic;
 el('cutoff').textContent='Available through '+c.day;
 el('values').textContent=Object.values(p.sources||{}).map(s=>'$'+s.revenue_m+'M').join(' → ')||'Comparison unavailable';
 const n=p.revenue_change_pct;
 el('delta').textContent=n==null?'—':(n>0?'+':'')+n+'%';
 el('status').textContent=c.state;
 el('cards').replaceChildren();
 for(const [id,q] of Object.entries(c.quotes)){
  const card=document.createElement('article'), tag=document.createElement('small'), quote=document.createElement('blockquote');
  tag.textContent=id+' / '+p.sources[id].published;
  quote.textContent=q;card.append(tag,quote);el('cards').append(card);
 }
 el('question').textContent=c.question;
 el('raw').textContent=JSON.stringify(p,null,2);
}
el('cases').onchange=show;show();
el('save').onclick=()=>{
 const c=cases[el('cases').value], a=document.createElement('a');
 a.href=URL.createObjectURL(new Blob([JSON.stringify(c,null,2)],{type:'application/json'}));
 a.download=c.issuer+'-'+c.topic+'-'+c.day+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
</script></html>"""

if __name__ == "__main__":
    Path("replay.html").write_text(render(), encoding="utf-8")
