(() => {
"use strict";
const CACHE_KEY="qtl.macroData.v1",EUROSTAT="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/",ECB="https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV";
const definitions=[
{id:"ecb-dfr",title:"ECB deposit facility",label:"POLICY RATE",unit:"%",digits:2,kind:"ecb",url:ECB+"?startPeriod=2020-01-01&format=csvdata",source:"European Central Bank",sourceUrl:"https://data.ecb.europa.eu/data/datasets/FM/FM.D.U2.EUR.4F.KR.DFR.LEV",description:"Taux appliqué à la facilité de dépôt de l'Eurosystème."},
{id:"eurostat-gdp",title:"Euro area GDP growth",label:"GROWTH · QUARTERLY",unit:"% y/y",digits:1,kind:"eurostat",dataset:"namq_10_gdp",params:{freq:"Q",geo:"EA",na_item:"B1GQ",s_adj:"SCA",unit:"CLV_PCH_SM",sinceTimePeriod:"2020-Q1"},source:"Eurostat",sourceUrl:"https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table",description:"PIB réel, variation par rapport au même trimestre de l'année précédente."},
{id:"eurostat-unemployment",title:"Euro area unemployment",label:"LABOUR MARKET · MONTHLY",unit:"%",digits:1,kind:"eurostat",dataset:"une_rt_m",params:{freq:"M",geo:"EA",s_adj:"SA",age:"TOTAL",unit:"PC_ACT",sex:"T",sinceTimePeriod:"2020-01"},source:"Eurostat",sourceUrl:"https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table",description:"Taux de chômage, total, désaisonnalisé."},
{id:"eurostat-hicp",title:"Euro area HICP inflation",label:"INFLATION · ANNUAL · MONTHLY",unit:"% y/y",digits:1,kind:"eurostat",dataset:"prc_hicp_minr",params:{freq:"M",geo:"EA21",unit:"RCH_A",coicop18:"CP00",sinceTimePeriod:"2020-01"},source:"Eurostat",sourceUrl:"https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table",description:"IPCH total, taux annuel de variation par rapport au même mois de l'année précédente (ECOICOP ver. 2)."}
];
const $=id=>typeof document==="undefined"?null:document.getElementById(id),num=v=>{const n=Number(v);return Number.isFinite(n)?n:null;};
const readCache=()=>{try{return JSON.parse(localStorage.getItem(CACHE_KEY)||"{}");}catch{return {};}};
const writeCache=v=>{try{localStorage.setItem(CACHE_KEY,JSON.stringify(v));}catch{/* optional cache */}};
const fmt=(v,d,u)=>v===null?"—":new Intl.NumberFormat("fr-BE",{minimumFractionDigits:d,maximumFractionDigits:d}).format(v)+" "+u;
const esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function parseEurostat(json){
if(!json||!Array.isArray(json.id)||!Array.isArray(json.size)||!json.dimension||!json.value)throw new Error("Réponse Eurostat JSON-stat inattendue.");
const ti=json.id.findIndex(id=>id.toLowerCase()==="time");if(ti<0)throw new Error("Dimension temporelle absente.");
const index=json.dimension[json.id[ti]]?.category?.index;
const periods=Array.isArray(index)?index:Object.keys(index||{}).sort((a,b)=>index[a]-index[b]);
const points=periods.map((period,t)=>{let flat=0;for(let i=0;i<json.size.length;i++){const coord=i===ti?t:0;flat+=coord*json.size.slice(i+1).reduce((a,b)=>a*b,1);}const raw=Array.isArray(json.value)?json.value[flat]:json.value[String(flat)];return {period,value:num(raw)};}).filter(p=>p.value!==null).sort((a,b)=>a.period.localeCompare(b.period));
if(!points.length)throw new Error("Aucune observation numérique Eurostat.");return points;
}
function parseEcbCsv(csv){
const lines=csv.trim().split(/\r?\n/);if(lines.length<2)throw new Error("Réponse ECB CSV vide.");
const headers=lines[0].split(",").map(x=>x.replace(/^"|"$/g,"")),di=headers.indexOf("TIME_PERIOD"),vi=headers.indexOf("OBS_VALUE");
if(di<0||vi<0)throw new Error("Colonnes ECB TIME_PERIOD / OBS_VALUE absentes.");
const points=lines.slice(1).map(line=>{const cells=line.split(",").map(x=>x.replace(/^"|"$/g,""));return {period:cells[di],value:num(cells[vi])};}).filter(p=>p.period&&p.value!==null).sort((a,b)=>a.period.localeCompare(b.period));
if(!points.length)throw new Error("Aucune observation numérique ECB.");return points;
}
async function fetchText(url){
const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),18000);
try{const r=await fetch(url,{headers:{Accept:"application/json,text/csv;q=0.9,*/*;q=0.8"},signal:controller.signal,cache:"no-store"});if(!r.ok)throw new Error("HTTP "+r.status);return await r.text();}finally{clearTimeout(timer);}
}
async function fetchSeries(def){
const url=def.kind==="ecb"?def.url:EUROSTAT+def.dataset+"?"+new URLSearchParams({...def.params,lang:"en"});
const body=await fetchText(url),points=def.kind==="ecb"?parseEcbCsv(body):parseEurostat(JSON.parse(body));
return {points,retrievedAt:new Date().toISOString(),dataPeriod:points[points.length-1].period,sourceUrl:def.sourceUrl};
}
function sparkline(points){
const vals=points.map(p=>p.value),lo=Math.min(...vals),hi=Math.max(...vals),range=hi-lo||1;
const coords=vals.map((v,i)=>(4+i*192/Math.max(vals.length-1,1)).toFixed(1)+","+(37-(v-lo)/range*29).toFixed(1)).join(" ");
return '<svg viewBox="0 0 200 42" role="img" aria-label="Évolution des dernières observations"><polyline points="'+coords+'" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
}
function renderCard(def,result,error,cacheAge){
if(!result)return '<article class="macro-card"><span class="source-label">'+esc(def.label)+'</span><h3>'+esc(def.title)+'</h3><p class="macro-error">Donnée indisponible : '+esc(error||"erreur inconnue")+'</p><p class="macro-meta">'+esc(def.source)+' · <a href="'+esc(def.sourceUrl)+'" target="_blank" rel="noopener">Source officielle ↗</a></p></article>';
const pts=result.points.slice(-24),last=pts[pts.length-1],prev=pts.length>1?pts[pts.length-2]:null,delta=prev?last.value-prev.value:null;
const change=delta===null?"":(delta>0?"+":"")+new Intl.NumberFormat("fr-BE",{minimumFractionDigits:def.digits,maximumFractionDigits:def.digits}).format(delta)+" "+def.unit+" vs période précédente";
const retrieved=new Date(result.retrievedAt),ageText=cacheAge?" · Cache âgé de "+Math.max(1,Math.round(cacheAge/3600000))+" h":"";
return '<article class="macro-card"><header><span class="source-label">'+esc(def.label)+'</span><span class="data-badge">'+(cacheAge?"CACHE":"SOURCE")+'</span></header><h3>'+esc(def.title)+'</h3><strong class="macro-value">'+fmt(last.value,def.digits,def.unit)+'</strong><div class="macro-period">Période observée : '+esc(last.period)+'</div>'+sparkline(pts)+'<div class="macro-change">'+esc(change)+'</div><p class="macro-meta">'+esc(def.description)+'<br>'+esc(def.source)+' · Collecté le '+retrieved.toLocaleString("fr-BE")+esc(ageText)+'<br><a href="'+esc(def.sourceUrl)+'" target="_blank" rel="noopener">Ouvrir la série officielle ↗</a></p></article>';
}
async function refresh(){
const button=$("refresh-macro"),status=$("macro-status"),grid=$("macro-data-grid");button.disabled=true;status.textContent="Interrogation des API officielles (ECB et Eurostat)…";
const cache=readCache(),results=await Promise.all(definitions.map(async def=>{try{const result=await fetchSeries(def);cache[def.id]=result;return {def,result};}catch(error){const old=cache[def.id];return {def,result:old||null,error:error?.message||"échec réseau",cacheAge:old?Date.now()-new Date(old.retrievedAt).getTime():0};}}));
writeCache(cache);grid.innerHTML=results.map(x=>renderCard(x.def,x.result,x.error,x.cacheAge)).join("");
const live=results.filter(x=>x.result&&!x.cacheAge).length,stale=results.filter(x=>x.result&&x.cacheAge).length,failed=results.filter(x=>!x.result).length;
status.textContent=live+" série(s) actualisée(s) depuis la source · "+stale+" servie(s) depuis le cache · "+failed+" indisponible(s). Collecte navigateur : "+new Date().toLocaleString("fr-BE")+".";
button.disabled=false;
}
if($("macro-data-grid")){$("refresh-macro").addEventListener("click",refresh);const c=readCache();if(definitions.some(d=>c[d.id]))$("macro-data-grid").innerHTML=definitions.map(d=>renderCard(d,c[d.id],null,c[d.id]?Date.now()-new Date(c[d.id].retrievedAt).getTime():0)).join("");refresh();}
if(typeof module!=="undefined"&&module.exports)module.exports={parseEurostat,parseEcbCsv,definitions};
})();