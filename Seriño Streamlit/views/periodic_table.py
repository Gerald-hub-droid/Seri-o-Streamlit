"""Interactive periodic table page for The Engineer's Hub."""

import json

import streamlit as st
import streamlit.components.v1 as components

from core.element_data import ELEMENTS, CATEGORY_COLORS
from core.ui import setup_page

setup_page("periodic_table", "Periodic Table", "Explore the 118 chemical elements.", "⚛️", header=False)

# The table is rendered in an isolated component so its controls remain responsive
# without injecting raw HTML into Streamlit's Markdown renderer.
data_json = json.dumps(ELEMENTS, ensure_ascii=False).replace("</", "<\\/")
colors_json = json.dumps(CATEGORY_COLORS)

HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{color-scheme:dark;--bg:#0b151e;--panel:#111f2b;--line:#263a49;--muted:#9aabba;--text:#edf4f8;--accent:#54c6d2}
*{box-sizing:border-box}body{margin:0;background:transparent;color:var(--text);font-family:Inter,Arial,sans-serif}
.shell{width:100%;display:grid;gap:12px}.toolbar{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:8px}
.control,.details{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px;min-width:0}
.control label{display:block;color:var(--muted);font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;margin-bottom:6px}
input,select{width:100%;background:#0c1923;color:var(--text);border:1px solid #344b5b;border-radius:7px;padding:8px;font-size:12px;outline:none}
input:focus,select:focus{border-color:var(--accent)}.filter-row{display:flex;gap:6px;flex-wrap:wrap}.chip{border:1px solid #354b59;background:#172936;color:#cbd8e0;border-radius:20px;padding:6px 9px;font-size:10px;cursor:pointer}.chip.active{background:#17434a;border-color:#50b9c5;color:#eaffff}
.table-wrap{overflow-x:auto;padding:2px 0 8px}.periodic{min-width:900px}.group-head,.period-row,.f-row{display:grid;grid-template-columns:22px repeat(18,minmax(0,1fr));gap:4px;margin-bottom:4px}.axis{display:flex;align-items:center;justify-content:center;color:#91a5b3;font-size:10px}.tile,.empty{min-width:0;min-height:66px;border-radius:7px}.tile{position:relative;border:1px solid color-mix(in srgb,var(--tile),transparent 25%);background:color-mix(in srgb,var(--tile),#0d1b25 78%);color:#f2f7fa;padding:5px 3px;text-align:center;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;transition:.12s}.tile:hover{transform:translateY(-2px);filter:brightness(1.2);z-index:2}.tile.selected{outline:2px solid #fff;outline-offset:1px}.tile.dim{opacity:.15}.num{position:absolute;top:4px;left:5px;font-size:8px;color:#d0dbe2}.sym{font-size:19px;font-weight:800;line-height:1.2}.name{font-size:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}.mass{font-size:7px;color:#b7c5ce}.f-row{margin-top:7px}.f-label{grid-column:1;display:flex;align-items:center;justify-content:flex-end;padding-right:3px;color:var(--muted);font-size:9px}.empty{background:transparent}
.legend{display:flex;flex-wrap:wrap;gap:7px 12px;padding:9px 10px;background:#0e1b25;border:1px solid var(--line);border-radius:9px}.legend-item{display:flex;align-items:center;gap:5px;color:#bdcbd4;font-size:9px}.swatch{width:9px;height:9px;border-radius:3px}
.details{display:grid;grid-template-columns:minmax(230px,.85fr) 1.5fr;gap:14px}.selected{display:flex;align-items:center;gap:12px}.big-symbol{width:72px;height:72px;flex:0 0 72px;border:2px solid var(--tile);background:color-mix(in srgb,var(--tile),#0b1822 78%);border-radius:10px;display:grid;place-items:center;font-size:36px;font-weight:800}.selected h2{font-size:20px;margin:0 0 3px}.sub{font-size:11px;color:var(--muted)}.facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:7px;margin-top:12px}.fact{background:#0c1923;border-radius:7px;padding:8px;min-width:0}.fact small{display:block;color:var(--muted);font-size:9px;margin-bottom:4px}.fact strong{font-size:12px;overflow-wrap:anywhere}.property-title{font-size:12px;font-weight:700;margin:0 0 9px}.props{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}.prop{background:#0c1923;border-radius:7px;padding:8px;min-width:0}.prop small{display:block;color:var(--muted);font-size:9px;margin-bottom:4px}.prop strong{font-size:11px;overflow-wrap:anywhere}.note{font-size:9px;color:var(--muted);margin-top:8px;line-height:1.4}.count{font-size:10px;color:var(--muted);text-align:right;margin-top:-5px}
@media(max-width:760px){.toolbar{grid-template-columns:repeat(2,minmax(0,1fr))}.details{grid-template-columns:1fr}.props{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:420px){.toolbar{grid-template-columns:1fr}.facts{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style></head><body><div class="shell">
<div class="toolbar">
 <div class="control"><label>Search elements</label><input id="search" type="search" placeholder="Name, symbol, or atomic number"></div>
 <div class="control"><label>Classification</label><select id="category"><option value="all">All categories</option></select></div>
 <div class="control"><label>Block</label><select id="block"><option value="all">All blocks</option><option value="s">s-block</option><option value="p">p-block</option><option value="d">d-block</option><option value="f">f-block</option></select></div>
 <div class="control"><label>Period</label><select id="period"><option value="all">All periods</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option></select></div>
 <div class="control"><label>Group</label><select id="group"><option value="all">All groups</option></select></div>
 <div class="control"><label>Element type</label><select id="type"><option value="all">All elements</option><option value="metal">Metals</option><option value="nonmetal">Non-metals</option><option value="metalloid">Metalloids</option></select></div>
 <div class="control"><label>Display</label><select id="display"><option value="category">Category colors</option><option value="block">Block colors</option></select></div>
 <div class="control"><label>Actions</label><button class="chip" id="reset">Reset filters</button></div>
</div>
<div class="count" id="count"></div>
<div class="table-wrap"><div class="periodic"><div class="group-head" id="group-head"></div><div id="main-table"></div><div id="lanthanides"></div><div id="actinides"></div></div></div>
<div class="legend" id="legend"></div>
<div class="details"><section><div id="selected"></div><div class="facts" id="facts"></div></section><section><p class="property-title">Element information</p><div class="props" id="props"></div><p class="note">Atomic masses are standard educational reference values. Bracketed masses indicate representative mass numbers for elements without stable standard atomic weights. Additional laboratory properties are not included in this local dataset.</p></section></div>
</div>
<script>
const DATA=__DATA__, COLORS=__COLORS__;
const BLOCK_COLORS={s:'#d99a62',p:'#7bb6a9',d:'#7da9cf',f:'#c58eaf'};
const byNumber=new Map(DATA.map(e=>[e.number,e]));let selected=6;
const $=id=>document.getElementById(id);
const categories=[...new Set(DATA.map(e=>e.category))];
categories.forEach(c=>{let o=document.createElement('option');o.value=c;o.textContent=c;$('category').appendChild(o)});
for(let g=1;g<=18;g++){let o=document.createElement('option');o.value=g;o.textContent=`Group ${g}`;$('group').appendChild(o)}
function filters(){return {q:$('search').value.trim().toLowerCase(),category:$('category').value,block:$('block').value,period:$('period').value,group:$('group').value,type:$('type').value}}
function matches(e){let f=filters();if(f.q&&!`${e.name} ${e.symbol} ${e.number}`.toLowerCase().includes(f.q))return false;if(f.category!=='all'&&e.category!==f.category)return false;if(f.block!=='all'&&e.block!==f.block)return false;if(f.period!=='all'&&String(e.period)!==f.period)return false;if(f.group!=='all'&&String(e.group)!==f.group)return false;if(f.type==='metal'&&!e.is_metal)return false;if(f.type==='nonmetal'&&(e.is_metal||e.category==='Metalloid'))return false;if(f.type==='metalloid'&&e.category!=='Metalloid')return false;return true}
function tileColor(e){return $('display').value==='block'?BLOCK_COLORS[e.block]:e.color}
function makeTile(e){let b=document.createElement('button');b.className='tile'+(e.number===selected?' selected':'')+(!matches(e)?' dim':'');b.style.setProperty('--tile',tileColor(e));b.title=`${e.number} · ${e.name} · ${e.mass} u`;b.innerHTML=`<span class="num">${e.number}</span><span class="sym">${e.symbol}</span><span class="name">${e.name}</span><span class="mass">${e.mass}</span>`;b.addEventListener('click',()=>{selected=e.number;render()});return b}
function empty(){let d=document.createElement('div');d.className='empty';return d}
function renderRow(rowNo,label){let row=document.createElement('div');row.className='period-row';let ax=document.createElement('span');ax.className='axis';ax.textContent=label;row.appendChild(ax);for(let c=1;c<=18;c++){let e=DATA.find(x=>x.row===rowNo&&x.column===c);row.appendChild(e?makeTile(e):empty())}return row}
function renderFBlock(id,rowNo,label){let root=$(id);root.innerHTML='';let row=document.createElement('div');row.className='f-row';let title=document.createElement('span');title.className='f-label';title.textContent=label;row.appendChild(title);for(let c=1;c<=18;c++){let e=DATA.find(x=>x.row===rowNo&&x.column===c);row.appendChild(e?makeTile(e):empty())}root.appendChild(row)}
function renderTable(){let head=$('group-head');head.innerHTML='<span class="axis"></span>';for(let g=1;g<=18;g++){let x=document.createElement('span');x.className='axis';x.textContent=g;head.appendChild(x)}let main=$('main-table');main.innerHTML='';for(let p=1;p<=7;p++)main.appendChild(renderRow(p,p));renderFBlock('lanthanides',8,'Lanthanides');renderFBlock('actinides',9,'Actinides');let visible=DATA.filter(matches).length;$('count').textContent=`Showing ${visible} of 118 elements`}
function renderLegend(){let entries=$('legend');entries.innerHTML='';Object.entries(COLORS).forEach(([name,color])=>{let item=document.createElement('span');item.className='legend-item';item.innerHTML=`<i class="swatch" style="background:${color}"></i>${name}`;entries.appendChild(item)})}
function renderDetails(){let e=byNumber.get(selected);let color=tileColor(e);$('selected').innerHTML=`<div class="selected"><div class="big-symbol" style="--tile:${color}">${e.symbol}</div><div><h2>${e.name}</h2><div class="sub">${e.category} · ${e.block}-block</div></div></div>`;$('facts').innerHTML=[['Atomic number',e.number],['Relative atomic mass',`${e.mass} u`],['Group',e.group],['Period',e.period]].map(([a,b])=>`<div class="fact"><small>${a}</small><strong>${b}</strong></div>`).join('');$('props').innerHTML=[['Symbol',e.symbol],['Category',e.category],['Block',`${e.block}-block`],['Metal classification',e.is_metal?'Metal':'Non-metal / metalloid'],['Table position',`Period ${e.period}, group ${e.group}`],['Atomic number',e.number]].map(([a,b])=>`<div class="prop"><small>${a}</small><strong>${b}</strong></div>`).join('')}
function render(){renderTable();renderDetails()}
['search','category','block','period','group','type','display'].forEach(id=>$(id).addEventListener(id==='search'?'input':'change',render));$('reset').addEventListener('click',()=>{['search'].forEach(id=>$(id).value='');['category','block','period','group','type'].forEach(id=>$(id).value='all');$('display').value='category';render()});
renderLegend();render();
</script></body></html>"""

HTML = HTML.replace("__DATA__", data_json).replace("__COLORS__", colors_json)
components.html(HTML, height=930, scrolling=True)
