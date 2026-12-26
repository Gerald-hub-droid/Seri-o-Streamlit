"""RSC-inspired interactive periodic table for The Engineer's Hub.

This is an original implementation inspired by the Royal Society of Chemistry's
interactive periodic-table experience. It does not embed or copy RSC assets.
"""

import json
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS, find_element, search_elements


setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Explore the elements, compare their properties, and discover their families.",
    "⚛️",
    header=False,
)

# Keep the complete element information in one serialized payload for the
# interactive browser component. All element positions come from element_data.py.
table_data = []
for element in ELEMENTS:
    table_data.append({
        "number": element["number"],
        "symbol": element["symbol"],
        "name": element["name"],
        "mass": element["mass"],
        "category": element["category"],
        "group": element["group"],
        "period": element["period"],
        "block": element["block"],
        "row": element["table_row"],
        "col": element["table_col"],
        "color": element["color"],
        "state": element.get("state", "Unknown"),
        "is_metal": element.get("is_metal", False),
    })

DATA = json.dumps(table_data, ensure_ascii=False).replace("</", "<\\/")
COLORS = json.dumps(CATEGORY_COLORS, ensure_ascii=False)

HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root {
  color-scheme: dark;
  --bg:#101a29; --panel:#172438; --panel2:#1d2c42;
  --line:#34465d; --muted:#9aabc0; --text:#edf4fb;
  --cyan:#50bfd0; --cyan2:#8ce0e8;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:transparent;color:var(--text);
  font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
button,input,select{font:inherit}
.wrap{width:100%;padding:8px 7px 18px}
.hero{display:flex;justify-content:space-between;align-items:flex-end;gap:14px;margin:0 0 14px}
.eyebrow{font-size:9px;letter-spacing:2px;font-weight:800;color:var(--cyan2);text-transform:uppercase}
h1{font-size:clamp(21px,2.3vw,29px);line-height:1.15;margin:5px 0;font-weight:850}
.intro{font-size:11px;color:var(--muted)}
.count{white-space:nowrap;border:1px solid var(--line);border-radius:20px;padding:7px 11px;
  font-size:9px;color:#c6d4e4;background:#142238}
.toolbar{display:grid;grid-template-columns:minmax(220px,1.5fr) repeat(3,minmax(130px,1fr));
  gap:8px;margin-bottom:9px}
.control{min-width:0;border:1px solid var(--line);border-radius:8px;background:var(--panel);padding:9px 10px}
.control label,.control-title{display:block;color:#b8c9dc;font-size:9px;font-weight:800;
  letter-spacing:.9px;text-transform:uppercase;margin-bottom:6px}
.searchbox{width:100%;border:1px solid #435873;border-radius:5px;background:#0f1b2b;
  color:#f4f8fc;padding:8px 9px;font-size:11px;outline:none}
.searchbox:focus{border-color:var(--cyan)}
.select{width:100%;background:#0f1b2b;color:#eaf1f8;border:1px solid #435873;
  border-radius:5px;padding:7px;font-size:10px}
.filterrow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:8px 0 10px}
.filterlabel{font-size:9px;color:#8297af;font-weight:800;letter-spacing:.8px;margin-right:2px}
.chip{border:1px solid #3b506a;background:#1b2b40;color:#c9d7e6;border-radius:5px;
  padding:5px 8px;font-size:9px;cursor:pointer}
.chip:hover{border-color:var(--cyan);color:white}
.chip.active{background:#155565;border-color:#45b8c8;color:#fff}
.clear{margin-left:auto;border:1px solid #536a84;background:#24364d;color:#e1ebf5;
  border-radius:5px;padding:6px 10px;font-size:9px;cursor:pointer}
.tablebox{border:1px solid #2e4158;background:#111d2d;border-radius:9px;padding:10px;overflow-x:auto}
.tableinner{min-width:890px}
.groups{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;margin-bottom:5px}
.groupnum{text-align:center;color:#7f94ac;font-size:8px;font-weight:800}
.main-grid{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));grid-template-rows:repeat(7,66px);gap:4px}
.tile{position:relative;min-width:0;min-height:0;border:1px solid var(--c);border-radius:5px;
  background:color-mix(in srgb,var(--c) 25%,#172438);color:#f5f8fc;cursor:pointer;
  display:flex;flex-direction:column;align-items:center;justify-content:center;padding:3px 1px;
  transition:transform .12s,border-color .12s,filter .12s;overflow:hidden}
.tile:hover{transform:translateY(-2px);filter:brightness(1.22);z-index:3}
.tile.selected{outline:2px solid #fff;outline-offset:1px}
.tile.dim{opacity:.13;filter:grayscale(.8)}
.atomic{position:absolute;top:3px;left:4px;font-size:7px;color:#d4dfeb;font-weight:700}
.symbol{font-size:clamp(14px,1.55vw,20px);font-weight:900;line-height:1.05;margin-top:5px}
.ename{font-size:7px;color:#dce6f0;white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis;margin-top:3px}
.mass{font-size:6px;color:#b6c6d7;margin-top:2px}
.series{margin-top:12px}
.serieshead{font-size:9px;font-weight:850;letter-spacing:1px;color:#8da3bb;margin:0 0 5px 2px}
.seriesgrid{display:grid;grid-template-columns:repeat(15,minmax(0,1fr));gap:4px}
.seriesgrid .tile{height:62px}
.legend{display:flex;flex-wrap:wrap;gap:7px 13px;margin-top:11px;padding:8px 2px 1px}
.legenditem{display:flex;align-items:center;gap:5px;color:#aebed0;font-size:8px}
.dot{width:8px;height:8px;border-radius:2px;flex:none}
.details{display:grid;grid-template-columns:minmax(180px,.72fr) minmax(0,2.28fr);gap:9px;margin-top:10px}
.detailhero,.detailprops{border:1px solid var(--line);background:var(--panel);border-radius:9px;padding:12px;min-width:0}
.detailhero{display:flex;align-items:center;gap:12px}
.big-symbol{height:76px;width:76px;flex:none;display:flex;align-items:center;justify-content:center;
  border:1px solid var(--c);border-radius:8px;background:color-mix(in srgb,var(--c) 25%,#172438);
  font-size:35px;font-weight:900}
.detail-kicker{font-size:8px;color:#91a5bd;font-weight:800;letter-spacing:1px}
.detail-name{font-size:19px;font-weight:850;margin:4px 0}
.detail-family{font-size:10px;color:#b9c9d9}
.props-head{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-bottom:8px}
.props-head b{font-size:11px}
.props-head span{font-size:8px;color:#91a5bd}
.propgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}
.prop{min-width:0;background:var(--panel2);border-radius:5px;padding:8px}
.prop span{display:block;color:#8fa4bc;font-size:8px;margin-bottom:4px}
.prop b{display:block;color:#eef4fa;font-size:10px;overflow-wrap:anywhere}
.tip{font-size:8px;color:#71869e;margin-top:8px}
@media(max-width:850px){.toolbar{grid-template-columns:repeat(2,minmax(0,1fr))}
 .details{grid-template-columns:1fr}.propgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:520px){.count{display:none}.toolbar{grid-template-columns:1fr}
 .tablebox{padding:7px 5px}.tableinner{min-width:840px}.propgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div>
      <div class="eyebrow">The Engineer's Hub · Chemistry</div>
      <h1>Periodic Table of Elements</h1>
      <div class="intro">Explore the elements. Select any tile to discover its properties.</div>
    </div>
    <div class="count">118 ELEMENTS&nbsp; · &nbsp;18 GROUPS</div>
  </header>

  <section class="toolbar">
    <div class="control">
      <label for="search">Find an element</label>
      <input id="search" class="searchbox" type="search" placeholder="Search name, symbol, or atomic number…">
    </div>
    <div class="control">
      <label for="family">Element family</label>
      <select id="family" class="select"><option value="">All families</option></select>
    </div>
    <div class="control">
      <label for="state">Physical state · ~25 °C</label>
      <select id="state" class="select">
        <option value="">All states</option><option>Solid</option><option>Liquid</option>
        <option>Gas</option><option>Unknown</option>
      </select>
    </div>
    <div class="control">
      <label for="block">Electron block</label>
      <select id="block" class="select">
        <option value="">All blocks</option><option value="s">s-block</option>
        <option value="p">p-block</option><option value="d">d-block</option>
        <option value="f">f-block</option>
      </select>
    </div>
  </section>

  <div class="filterrow">
    <span class="filterlabel">GROUP</span><div id="groups"></div>
  </div>
  <div class="filterrow">
    <span class="filterlabel">PERIOD</span><div id="periods"></div>
    <button class="clear" id="clear">Clear all filters ↺</button>
  </div>

  <section class="tablebox">
    <div class="tableinner">
      <div class="groups" id="groupnums"></div>
      <div class="main-grid" id="main"></div>
      <div class="series">
        <div class="serieshead">LANTHANIDES · 57–71</div>
        <div class="seriesgrid" id="lanth"></div>
      </div>
      <div class="series">
        <div class="serieshead">ACTINIDES · 89–103</div>
        <div class="seriesgrid" id="actin"></div>
      </div>
      <div class="legend" id="legend"></div>
      <div class="tip">Lanthanides and actinides are displayed in separate rows for readability. Physical-state labels are reference values near room temperature.</div>
    </div>
  </section>

  <section class="details" id="details"></section>
</div>

<script>
const elements = __DATA__;
const colors = __COLORS__;
const byNo = new Map(elements.map(e => [e.number,e]));
let selected = 26;
const active = {groups:new Set(),periods:new Set()};
const family = document.getElementById("family");
const search = document.getElementById("search");
const state = document.getElementById("state");
const block = document.getElementById("block");

const families = [...new Set(elements.map(e=>e.category))];
families.forEach(f=>{
  const o=document.createElement("option");o.value=f;o.textContent=f;family.appendChild(o);
});

function matches(e){
  const q=search.value.trim().toLowerCase();
  const qok=!q || e.name.toLowerCase().includes(q) ||
    e.symbol.toLowerCase().includes(q) || String(e.number)===q;
  const fok=!family.value || e.category===family.value;
  const sok=!state.value || e.state===state.value;
  const bok=!block.value || e.block===block.value;
  const gok=!active.groups.size || active.groups.has(String(e.group));
  const p=e.number>=57&&e.number<=71?"L":e.number>=89&&e.number<=103?"A":String(e.period);
  const pok=!active.periods.size || active.periods.has(p);
  return qok&&fok&&sok&&bok&&gok&&pok;
}

function tile(e){
  const c=e.color||colors[e.category]||"#7d8994";
  return `<button class="tile ${selected===e.number?"selected":""} ${matches(e)?"":"dim"}"
    style="--c:${c}" data-n="${e.number}" title="${e.name} · ${e.number} · ${e.category}">
    <span class="atomic">${e.number}</span><span class="symbol">${e.symbol}</span>
    <span class="ename">${e.name}</span><span class="mass">${e.mass}</span></button>`;
}

function renderTable(){
  document.getElementById("groupnums").innerHTML=Array.from({length:18},(_,i)=>
    `<div class="groupnum">${i+1}</div>`).join("");
  let html="";
  for(let p=1;p<=7;p++){
    for(let g=1;g<=18;g++){
      const e=elements.find(x=>x.period===p&&x.group===g&&
        !((x.number>=58&&x.number<=71)||(x.number>=90&&x.number<=103)));
      html+=e?tile(e):`<div style="grid-column:${g};grid-row:${p}"></div>`;
    }
  }
  document.getElementById("main").innerHTML=html;
  document.getElementById("lanth").innerHTML=elements.filter(e=>e.number>=57&&e.number<=71).map(tile).join("");
  document.getElementById("actin").innerHTML=elements.filter(e=>e.number>=89&&e.number<=103).map(tile).join("");
  document.querySelectorAll(".tile").forEach(b=>b.addEventListener("click",()=>{
    selected=Number(b.dataset.n);renderTable();renderDetails();
  }));
}

function renderDetails(){
  const e=byNo.get(selected),c=e.color||colors[e.category]||"#7d8994";
  const group=(e.number>=57&&e.number<=71)||(e.number>=89&&e.number<=103)?"f-block":e.group;
  const props=[
    ["Atomic number",e.number],["Relative atomic mass",e.mass+" u"],
    ["Group",group],["Period",e.period],["Block",e.block+"-block"],
    ["Physical state",e.state],["Element family",e.category],["Symbol",e.symbol]
  ];
  document.getElementById("details").innerHTML=`
    <div class="detailhero" style="--c:${c}">
      <div class="big-symbol">${e.symbol}</div>
      <div><div class="detail-kicker">ATOMIC NUMBER ${e.number}</div>
        <div class="detail-name">${e.name}</div><div class="detail-family">${e.category}</div></div>
    </div>
    <div class="detailprops"><div class="props-head"><b>Element properties</b><span>Selected element</span></div>
      <div class="propgrid">${props.map(p=>`<div class="prop"><span>${p[0]}</span><b>${p[1]}</b></div>`).join("")}</div>
    </div>`;
}

function makeChips(id,values,set){
  const root=document.getElementById(id);
  root.innerHTML=values.map(v=>`<button class="chip" data-v="${v[0]}">${v[1]}</button>`).join("");
  root.querySelectorAll("button").forEach(b=>b.addEventListener("click",()=>{
    const v=b.dataset.v;set.has(v)?set.delete(v):set.add(v);
    b.classList.toggle("active",set.has(v));renderTable();
  }));
}
makeChips("groups",Array.from({length:18},(_,i)=>[String(i+1),String(i+1)]),active.groups);
makeChips("periods",[
  ["1","1"],["2","2"],["3","3"],["4","4"],["5","5"],["6","6"],["7","7"],
  ["L","Lanthanides"],["A","Actinides"]
],active.periods);

[search,family,state,block].forEach(el=>el.addEventListener(el===search?"input":"change",renderTable));
document.getElementById("clear").addEventListener("click",()=>{
  search.value="";family.value="";state.value="";block.value="";
  active.groups.clear();active.periods.clear();
  document.querySelectorAll(".chip.active").forEach(b=>b.classList.remove("active"));
  renderTable();
});
document.getElementById("legend").innerHTML=families.map(f=>
  `<div class="legenditem"><i class="dot" style="background:${colors[f]||"#7d8994"}"></i>${f}</div>`
).join("");
renderTable();renderDetails();
</script>
</body>
</html>
"""

HTML = HTML.replace("__DATA__", DATA).replace("__COLORS__", COLORS)
components.html(HTML, height=1400, scrolling=False)
