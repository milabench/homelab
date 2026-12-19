#!/usr/bin/env python
"""Build the GitHub Pages site from an exported run (runs/<run>) and the update notes (updates/*.toml).

    python report/report.py runs/<run>                    # runs/<run>/report/report.json from the data
    python report/build_site.py runs/<run> --out docs     # docs/: the site

One page per entry of the sidebar (SITE below), all in one folder so every page links the same media under gallery/:

  Updates                index.html: what was measured, and the new-model updates (update-<slug>.html each)
  LLM                    the leaderboard; Serving, Agents, Embedding, Multi Modality (Image), Fine Tuning
  Asset Generation       an overview of every generation model; Image, Video, Audio
  OCR, Text To Speech, Speech to Text

Stdlib only (Python 3.11+, tomllib); Pillow and ffmpeg only when media must be converted (not for an exported run).
"""

from __future__ import annotations

import argparse
import datetime
import glob
import html
import json
import os
import re
import sys
import tomllib
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import report_html as rh  # noqa: E402

ROOT = os.path.dirname(HERE)

# the sidebar: (page stem, title, the parts it shows, children); a part is a report_html.page part, "gallery:<kind>"
# (report_html.gallery's pieces) or "build:<name>" (built here)
REPO = "https://github.com/milabench/homelab"
SITE_NAME = "Homelab benchmarks"
PAGES_URL = "https://milabench.github.io/homelab/"

SITE = [
    ("index", "Updates", ["build:updates"], []),
    ("llm", "LLM", ["leaderboard"], [
        ("llm-serving", "Serving", ["charts", "release", "case:longctx", "case:batch", "thinking", "llm_tables_core", "llm_baselines"]),
        ("llm-agents", "Agents", ["agentq", "swe", "tb", "agent_timing", "timing", "case:toolcall"]),
        ("llm-embedding", "Embedding", ["case:embed"]),
        ("llm-vision", "Multi Modality (Image)", ["case:vision"]),
        ("llm-finetune", "Fine Tuning", ["case:finetune"]),
        ("llm-hardware", "Hardware", ["build:hardware", "build:hw:embed", "build:hw:finetune"]),
        ("llm-stacks", "Serving Stacks", ["build:stacks"]),
    ]),
    ("generation", "Asset Generation", ["build:generation"], [
        ("generation-image", "Image", ["gallery:image", "case:edit", "case:upscale", "case:3d"]),
        ("generation-video", "Video", ["gallery:video"]),
        ("generation-audio", "Audio", ["gallery:audio"]),
        ("generation-hardware", "Hardware", ["build:hw:generation"]),
    ]),
    ("ocr", "OCR", ["case:ocr"], [("ocr-hardware", "Hardware", ["build:hw:ocr"])]),
    ("tts", "Text To Speech", ["case:tts"], [("tts-hardware", "Hardware", ["build:hw:tts"])]),
    ("stt", "Speech to Text", ["build:stt"], [("stt-hardware", "Hardware", ["build:hw:stt"])]),
]
# the pages that moved: a redirect keeps their old links working
MOVED = {"hardware": "llm-hardware", "stacks": "llm-stacks"}
# each domain's hardware comparison (compare.DOMAINS): (page key, title)
DOMAIN_TITLES = {"generation": "Asset Generation", "ocr": "OCR", "tts": "Text To Speech", "stt": "Speech to Text",
                 "embed": "Embedding", "finetune": "Fine Tuning"}

EXTRA_CSS = """
body{margin:0}
main{width:100%;box-sizing:border-box;min-width:0}
h1,h2,h3,h4{scroll-margin-top:64px}
a.anchor{margin-left:.35em;color:var(--muted);text-decoration:none;font-weight:400;opacity:0;transition:opacity .15s}
h1:hover>a.anchor,h2:hover>a.anchor,h3:hover>a.anchor,h4:hover>a.anchor,a.anchor:focus{opacity:1}
:target{animation:hlflash 1.6s ease-out}@keyframes hlflash{from{background:color-mix(in srgb,var(--accent) 22%,transparent)}}  /* a grid item with auto margins shrinks to its content: every page takes the full column (up to 1500px) */
header.top{position:sticky;top:0;z-index:5;height:48px;display:flex;align-items:center;gap:12px;padding:0 16px 0 20px;
  background:var(--header);color:var(--header-fg);box-shadow:0 0 4px rgba(0,0,0,.1),0 4px 8px rgba(0,0,0,.2)}
header.top a{color:inherit;text-decoration:none}
header.top .site{font:500 18px/1 var(--font-body);white-space:nowrap}
header.top .page{font:400 18px/1 var(--font-body);opacity:.7;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
header.top .grow{flex:1}
header.top button.theme{background:none;border:0;color:inherit;cursor:pointer;padding:6px;border-radius:50%;display:flex}
header.top button.theme:hover,header.top a.gh:hover{opacity:.75}
header.top a.gh{display:flex;align-items:center;gap:8px;font-size:13px;white-space:nowrap}
:root:not([data-theme="dark"]) header.top .moon,:root[data-theme="dark"] header.top .sun{display:none}
@media (prefers-color-scheme: dark){:root:not([data-theme]) header.top .moon{display:inline}:root:not([data-theme]) header.top .sun{display:none}}
@media (max-width:700px){header.top .page,header.top a.gh span{display:none}}
.layout{display:grid;grid-template-columns:250px minmax(0,1fr) 230px;min-height:calc(100vh - 48px)}
aside.pick{position:sticky;top:48px;height:calc(100vh - 48px);overflow-y:auto;box-sizing:border-box;padding:24px 14px;font-size:12.8px}
aside.pick .title{font:700 12.8px var(--font-body)}aside.pick .sub2{color:var(--muted);font-size:11.5px;margin:2px 0 10px}
aside.pick input{width:100%;box-sizing:border-box;font:12.8px var(--font-body);padding:5px 8px;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg);color:var(--fg)}
aside.pick .row{display:flex;justify-content:space-between;align-items:center;gap:6px;margin:8px 0 2px;overflow-wrap:anywhere}
aside.pick .filter{display:grid;gap:6px;padding-bottom:14px;margin-bottom:14px;border-bottom:1px solid var(--line)}
aside.pick .filter .sub2{margin-bottom:2px}aside.pick .filter label{display:grid;gap:3px;color:var(--muted)}
aside.pick .filter label.chk{display:flex;align-items:center;gap:6px}aside.pick .filter label.chk input{width:auto}
aside.pick .filter input[type=range]{padding:0;border:0}aside.pick .filter .qv{color:var(--fg);font-weight:600}
aside.pick .filter button{justify-self:start}aside.pick .filter.on{border-bottom-color:var(--run)}
aside.pick .filter.on .title{color:var(--run)}
aside.pick .cur{color:var(--run)}aside.pick .count{color:var(--muted);font-size:11px;margin-bottom:6px}
aside.pick ul{list-style:none;margin:0;padding:0}
aside.pick button{font:12.8px var(--font-body);color:var(--fg);background:none;border:0;border-radius:4px;padding:3px 6px;cursor:pointer;text-align:left;width:100%;overflow-wrap:anywhere}
aside.pick button:hover{background:color-mix(in srgb,var(--accent) 8%,transparent)}
aside.pick button.on{background:color-mix(in srgb,var(--run) 22%,transparent);font-weight:600}
aside.pick button.clear{width:auto;white-space:nowrap;flex:none;color:var(--muted);border:1px solid var(--line);padding:1px 8px}
aside.side{position:sticky;top:48px;height:calc(100vh - 48px);overflow-y:auto;box-sizing:border-box;padding:24px 12px 24px 20px;font-size:14px}
aside.side .repo{margin-top:22px;padding-top:14px;border-top:1px solid var(--line);display:grid;gap:10px}aside.side .repo a.issue{display:block;text-align:center;padding:7px 10px;border-radius:2px;border:1px solid var(--accent);color:var(--accent);font-weight:500;font-size:12.8px;text-decoration:none}aside.side .repo a.issue:hover{background:var(--accent);color:#fff}
aside.side ul{list-style:none;margin:0;padding:0}aside.side li{margin:0}
aside.side a{display:block;color:var(--fg);text-decoration:none;padding:3px 0;transition:color .125s}
aside.side a:hover{color:var(--accent)}
aside.side a.here{color:var(--accent)}
aside.side > nav > ul > li{margin-top:12px}aside.side > nav > ul > li > a{font-weight:700}
aside.side ul ul{margin:2px 0 0;padding-left:12px}
aside.side ul ul a{color:var(--muted)}aside.side ul ul a:hover,aside.side ul ul a.here{color:var(--accent)}
aside.side a.empty{opacity:.55}
@media (max-width:1250px){.layout{grid-template-columns:236px minmax(0,1fr)}aside.pick{display:none}}
@media (max-width:900px){.layout{grid-template-columns:1fr}aside.side{position:static;height:auto;border-bottom:1px solid var(--line)}}
a{color:var(--accent);text-decoration:none}main a:hover{text-decoration:underline}
.tasks{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:10px;margin:12px 0}
.tasks a{display:block;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:10px 14px;color:var(--fg);text-decoration:none}
.tasks a:hover{border-color:var(--accent);text-decoration:none}.tasks a b{font:500 15px var(--font-display)}.tasks a span{display:block;color:var(--muted);font-size:12px;margin-top:2px}
.update-note{background:color-mix(in srgb,#448aff 6%,var(--surface));border:1px solid #448aff;border-left-width:4px;border-radius:var(--radius);box-shadow:0 2px 4px rgba(0,0,0,.05);padding:10px 14px;margin:12px 0}

tr.hl td{background:color-mix(in srgb,var(--run) 16%,transparent)!important}
tr.hl td:first-child{box-shadow:inset 3px 0 var(--run)}
tr.new td{background:color-mix(in srgb,#d6336c 10%,transparent)}
tr.new td:first-child{box-shadow:inset 3px 0 #d6336c}
.newmodels{display:grid;gap:10px;margin:14px 0}.newmodels>div{border-left:3px solid #d6336c;padding:4px 12px}.newmodels b{font-size:15px}.newmodels p{margin:4px 0 0}
.newtag{display:inline-block;font:600 10px/1.6 var(--font-body);padding:0 6px;margin-left:6px;border-radius:8px;color:var(--bg);background:var(--run);vertical-align:1px}
table.board td.left{white-space:nowrap}
table.uc td.model,table.uc th.model{text-align:left}
details.tables{margin-top:36px;border-top:1px solid var(--line);padding-top:4px}
details.tables summary{margin:14px 0 8px}details.tables summary h2{display:inline;margin:0}
h3.tblgroup{font:500 15px var(--font-display);color:var(--muted);margin:26px 0 6px}
footer{margin-top:40px;color:var(--muted);font-size:12px}
"""

# the right sidebar: pick a model, it stands out in every chart (the others fade) and every table of the page; the
# pick follows you from page to page (localStorage) and sits in the URL (?pick=) so a link shares it. vegaEmbed is wrapped right after Vega loads, so every chart
# of the page (report_html's scripts call it later) gets a "pick" parameter and an opacity rule on it.
PICK_JS = r"""<script>(function(){
const PREFIX=/^(?:vllm|toolcall|embed|rerank|longctx|vlm|docparse|tts|voice|batch|ftd?|comfyui|omni|asr|stt|tb2)-/;
function norm(s){s=String(s||'').trim().replace(/^\*\s*/,'').replace(/^homelab-/,'').replace(/^llamacpp-/,'llama.cpp ');
 return s.replace(PREFIX,'');}
window.homelabNorm=norm;
const names=new Set(),views=[];let pick=null;
const ONLY=(window.HOMELAB_ONLY||null)&&window.HOMELAB_ONLY.map(norm),UPDATE=window.HOMELAB_MODE==='update',NEW_COLOR='#d6336c';
// the filter: models released since a month, with a quality score at least q (models with no score stay, unless
// hide); META: each model's release date (d) and leaderboard score (q), by its name in the charts and tables
const META=window.HOMELAB_META||{},F={since:'',q:0,hide:false};
function metaOf(n){if(n in META)return META[n];let best=null;for(const k in META)if((n.startsWith(k+' ')||n.startsWith(k+'.'))&&(!best||k.length>best.length))best=k;return best?META[best]:null;}
function filtering(){return !!(F.since||F.q>0);}
function passes(n){if(!filtering())return true;const m=metaOf(n);if(!m)return true;
 if(F.since&&(!m.d||m.d<F.since))return false;
 if(F.q>0&&(m.q==null?F.hide:m.q<F.q))return false;return true;}
function kept(n){return (!ONLY||ONLY.some(p=>n===p||n.startsWith(p+' ')||n.startsWith(p+'.')))&&passes(n);}
const hitOf=p=>`(datum._m===${p}||indexof(datum._m||'',${p}+' ')===0||indexof(datum._m||'',${p}+'.')===0)`;
const HIT=hitOf('pick');
const NEW=(window.HOMELAB_NEW||[]).map(norm),NEWHIT=NEW.length?'('+NEW.map(m=>hitOf(JSON.stringify(m))).join('||')+')':'false';
const MODEL_FIELDS=new Set(['model','family','_m','name','build','bench']);  // colour fields that name the model itself
function isNew(n){return n!==null&&NEW.some(p=>n===p||n.startsWith(p+' ')||n.startsWith(p+'.'));}
const TEST="pick!==null&&!"+HIT+"&&!datum.frontier";  // the optimal frontier stays in full colour: where the pick lies
function aug(node){if(Array.isArray(node)){node.forEach(aug);return;}if(!node||typeof node!=='object')return;
 const vals=node.data&&node.data.values;
 if(Array.isArray(vals)){for(const r of vals)if(r&&typeof r==='object'){const m=r.model??r.name;if(typeof m==='string')r._m=norm(m);}
  if(ONLY||filtering())node.data.values=vals.filter(r=>!(r&&typeof r==='object'&&'_m' in r)||kept(r._m));
  for(const r of node.data.values)if(r&&r._m&&!('repo' in r))names.add(r._m);}
 if(node.mark&&node.encoding){const e=node.encoding;
  let fadeOld=false;
  if(UPDATE&&NEW.length){const c=e.color,mark=typeof node.mark==='object'?node.mark:{},type=mark.type||node.mark;
   const conds=c&&c.condition?(Array.isArray(c.condition)?c.condition:[c.condition]):[];
   if(c&&c.field&&!MODEL_FIELDS.has(c.field)){
    // coloured by series (users, thinking mode, tier): the colours carry meaning, keep them; the new models get an
    // outline (a thicker line), the others fade
    if(type==='line'||type==='rule'||type==='trail'){if(!e.strokeWidth)e.strokeWidth={condition:{test:NEWHIT,value:3.5},value:mark.strokeWidth??1.5};}
    else if(type!=='text'&&!e.stroke){e.stroke={condition:{test:NEWHIT,value:NEW_COLOR},value:null};
     if(!e.strokeWidth)e.strokeWidth={condition:{test:NEWHIT,value:2.5},value:0};}
    fadeOld=type!=='text';}
   else if(c&&c.field){e.color={...c,condition:[{test:NEWHIT,value:NEW_COLOR},...conds]};}  // coloured by model: theirs
   else if(!c||c.value!==undefined||c.condition){
    e.color={condition:[{test:NEWHIT,value:NEW_COLOR},...conds],value:c&&c.value!==undefined?c.value:(mark.color??mark.fill??'#2a78d6')};}}
  const o=e.opacity;  // the picked model: every other one fades
  if(!o||!o.field){const conds=o&&o.condition?(Array.isArray(o.condition)?o.condition:[o.condition]):[];
   e.opacity={condition:[{test:TEST,value:0.1},...(fadeOld?[{test:'pick===null&&!'+NEWHIT,value:0.35}]:[]),...conds],
    value:o&&o.value!=null?o.value:(node.mark.opacity??1)};}}
 for(const k of ['layer','hconcat','vconcat','concat','spec'])if(node[k])aug(node[k]);}
if(window.vegaEmbed&&!window.vegaEmbed.picked){const orig=window.vegaEmbed;
 window.vegaEmbed=function(el,spec,opts){try{spec=JSON.parse(JSON.stringify(spec));aug(spec);
   spec.params=[...(spec.params||[]),{name:'pick',value:pick}];}catch(e){}
  return orig(el,spec,opts).then(r=>{views.push(r.view);schedule();return r;});};
 window.vegaEmbed.picked=true;}
function cellName(tr){if(tr.closest('table.nopick'))return null;const board=tr.closest('table.board');const td=tr.querySelector('td.model')||(board?tr.children[1]:tr.querySelector('td'));if(!td)return null;
 const first=[...td.childNodes].find(n=>n.nodeType===3?n.textContent.trim():!(n.classList&&(n.classList.contains('desc')||n.classList.contains('lic')||n.classList.contains('newtag'))));
 const t=first?first.textContent.trim():'';return t&&!/^\d+$/.test(t)?norm(t):null;}
function match(n){return pick!==null&&n!==null&&(n===pick||n.startsWith(pick+' ')||n.startsWith(pick+'.')||n.startsWith(pick+' ·'));}
function rows(){for(const tr of document.querySelectorAll('main tr')){const n=cellName(tr);tr.classList.toggle('hl',match(n));if(UPDATE)tr.classList.toggle('new',isNew(n));
  if((ONLY||filtering()||tr.dataset.filtered)&&n!==null&&tr.querySelector('td')){const k=kept(n);tr.style.display=k?'':'none';
   if(k)delete tr.dataset.filtered;else tr.dataset.filtered=1;}}}
function apply(){for(const v of views){try{v.signal('pick',pick).runAsync();}catch(e){}}
 rows();
 for(const b of document.querySelectorAll('aside.pick button[data-m]'))b.classList.toggle('on',b.dataset.m===pick);
 const cur=document.querySelector('aside.pick .cur');if(cur)cur.textContent=pick||'none';}
function set(m){pick=m;try{m?localStorage.setItem('homelab-pick',m):localStorage.removeItem('homelab-pick');}catch(e){}
 try{const u=new URL(location.href);m?u.searchParams.set('pick',m):u.searchParams.delete('pick');history.replaceState(history.state,'',u);}catch(e){}  // ?pick= in the URL: a shareable link
 apply();}
function list(){const box=document.querySelector('aside.pick ul');if(!box)return;
 for(const tr of document.querySelectorAll('main tr')){const n=cellName(tr);if(n&&n.length>2&&tr.querySelector('td')&&kept(n))names.add(n);}
 const q=(document.querySelector('aside.pick input')||{}).value||'';
 const PASS=/^(single|fill\d+k|conc\d+(-\d+k)?|ctx\d+k(-\d+)?|ruler|quality)$/;
 const all=[...names].filter(n=>!/\s\((thinking|on|off)\)$/.test(n)&&!PASS.test(n)).sort();
 box.innerHTML=all.filter(n=>n.includes(q.toLowerCase())).map(n=>`<li><button type=button data-m="${n.replace(/"/g,'&quot;')}">${n.replace(/&/g,'&amp;').replace(/</g,'&lt;')}</button></li>`).join('');
 document.querySelector('aside.pick .count').textContent=all.length+' models on this page';
 for(const b of box.querySelectorAll('button'))b.addEventListener('click',()=>set(pick===b.dataset.m?null:b.dataset.m));apply();}
let t=null;function schedule(){clearTimeout(t);t=setTimeout(list,150);}
(function(){const u=new URLSearchParams(location.search);let saved={};  // before the first chart draws
 try{saved=JSON.parse(localStorage.getItem('homelab-filter')||'{}');}catch(e){}
 F.since=u.get('since')??saved.since??'';F.q=+(u.get('q')??saved.q??0)||0;F.hide=(u.get('hide')??(saved.hide?'1':''))==='1';})();
function filterInit(){const box=document.querySelector('aside.pick .filter');if(!box)return;
 const since=box.querySelector('input[type=month]'),q=box.querySelector('input[type=range]'),qv=box.querySelector('.qv'),
  hide=box.querySelector('input[type=checkbox]'),reset=box.querySelector('button');
 const show=()=>{since.value=F.since;q.value=F.q;qv.textContent=F.q>0?'≥ '+F.q:'any';hide.checked=F.hide;hide.disabled=!(F.q>0);
  box.classList.toggle('on',filtering());};
 const changed=()=>{try{localStorage.setItem('homelab-filter',JSON.stringify(F));}catch(e){}
  try{const url=new URL(location.href);for(const[k,v]of[['since',F.since],['q',F.q>0?F.q:''],['hide',F.hide&&F.q>0?'1':'']])v?url.searchParams.set(k,v):url.searchParams.delete(k);
   history.replaceState(history.state,'',url);}catch(e){}
  show();names.clear();window.dispatchEvent(new Event('homelab-filter'));rows();schedule();};
 since.addEventListener('change',()=>{F.since=since.value;changed();});
 q.addEventListener('input',()=>{F.q=+q.value;qv.textContent=F.q>0?'≥ '+F.q:'any';});
 q.addEventListener('change',()=>{F.q=+q.value;changed();});
 hide.addEventListener('change',()=>{F.hide=hide.checked;changed();});
 reset.addEventListener('click',()=>{F.since='';F.q=0;F.hide=false;changed();});
 show();}
function init(){filterInit();const q=new URLSearchParams(location.search).get('pick');
 try{pick=q??localStorage.getItem('homelab-pick');}catch(e){pick=q;}
 if(pick)pick=norm(pick);
 if(pick&&!q&&ONLY&&!kept(pick))pick=null;  // a model picked on another page that this page leaves out: no fade
 const inp=document.querySelector('aside.pick input');if(inp)inp.addEventListener('input',list);
 const clr=document.querySelector('aside.pick .clear');if(clr)clr.addEventListener('click',()=>set(null));
 const reveal=()=>{const id=decodeURIComponent(location.hash.slice(1));const el=id&&document.getElementById(id);if(!el)return;
  for(let d=el.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))d.open=true;
  setTimeout(()=>el.scrollIntoView(),60);};
 addEventListener('hashchange',reveal);addEventListener('load',()=>setTimeout(reveal,300));
 list();new MutationObserver(rows).observe(document.querySelector('table.board tbody')||document.createElement('i'),{childList:true});
 // charts take their width from the page once drawn: draw them again at the column's final width
 const fit=()=>window.dispatchEvent(new Event('resize'));
 window.addEventListener('load',()=>setTimeout(fit,50));
 if(window.ResizeObserver){let w=0;new ResizeObserver(es=>{const x=Math.round(es[0].contentRect.width);if(x!==w){w=x;clearTimeout(window._fitT);window._fitT=setTimeout(fit,100);}})
  .observe(document.querySelector('main'));}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();</script>"""

PICK_ASIDE = ("<aside class=pick><div class=filter><div class=title>Filter the models</div>"
              "<div class=sub2>every chart and table of every page</div>"
              "<label>released since <input type=month aria-label='released since'></label>"
              "<label>quality <b class=qv>any</b><input type=range min=0 max=100 step=5 value=0 aria-label='minimum quality'></label>"
              "<label class=chk><input type=checkbox> hide models with no quality score</label>"
              "<button type=button class=clear>reset</button></div>"
              "<div class=title>Highlight a model</div><div class=sub2>in every chart and table; "
              "it stays on as you change page</div><input type=search placeholder='filter…' aria-label='filter models'>"
              "<div class=row><span>picked: <b class=cur>none</b></span><button type=button class=clear>clear</button></div>"
              "<div class=count></div><ul></ul></aside>")

# pages whose charts come first, their tables folded away at the end (the numbers, for who wants them)
PLOTS_FIRST = {"llm-serving", "llm-agents", "llm-embedding", "llm-vision", "ocr"}
TABLE = re.compile(r"(?:<h([23])[^>]*>[^<]*</h\1>\s*)?(?:<p class=sub>[^<]*</p>\s*)?<div class=wrap><table.*?</table></div>"
                   r"(?:\s*<div class=note>.*?</div>)?", re.S)
HEADING = re.compile(r"^\s*(?:<script[^>]*>.*?</script>\s*)*<h[23]", re.S)


def plots_first(sections: list[tuple[str, str]]) -> str:
    """Each section's charts in order, then its tables (with their heading and note) in one folded block."""
    plots, tables = [], []
    for title, part in sections:
        found = [m.group(0) for m in TABLE.finditer(part)]
        rest = TABLE.sub("", part)
        if "class=vega" in rest or "<figure" in rest:
            plots.append(rest if HEADING.match(rest) else f"<h2>{esc(title)}</h2>" + rest)
        else:
            plots.append(rest)  # scripts and notes only: kept (a chart elsewhere may need its script)
        if found:
            tables.append(f"<h3 class=tblgroup>{esc(title)}</h3>" + "".join(found))
    if tables:
        n = sum(t.count("<table") for t in tables)
        plots.append(f"<details class=tables><summary><h2>Tables</h2> <span class=sub>the numbers behind the charts, "
                     f"{n} table{'s' if n > 1 else ''}</span></summary>" + "".join(tables) + "</details>")
    return "\n".join(plots)


GEN_KINDS = [("image", "Image", "image"), ("video", "Video", "clip"), ("audio", "Audio", "clip"), ("other", "Other", "item")]
MEDIA_CASES = [("edit", "Image editing", "image"), ("upscale", "Upscaling", "image"), ("3d", "3D assets", "asset")]


def esc(v) -> str:
    return html.escape(str(v))


def short(bench: str) -> str:
    return bench.replace("homelab-", "")


def board_name(bench: str) -> str:
    return short(bench).replace("vllm-", "").replace("llamacpp-", "llama.cpp ")


def dedupe_vega(page: str) -> str:
    """Vega's script once per page: the first copy stays."""
    first = page.find(rh.VEGA)
    if first < 0:
        return page
    head, tail = page[:first + len(rh.VEGA)], page[first + len(rh.VEGA):]
    return head + tail.replace(rh.VEGA, "")


def sidebar(here: str, ctx: dict, updates: list[dict], filled: set[str]) -> str:
    def link(stem, title):
        cls = " ".join(c for c in ("here" if stem == here else "", "" if stem in filled else "empty") if c)
        return f"<a href='{esc(stem)}.html'" + (f" class='{cls}'" if cls else "") + f">{esc(title)}</a>"

    out = ["<aside class=side><nav><ul>"]
    for stem, title, _, children in SITE:
        subs = [(f"update-{u['slug']}", u["label"]) for u in updates] if stem == "index" else [(s, t) for s, t, _ in children]
        out.append("<li>" + link(stem, title))
        if subs:
            out.append("<ul>" + "".join(f"<li>{link(s, t)}</li>" for s, t in subs) + "</ul>")
        out.append("</li>")
    issue = f"{REPO}/issues/new?" + urllib.parse.urlencode(
        {"title": "", "body": f"Page: {PAGES_URL}{here}.html\n\nWhat I noticed / what I suggest:\n"})
    out.append("</ul></nav><div class=repo>"
               f"<a class=issue href='{esc(issue)}' target=_blank rel=noopener>Report an issue or suggest a model</a>"
               "</div>")
    return "".join(out) + "</aside>"


HEADING_TAG = re.compile(r"<h([1-4])((?:\s[^>]*)?)>(.*?)</h\1>", re.S)


def permalinks(body: str) -> str:
    """Every heading gets an id (from its text, unique on the page) and a # link to itself, to share a section."""
    seen = {}

    def one(m):
        level, attrs, inner = m.groups()
        found = re.search(r"\bid=['\"]?([\w-]+)", attrs)
        if found:
            hid = found[1]
        else:
            text = html.unescape(re.sub(r"<[^>]+>", " ", inner))
            hid = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "section"
            n = seen.get(hid, 0)
            seen[hid] = n + 1
            hid = f"{hid}-{n + 1}" if n else hid
            attrs += f" id='{hid}'"
        return f"<h{level}{attrs}>{inner}<a class=anchor href='#{hid}' aria-label='link to this section'>#</a></h{level}>"
    pieces = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", body, flags=re.S)  # headings in JS strings: left alone
    return "".join(x if i % 2 else HEADING_TAG.sub(one, x) for i, x in enumerate(pieces))


GITHUB_ICON = ("<svg viewBox='0 0 16 16' width=20 height=20 aria-hidden=true><path fill=currentColor d='M8 0C3.58 0 0 3.58 0 "
               "8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48"
               "-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78"
               "-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27"
               ".68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75"
               "-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8"
               "-8-8z'/></svg>")
# the theme follows the system until the header's button picks one (kept in localStorage); set before the first paint
THEME_HEAD = ("<script>try{const t=localStorage.getItem('homelab-theme');if(t)document.documentElement.dataset.theme=t;}catch(e){}"
              "</script>")
THEME_BTN = ("<button type=button class=theme aria-label='Switch light/dark' title='Switch light/dark' onclick=\"(()=>{"
             "const d=document.documentElement,dark=d.dataset.theme?d.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches,"
             "t=dark?'light':'dark';d.dataset.theme=t;try{localStorage.setItem('homelab-theme',t)}catch(e){}})()\">"
             "<svg class=sun viewBox='0 0 24 24' width=22 height=22><path fill=currentColor d='M12 8a4 4 0 0 0-4 4 4 4 0 0 0 4 4 4 4 0 0 0 4-4 4 4 0 0 0-4-4m0 10a6 6 0 0 1-6-6 6 6 0 0 1 6-6 6 6 0 0 1 6 6 6 6 0 0 1-6 6m8-9.31V4h-4.69L12 .69 8.69 4H4v4.69L.69 12 4 15.31V20h4.69L12 23.31 15.31 20H20v-4.69L23.31 12z'/></svg>"
             "<svg class=moon viewBox='0 0 24 24' width=22 height=22><path fill=currentColor d='M12 18c-.89 0-1.74-.2-2.5-.55C11.56 16.5 13 14.42 13 12s-1.44-4.5-3.5-5.45C10.26 6.2 11.11 6 12 6a6 6 0 0 1 6 6 6 6 0 0 1-6 6m8-9.31V4h-4.69L12 .69 8.69 4H4v4.69L.69 12 4 15.31V20h4.69L12 23.31 15.31 20H20v-4.69L23.31 12z'/></svg>"
             "</button>")


def header(title: str) -> str:
    name = title.removesuffix(f" — {SITE_NAME}")
    page = "" if name == SITE_NAME else f"<span class=page>{esc(name)}</span>"
    return (f"<header class=top><a class=site href='index.html'>{SITE_NAME}</a>{page}<span class=grow></span>{THEME_BTN}"
            f"<a class=gh href='{REPO}' target=_blank rel=noopener>{GITHUB_ICON}<span>milabench/homelab</span></a></header>")


def document(title: str, body: str, side: str, extra: str = "") -> str:
    body = permalinks(dedupe_vega(body))
    at = body.find(rh.VEGA)
    pick = META_JS + PICK_JS
    body = body[:at + len(rh.VEGA)] + pick + body[at + len(rh.VEGA):] if at >= 0 else body + pick
    return ("<!DOCTYPE html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{esc(title)}</title>{THEME_HEAD}{rh.FONTS}<style>{rh.CSS}{EXTRA_CSS}</style></head><body>{header(title)}<div class=layout>"
            + side + "<main>" + extra + body
            + "<footer>Generated by <code>report/build_site.py</code> from the run data in this repository. "
              "How to reproduce: see the README.</footer></main>" + PICK_ASIDE + "</div></body></html>\n")


META_JS = ""  # window.HOMELAB_META (model_meta), set by main


def norm(name: str) -> str:
    """The name a model goes by in the charts and tables: PICK_JS's norm()"""
    s = re.sub(r"^\*\s*", "", name.strip()).removeprefix("homelab-")
    s = "llama.cpp " + s[len("llamacpp-"):] if s.startswith("llamacpp-") else s
    return re.sub(r"^(?:vllm|toolcall|embed|rerank|longctx|vlm|docparse|tts|voice|batch|ftd?|comfyui|omni|asr|stt|tb2)-",
                  "", s)


def model_meta(ctx: dict, rows: list[dict]) -> dict:
    """{name: {"d": its release month, "q": its leaderboard score}}: what the filter tests. Every LLM deployment of
    the leaderboard, and every other benchmark with a release date (no score)."""
    import config_dates
    try:
        known = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "release_dates.json")))
    except (OSError, ValueError):
        known = {}
    config = config_dates.release_dates()
    meta = {}
    for b in {rh.split(r["bench"])[0] for r in rows}:
        if b in config and config[b].get("date"):
            meta[norm(b)] = {"d": config[b]["date"][:7], "q": None}
    for m in ctx["models"]:
        got, scored = rh.release_date(m, config, known), rh.best_mode(m, ctx["weights"])
        meta[norm(m["bench"])] = {"d": got["date"][:7] if got else None,
                                  "q": round(scored[1], 1) if scored else None}
    return meta


WEEK_FILE = re.compile(r"^(\d{4})-W(\d{2})$")


def load_updates(folder: str) -> list[dict]:
    """updates/<YYYY>-W<ww>.toml: one update per ISO week the suite changed, its new models as [[model]] tables."""
    out = []
    for path in sorted(glob.glob(os.path.join(folder, "*.toml"))):
        stem = os.path.splitext(os.path.basename(path))[0]
        if not (m := WEEK_FILE.match(stem)):
            sys.exit(f"{path}: name it <year>-W<week>.toml, the ISO week of the update (e.g. 2026-W49.toml)")
        year, week = int(m[1]), int(m[2])
        with open(path, "rb") as f:
            u = tomllib.load(f)
        monday = datetime.date.fromisocalendar(year, week, 1)
        sunday = monday + datetime.timedelta(days=6)
        u["slug"] = stem.lower()
        u["year"], u["week"], u["monday"], u["sunday"] = year, week, monday, sunday
        days = (f"{monday:%b} {monday.day}–{sunday.day}" if monday.month == sunday.month
                else f"{monday:%b} {monday.day} – {sunday:%b} {sunday.day}")
        u["label"] = f"Week {week} · {days}"
        u["heading"] = f"Week {week}, {year} ({days})"
        u["new"] = list(u.get("model") or [])
        for i, nm in enumerate(u["new"]):
            nm["benches"] = list(nm.get("benchmarks") or [])
            if not nm.get("title") or not nm["benches"]:
                sys.exit(f"{path}: [[model]] #{i + 1} needs a title and benchmarks")
        u["models"] = [b for nm in u["new"] for b in nm["benches"]]
        if not u["models"] and not u.get("summary"):
            sys.exit(f"{path}: no [[model]] and no summary: nothing to report")
        out.append(u)
    out.sort(key=lambda u: (u["year"], u["week"]), reverse=True)
    return out


def mini_header(ctx: dict, title: str, compares: bool = False) -> str:
    """The page's heading and where its numbers come from: the machine the site shows, or, on a comparison page,
    every measured machine with its run"""
    if compares and ctx.get("measured"):
        src = "Compares " + " · ".join(f"<span title='{esc(m['name'])}'>{esc(m['short'])}</span> run <code>"
                                       f"{esc(m['data']['run'])}</code>" for m in ctx["measured"])
    else:
        src = sources(ctx)
    return f"<h1>{esc(title)}</h1><div class=sub>{src} · updated {esc(ctx['updated'])}</div>"


def sources(ctx: dict) -> str:
    """Where a page's numbers come from: throughput, latency and energy from the site's machine; quality scores
    from whichever machine ran them (a model's score does not depend on the hardware)"""
    q = ctx.get("quality_machines") or []
    return (f"Throughput on {ctx['machine']} · run <code>{esc(ctx['run'])}</code>"
            + (f" · quality from {esc(' and '.join(q))}" if q else ""))


def updates_page(ctx: dict, rows: list[dict], updates: list[dict]) -> str:
    h = ["<h1>Homelab benchmarks</h1>",
         f"<div class=sub>{sources(ctx)} · updated {esc(ctx['updated'])}</div>",
         "<h2>Updates</h2>"]
    if updates:
        h.append("<p class=sub>One update per week the suite changed: the models added that week, against the "
                 "leaderboard's top 5.</p>")
        h.append("<div class=tasks>" + "".join(
            f"<a href='update-{esc(u['slug'])}.html'><b>{esc(u['heading'])}</b><span>"
            + esc(", ".join(nm["title"] for nm in u["new"]) or u.get("title") or "suite changes")
            + "</span></a>" for u in updates) + "</div>")
    else:
        h.append("<p class=sub>No update yet.</p>")
    return "\n".join(h)


def generation_overview(rows: list[dict]) -> str:
    """Every generation model, one table per kind, fastest first: the asset-generation leaderboard."""
    pages = {"image": "generation-image", "video": "generation-video", "audio": "generation-audio",
             "edit": "generation-image", "upscale": "generation-image", "3d": "generation-image"}
    groups = {}
    for kind, r in getattr(rh.gallery, "catalog", []):
        groups.setdefault(kind, []).append(r)
    for case, _, _ in MEDIA_CASES:
        found = [r for r in rows if rh.use_case(r) == case and "." not in r["bench"]]
        if found:
            groups[case] = found
    seen = {}
    h = []
    for kind, title, unit in GEN_KINDS + MEDIA_CASES:
        entries = sorted(groups.get(kind, []), key=lambda r: -(r.get("rate_mean") or 0))
        if not entries:
            continue
        numbers = rh.gen_numbers(unit)
        page = pages.get(kind)
        h.append(f"<h2>{esc(title)}" + (f" <a href='{page}.html' style='font-size:12px;font-weight:400'>samples →</a>" if page else "")
                 + "</h2><div class=wrap><table class=uc><tr><th>#</th><th class=model>model</th>"
                 + "".join(f"<th>{esc(n)}</th>" for n, _ in numbers) + "</tr>")
        for i, r in enumerate(entries, 1):
            status = "" if r.get("status") == "ok" else f" <span class=bad>{esc(r.get('status'))}</span>"
            h.append(f"<tr><td>{i}</td><td class=model>{esc(short(r['bench']))}{rh.lic(r['bench'], seen)}{status}"
                     f"{rh.describe_html(r)}</td>" + "".join(f"<td>{v(r)}</td>" for _, v in numbers) + "</tr>")
        h.append("</table></div>")
    if not h:
        return ""
    return ("<div class=note>Every generation model of the run, one table per kind, fastest first. Seconds per output: "
            "one at a time, the run's mean; energy: the GPU's mean power times the seconds per output; peak memory: the "
            "machine's unified memory at its highest. The outputs themselves are on each kind's page.</div>"
            + "\n".join(h) + rh.license_footer(seen))


def stt_section(rows: list[dict]) -> str:
    found = [r for r in rows if r["bench"].startswith(("homelab-asr-", "homelab-stt-")) or "asr" in (r.get("tags") or [])]
    if not found:
        return ""
    h = ["<div class=wrap><table class=uc><tr><th class=model>model</th><th>metric</th><th>rate</th>"
         "<th>peak memory GiB</th><th>power W</th><th>energy kJ</th><th>status</th></tr>"]
    for r in sorted(found, key=lambda r: -(r.get("rate_mean") or 0)):
        h.append(f"<tr><td class=model>{esc(short(r['bench']))}{rh.describe_html(r)}</td><td>{esc(r.get('rate_metric') or '')}</td>"
                 f"<td>{rh.fmt(r.get('rate_mean'), 2)}</td><td>{rh.fmt(r.get('mem_peak_gib'))}</td><td>{rh.fmt(r.get('power_mean_w'))}</td>"
                 f"<td>{rh.fmt((r.get('energy_j') or None) and r['energy_j'] / 1000)}</td>"
                 f"<td class={'ok' if r['status'] == 'ok' else 'bad'}>{esc(r['status'])}</td></tr>")
    h.append("</table></div><div class=note>Transcription speed as the benchmark reports it. No accuracy (word error rate) "
             "yet.</div>")
    return "\n".join(h)


def rank_table(update: dict, ctx: dict, run_dir: str, rows: list[dict]) -> str:
    """The model's measurement per leaderboard criterion, its rank among every model, and the best other model."""
    data = rh.board_data(ctx["models"], ctx["weights"], run_dir, rows)
    mine = [d for d in data if d["bench"] in update["models"]]
    if not mine:
        return ""
    h = ["<h2>At a glance</h2><div class=wrap><table><tr><th>model</th>"
         + "".join(f"<th title='{esc(what)}'>{esc(label)} <span class=unit>{esc(unit)}</span></th>"
                   for _, label, unit, _, _, _, what in rh.BOARD) + "</tr>"]
    for d in mine:
        cells = []
        for key, _, _, up, _, _, _ in rh.BOARD:
            v = d.get(key)
            if v is None:
                cells.append("<td><span class=na>–</span></td>")
                continue
            others = [x for x in data if x.get(key) is not None]
            rank = 1 + sum(1 for x in others if (x[key] > v if up else x[key] < v))
            best = max((x for x in others if x["bench"] not in update["models"]),
                       key=lambda x: x[key] if up else -x[key], default=None)
            vs = (f"<span class=desc>best other: {esc(best['model'].lstrip('* '))} {rh.fmt(best[key], 1)}</span>"
                  if best else "")
            cells.append(f"<td><b>{rh.fmt(v, 2 if key in ('eff', 'solve') else 1)}</b> "
                         f"<span class=sub>#{rank}/{len(others)}</span>{vs}</td>")
        h.append(f"<tr><td>{esc(d['model'])}<span class=newtag>new</span></td>{''.join(cells)}</tr>")
    h.append("</table></div><div class=note>Rank among every model of the run on that criterion (1: best; lower is "
             "better for cost per solve and memory). The LLM leaderboard weighs them together.</div>")
    return "\n".join(h)


def top_models(ctx: dict, run_dir: str, rows: list[dict], n: int = 5) -> list[dict]:
    """The leaderboard's first n at its default weights (the same scoring as report_html's BOARD_JS)."""
    import math
    data = rh.board_data(ctx["models"], ctx["weights"], run_dir, rows)
    rng = {}
    for key, _, _, up, log, _, _ in rh.BOARD:
        v = [math.log(d[key]) if log else d[key] for d in data if d.get(key) and d[key] > 0]
        rng[key] = (min(v), max(v)) if v else (0, 0)

    def overall(d):
        num = den = 0
        for key, _, _, up, log, w, _ in rh.BOARD:
            x = d.get(key)
            if not x or x <= 0 or not w:
                continue
            lo, hi = rng[key]
            t = 1.0 if hi <= lo else ((math.log(x) if log else x) - lo) / (hi - lo)
            num += w * 100 * (t if up else 1 - t)
            den += w
        return num / den if den else -1

    return sorted(data, key=overall, reverse=True)[:n]


def update_page(u: dict, parts: dict, ctx: dict, run_dir: str, rows: list[dict]) -> tuple[str, str]:
    """The week's gist: the models added that week against the leaderboard's top 5, in every chart and table they
    are in (the new models in their own colour), and the use cases they were measured on."""
    in_llm = any(m["bench"] in u["models"] for m in ctx["models"])
    cases = set()
    for r in rows:
        if rh.model_key(r["bench"])[0] in u["models"] or rh.split(r["bench"])[0] in u["models"]:
            if (c := rh.use_case(r)) is not None:
                cases.add(c)
    top = [d for d in top_models(ctx, run_dir, rows, n=5 + len(u["models"])) if d["bench"] not in u["models"]][:5]
    new = [board_name(b) for b in u["models"]]
    only = [d["model"].lstrip("* ") for d in top] + new
    body = [f"<h1>{esc(u['heading'])}" + (f": {esc(u['title'])}" if u.get("title") else "") + "</h1>",
            f"<div class=sub>{sources(ctx)}"
            f" · {len(u['new'])} new model{'' if len(u['new']) == 1 else 's'}</div>"]
    if u.get("summary"):
        body.append("<div class=update-note>" + "".join(f"<p>{esc(p.strip())}</p>" for p in u["summary"].split("\n\n") if p.strip())
                    + "</div>")
    if u["new"]:
        body.append("<h2>New this week</h2><div class=newmodels>" + "".join(
            f"<div><b>{esc(nm['title'])}</b>" + (f" <span class=sub>{esc(nm['tagline'])}</span>" if nm.get("tagline") else "")
            + f"<div class=sub>{', '.join(f'<code>{esc(short(b))}</code>' for b in nm['benches'])}</div>"
            + "".join(f"<p>{esc(p.strip())}</p>" for p in (nm.get("summary") or "").split("\n\n") if p.strip())
            + "</div>" for nm in u["new"]) + "</div>")
    if not u["models"]:
        return "\n".join(body), ""
    body.append(rank_table(u, ctx, run_dir, rows))
    them = "the new model" if len(new) == 1 else "the new models"
    body.append(f"<p class=sub>Below, {them} <b style='color:#d6336c'>in pink</b> against the leaderboard's top 5 "
                f"(default weights: {esc(', '.join(only[:-len(new)]))}). Pick a model on the right to bring it "
                "forward. Every model is on the <a href='llm.html'>LLM</a> pages.</p>")
    if in_llm:
        body += [parts.get(k, "") for k in ("leaderboard", "charts")]
    titles = getattr(rh.page, "case_titles", {})
    found = [(titles.get(key[5:], key[5:]), part) for key, part in parts.items() if key.startswith("case:") and key[5:] in cases]
    if found:
        body.append(plots_first(found))
    js = lambda v: json.dumps(v).replace("</", "<\\/")
    script = f"<script>window.HOMELAB_NEW={js(new)};window.HOMELAB_ONLY={js(only)};window.HOMELAB_MODE='update';</script>"
    return "\n".join(body), script


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("run_dir", nargs="?", help="one exported run (runs/<machine>/<run>) instead of a machine's runs")
    parser.add_argument("--machine", help="hardware/<id>: the pages show its runs, each benchmark from the newest run "
                                          "that measured it (default: the first machine with runs)")
    parser.add_argument("--out", default=os.path.join(ROOT, "docs"))
    parser.add_argument("--updates", default=os.path.join(ROOT, "updates"))
    args = parser.parse_args(argv)
    import compare
    import machines as mc
    machines = compare.load_hardware()
    view_tmp = None
    if args.run_dir:
        run_dir = os.path.abspath(args.run_dir)
        here = next((m for m in machines if run_dir in m["runs"]), None)
        label = os.path.basename(run_dir)
    else:
        here = next((m for m in machines if m["id"] == args.machine), None) if args.machine else \
            next((m for m in machines if m["runs"]), None)
        if not here or not here["runs"]:
            sys.exit(f"no runs for machine {args.machine or '(any)'}: runs/<machine>/<run>/report/report.json")
        # a temporary folder of links, removed at the end: the machine's runs, and the quality scores of the others
        run_dir, _ = mc.build_view(here["runs"], machine=here["short"],
                                   quality_from=[(m["short"], r) for m in machines if m is not here for r in m["runs"]])
        view_tmp = os.path.dirname(run_dir)
        names = [os.path.basename(r) for r in here["runs"]]
        label = names[-1] if len(names) == 1 else f"{len(names)} runs, latest {names[-1]}"
    rows = json.load(open(os.path.join(run_dir, "report", "report.json")))
    import report
    report.use_clock(run_dir)  # log time stamps in the run machine's zone (report_html reads vLLM's too)
    os.makedirs(args.out, exist_ok=True)
    out = os.path.abspath(args.out)

    rh.page(run_dir, rows, out)  # every section's html (page.parts); publishes the media under <out>/gallery
    parts, ctx = dict(rh.page.parts), rh.page.ctx
    parts.update({f"gallery:{k}": v for k, v in getattr(rh.gallery, "pieces", {}).items()})
    ctx["run"] = label
    ctx["machine"] = (f"<a href='llm-hardware.html' title='{esc(here['name'])}'>{esc(here['short'])}</a>" if here
                      else esc(ctx["gpu"]))
    ctx["measured"] = [m for m in machines if m["data"]]
    global META_JS
    META_JS = "<script>window.HOMELAB_META=" + json.dumps(model_meta(ctx, rows)).replace("</", "<\\/") + ";</script>"
    ctx["quality_machines"] = sorted({r["machine"] for r in rows if r.get("machine") and mc.is_quality(r)
                                      and r.get("status") == "ok"}, key=lambda s: (s != (here or {}).get("short"), s))
    updates = load_updates(args.updates)
    known = {m["bench"] for m in ctx["models"]} | {rh.model_key(r["bench"])[0] for r in rows} | {rh.split(r["bench"])[0] for r in rows}
    for u in updates:
        if missing := [b for b in u["models"] if b not in known]:
            sys.exit(f"updates/{u['slug'].upper()}.toml: no results for {', '.join(missing)}")
    parts["build:updates"] = updates_page(ctx, rows, updates)
    parts["build:generation"] = generation_overview(rows)
    parts["build:stt"] = stt_section(rows)
    parts["build:hardware"] = compare.hardware_page(machines)
    parts["build:stacks"] = compare.stacks_page(machines)
    for d, t in DOMAIN_TITLES.items():  # embedding and fine tuning: sections of the LLM hardware page
        parts[f"build:hw:{d}"] = (compare.domain_section if d in ("embed", "finetune") else compare.domain_page)(
            machines, d, t)

    pages = [(stem, title, keys) for stem, title, keys, _ in SITE] + [c for *_, children in SITE for c in children]
    filled = {stem for stem, _, keys in pages if any(parts.get(k) for k in keys)} | {f"update-{u['slug']}" for u in updates}
    written = []

    def write(stem: str, title: str, body: str, extra: str = ""):
        with open(os.path.join(out, stem + ".html"), "w") as f:
            f.write(document(title, body, sidebar(stem, ctx, updates, filled), extra))
        written.append(stem + ".html")

    parent_of = {c[0]: title for _, title, _, children in SITE for c in children}
    for stem, title, keys in pages:
        if title in ("Hardware", "Serving Stacks") and stem in parent_of:  # one per section: say which
            title = f"{parent_of[stem]} › {title}"
        shown = [parts[k] for k in keys if parts.get(k)]
        if stem == "index":
            write(stem, "Homelab benchmarks", "\n".join(shown))
            continue
        if stem in PLOTS_FIRST and shown:
            names = {"charts": "Quality, speed, memory and energy", "release": "Quality by release date",
                     "thinking": "Thinking on vs off", "llm_tables_core": "LLM serving", "llm_baselines": "Baselines",
                     "timing": "Time to solution", "tb": "Terminal-Bench",
                     "agentq": "Agent quality", "swe": "SWE-bench Verified",
                     "agent_timing": "Fast and right"}
            titles = getattr(rh.page, "case_titles", {})
            shown = [plots_first([(names.get(k) or titles.get(k[5:], k), parts[k]) for k in keys if parts.get(k)])]
        body = "\n".join(shown) if shown else "<p class=sub>No results in this run yet.</p>"
        compares = stem.endswith("-hardware") or stem == "llm-stacks"
        write(stem, f"{title} — Homelab benchmarks", mini_header(ctx, title, compares) + body)
    for u in updates:
        body, extra = update_page(u, parts, ctx, run_dir, rows)
        write(f"update-{u['slug']}", f"{u['heading']} — Homelab benchmarks", body, extra)
    for old, new in MOVED.items():
        with open(os.path.join(out, old + ".html"), "w") as f:
            f.write(f"<!DOCTYPE html><meta charset=utf-8><title>Moved</title><link rel=canonical href='{new}.html'>"
                    f"<meta http-equiv=refresh content='0; url={new}.html'><p>Moved to <a href='{new}.html'>{new}.html</a>.</p>")
        written.append(old + ".html")

    # pages and media of earlier builds that nothing links any more: removed, so the site is this build's
    for path in glob.glob(os.path.join(out, "*.html")):
        if os.path.basename(path) not in written:
            os.remove(path)
    linked = set(getattr(rh.page, "gallery_files", []))
    for path in glob.glob(os.path.join(out, "gallery", "**", "*"), recursive=True):
        if os.path.isfile(path) and os.path.relpath(path, out) not in linked:
            os.remove(path)
    open(os.path.join(out, ".nojekyll"), "w").close()  # serve the files as they are
    print(f"{len(rows)} rows -> {out}: {', '.join(written)}; {len(linked)} media files")
    if view_tmp and os.path.basename(view_tmp).startswith("homelab-view-"):
        import shutil
        shutil.rmtree(view_tmp)  # links only: the runs are not touched


if __name__ == "__main__":
    main()
