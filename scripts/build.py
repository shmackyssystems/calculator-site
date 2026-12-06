from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
base=(root/'scripts/base.css').read_text()
css=base+'''\nheader a{color:white;text-decoration:none}header a:focus-visible,.related a:focus-visible{outline:3px solid #607ae8;outline-offset:3px}.topnav{display:flex;gap:.75rem;flex-wrap:wrap;justify-content:end}.topnav a{font-size:.85rem}.topnav a[aria-current=page]{color:var(--green);text-decoration:underline;text-underline-offset:.25em}.related{margin-top:1rem}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem}.cards a{background:white;border:1px solid var(--line);padding:1rem;color:var(--blue);text-decoration:none;display:block}.cards a:hover{text-decoration:underline}.cards small{display:block;color:var(--muted);margin-top:.2rem}.share{display:flex;align-items:center;flex-wrap:wrap;gap:.55rem;margin-top:1rem}.share button{font-size:.82rem;min-height:40px}.share-status{font-size:.78rem;min-height:1.25rem;margin:.4rem 0 0}.share-fallback{background:#fff;color:var(--ink);border:1px solid var(--line);border-radius:4px;white-space:pre-wrap;padding:.65rem;font-size:.85rem;overflow-wrap:anywhere}.hero a{color:var(--green)}details{border-top:1px solid var(--line);padding:.55rem 0}summary{cursor:pointer;font-weight:700}.method details p{padding-left:1rem}@media(max-width:560px){header{align-items:flex-start;flex-direction:column;gap:.45rem}.topnav{justify-content:start}.cards{grid-template-columns:1fr}}'''
site='https://yardandbuildcalc.com'
info=[('Mulch','/','Garden beds and borders'),('Concrete','/concrete-calculator/','Slabs, patios, and pads'),('Gravel','/gravel-calculator/','Walkways and driveways'),('Paint','/paint-calculator/','Interior walls and rooms')]
F=lambda key,label,val,lo,hi:(key,label,val,lo,hi)
extra=('extra','Extra allowance (%)',0,0,50)
C={
 'concrete': dict(title='Concrete calculator',intro='Estimate cubic yards and whole bags for a rectangular slab, pad, or patio.',group='Hardscape materials / 02',desc='Free concrete calculator for slabs and patios. Enter length, width, thickness and bag yield to estimate concrete bags and cubic yards.',fields=[F('length','Length (ft)',10,.01,10000),F('width','Width (ft)',10,.01,10000),F('depth','Thickness (in)',4,.01,120),F('yield','Bag yield (cu ft)',.60,.01,10),extra],details=['Ready-mix volume','Total volume','Slab area'],primary='whole bags',fn='const area=x.length*x.width,v=area*x.depth/12*(1+x.extra/100);return [roundUp(v/x.yield),fmt(v/27)+" cu yd",fmt(v)+" cu ft",fmt(area)+" sq ft"];',method='Length × width × (thickness ÷ 12) = cubic feet. Divide by 27 for cubic yards and divide by your bag’s stated yield for bags. Add any allowance before rounding bags up.',faq=[('What bag yield should I enter?','Enter the cubic feet of concrete one bag produces, not its dry weight. The 0.60 cubic foot example is typical for some 80 lb bags. Use your product label.'),('Does this size footings or reinforcement?','No. This estimates material volume for a rectangular slab. It does not determine load capacity, slab thickness, reinforcement, or local code requirements.')]),
 'gravel': dict(title='Gravel calculator',intro='Estimate how many cubic yards and US tons to order for a driveway, path, or gravel bed.',group='Landscape materials / 03',desc='Free gravel calculator for paths, driveways and beds. Estimate cubic yards, cubic feet and US tons from your dimensions and supplier density.',fields=[F('length','Length (ft)',20,.01,10000),F('width','Width (ft)',10,.01,10000),F('depth','Depth (in)',3,.01,120),F('density','Bulk density (lb/cu ft)',100,1,300),extra],details=['Estimated weight','Total volume','Project area'],primary='cubic yards',fn='const area=x.length*x.width,v=area*x.depth/12*(1+x.extra/100);return [fmt(v/27),fmt(v*x.density/2000)+" US tons",fmt(v)+" cu ft",fmt(area)+" sq ft"];',method='Length × width × (depth ÷ 12) = cubic feet. Divide by 27 for cubic yards. To estimate US short tons, multiply cubic feet by your supplier’s bulk density and divide by 2,000.',faq=[('Why does the weight vary?','Moisture, stone type, particle size, and how tightly the material packs all change bulk density. Ask your supplier for the density of the gravel you are ordering.'),('Is this the volume after compaction?','The dimensions give the target in-place volume. If your supplier gives a loose-to-compacted allowance, enter that as your extra allowance. Do not apply it twice.')]),
 'paint': dict(title='Paint calculator',intro='Count how many gallons to buy for a room based on wall area, coverage, and number of coats.',group='Interior materials / 04',desc='Free room paint calculator: estimate gallons from room size, wall height, doors and windows, number of coats, and label coverage.',fields=[F('length','Room length (ft)',12,.01,10000),F('width','Room width (ft)',10,.01,10000),F('height','Wall height (ft)',8,.01,100),F('openings','Door and window area (sq ft)',40,0,1000000),F('coats','Number of coats',2,1,12),F('coverage','Coverage per gallon (sq ft)',350,1,3000),extra],details=['Paint needed before rounding','Paintable wall area','Wall area before openings'],primary='whole gallons',fn='const walls=2*(x.length+x.width)*x.height,area=walls-x.openings;if(area<=0||!Number.isInteger(x.coats))throw Error("Enter whole coats and an opening area smaller than the wall area.");const v=area*x.coats/x.coverage*(1+x.extra/100);return [roundUp(v),fmt(v)+" gal",fmt(area)+" sq ft",fmt(walls)+" sq ft"];',method='Multiply the room perimeter by wall height, subtract doors and windows, then multiply by the number of coats. Divide by the coverage printed on the paint label and round whole gallons up after adding any allowance.',faq=[('Does this include the ceiling and trim?','No. This estimates four interior walls in a rectangular room. Calculate ceilings and trim separately, particularly if they use a different paint.'),('Can I use this for primer?','Yes. Use the primer’s coverage and coat count, and compute it separately. Rough or porous surfaces can use more material than the label’s stated average.')])}

def nav(current):
 return '<header><a href="'+site+'/"><b>YARD &amp; BUILD CALC</b></a><nav class="topnav" aria-label="Project calculators">'+''.join(f'<a href="{site}{p}"'+(' aria-current="page"' if n.lower()==current else '')+f'>{n}</a>' for n,p,_ in info)+'</nav></header>'
def related(current):
 return '<section class="related" aria-label="Related tools"><h2>More project calculators</h2><div class="cards">'+''.join(f'<a href="{site}{p}"><b>{n} calculator</b><small>{h}</small></a>' for n,p,h in info if n.lower()!=current)+'</div></section>'

def field(row):
 k,label,val,lo,hi=row
 return f'<label for="{k}">{escape(label)}<input id="{k}" name="{k}" type="number" inputmode="decimal" min="{lo}" max="{hi}" step="'+('1' if k=='coats' else 'any')+f'" value="{val}" required></label>'
share='<div class="share"><button type="button" id="copy">Copy estimate</button><button type="button" class="secondary" id="share">Share estimate</button></div><p id="share-status" class="share-status" role="status"></p><div id="share-fallback" class="share-fallback" hidden></div>'
client=r'''
const $=id=>document.getElementById(id),form=$('estimate');
const nf=new Intl.NumberFormat('en-US',{maximumFractionDigits:2});
const fmt=x=>x>0&&x<.01?'< 0.01':nf.format(x);
const roundUp=x=>Math.max(1,Math.ceil(x-Number.EPSILON*Math.max(1,x)*4));
const ids=INPUTS; const label=TITLE; const target=CANONICAL;
const calc=x=>{FORMULA};
const params=new URLSearchParams(location.search);
for(const id of ids){const e=$(id),v=params.get(id);if(v!==null&&/^\d+(\.\d+)?$/.test(v)){const old=e.value;e.value=v;if(!e.checkValidity())e.value=old;}}
let last=null;
function render(){
 const x=Object.fromEntries(ids.map(id=>[id,Number($(id).value)]));
 $('share-fallback').hidden=true;$('share-status').textContent='';
 try{
  if(!form.checkValidity())throw Error('Enter valid values to calculate.');
  last=calc(x); $('primary').textContent=typeof last[0]==='number'?fmt(last[0]):last[0];
  for(let i=1;i<=3;i++)$('r'+i).textContent=last[i];
  $('status').textContent=x.extra?x.extra+'% extra included.':'No extra allowance included.';
 }catch(e){last=null;for(const id of ['primary','r1','r2','r3'])$(id).textContent='Not calculated';$('status').textContent=e.message;}
 $('copy').disabled=$('share').disabled=!last;
}
function payload(){const q=new URLSearchParams(ids.map(id=>[id,$(id).value]));return {url:target+'?'+q,text:label+': '+$('primary').textContent+' '+$('units').textContent+'; '+last[1]+'; '+last[2]+'.'};}
async function shareResult(kind){if(!last)return;const p=payload();try{if(kind==='share'&&navigator.share){await navigator.share({title:label,text:p.text,url:p.url});return;}await navigator.clipboard.writeText(p.text+'\n'+p.url);$('share-status').textContent='Copied estimate and link.';}catch(e){if(e.name==='AbortError')return;const f=$('share-fallback');f.hidden=false;f.textContent=p.text+'\n'+p.url;$('share-status').textContent='Copy the estimate and link below.';}}
form.addEventListener('input',render);form.addEventListener('submit',e=>{e.preventDefault();render()});form.addEventListener('reset',()=>setTimeout(render,0));$('copy').onclick=()=>shareResult('copy');$('share').onclick=()=>shareResult('share');render();
'''
for k,c in C.items():
 url=f'{site}/{k}-calculator/'
 data={'@context':'https://schema.org','@type':'WebApplication','name':c['title'],'url':url,'description':c['desc'],'applicationCategory':'UtilitiesApplication','operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}}
 result=''.join(f'<div><dt>{escape(t)}</dt><dd id="r{i}">…</dd></div>' for i,t in enumerate(c['details'],1))
 questions=''.join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in c['faq'])
 js=client.replace('INPUTS',json.dumps([x[0] for x in c['fields']])).replace('TITLE',json.dumps(c['title'])).replace('CANONICAL',json.dumps(url)).replace('FORMULA',c['fn'])
 h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(c['title'].title())} | Yard &amp; Build Calc</title><meta name="description" content="{escape(c['desc'])}"><meta property="og:title" content="{escape(c['title'].title())}"><meta property="og:description" content="{escape(c['desc'])}"><meta property="og:url" content="{url}"><link rel="canonical" href="{url}"><script type="application/ld+json">{json.dumps(data)}</script><style>{css}</style></head><body>{nav(k)}<section class="hero"><div><div class="kicker">{escape(c['group'])}</div><h1>{escape(c['title'])}</h1><p>{escape(c['intro'])}</p></div></section><main><div class="desk"><form id="estimate" aria-label="{escape(c['title'])}"><h2>Measure your project</h2><div class="fields">{''.join(map(field,c['fields']))}</div><div class="form-buttons"><button type="submit">Calculate</button><button type="reset" class="secondary">Reset example</button></div><p class="hint">Check your supplier’s label and placement conditions before ordering.</p></form><section class="result" aria-labelledby="res-title"><div class="ticket">Shopping estimate</div><h2 id="res-title">What to buy</h2><div aria-live="polite" aria-atomic="true"><div id="primary" class="primary">…</div><p id="units" class="unit">{escape(c['primary'])}</p><dl>{result}</dl><small id="status"></small></div>{share}</section></div><section class="method"><h2>How the math works</h2><p>{escape(c['method'])}</p>{questions}</section>{related(k)}<footer>Yard &amp; Build Calc · Practical tools for home and yard projects</footer></main><script>{js}</script></body></html>'''
 fold=root/f'{k}-calculator';fold.mkdir(exist_ok=True);(fold/'index.html').write_text(h)
old=(root/'index.html').read_text()
if 'aria-label="Related tools"' not in old:
 old=old.replace('<header><b>YARD &amp; BUILD CALC</b><small>Home project tools</small></header>',nav('mulch')).replace('</style>','\n'+css[len(base):]+'\n</style>',1).replace('<footer>Yard &amp; Build Calc',related('mulch')+'<footer>Yard &amp; Build Calc',1)
 (root/'index.html').write_text(old)
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{site}{p}</loc></url>' for _,p,_ in info)+'</urlset>\n')
