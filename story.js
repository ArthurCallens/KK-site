// Story-maker: tekent een Instagram-story of -post op een canvas. Gebruikt de agenda en hulpfuncties uit site.js.
(()=>{
const f=document.getElementById('maker'), doek=document.getElementById('doek'), c=doek.getContext('2d'), W=1080;
const INKT='#2a0b12', GEEL='#fbea30', MAX=5;
const plat=(d,o)=>nl(d,o).replace('.','');
let ev=alleEvenementen().filter(e=>einde(e)>=VANDAAG&&e.soort!=='repetitie');
let gekozen=[], foto=null, fotoVan='', titelZelf=false;
const beelden={}, laad=u=>beelden[u]??=new Promise((ok,nee)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=nee;i.src=u});
const vorm=()=>f.vorm.value, v=w=>window.VERENIGINGEN[w];

// ---------- keuzes ----------
function eersteKeuze(){
  const podium=ev.filter(e=>e.soort==='podium'), l=podium.length?podium:ev;
  gekozen=l.slice(0,vorm()==='een'?1:MAX);
}
function toonKeuzes(){
  f.querySelector('.geen-ev').hidden=ev.length>0;
  const een=vorm()==='een';
  document.getElementById('keuzes').replaceChildren(...ev.map(e=>{
    const i=maak('input',{type:een?'radio':'checkbox',name:'ev',checked:gekozen.includes(e),disabled:!een&&gekozen.length>=MAX&&!gekozen.includes(e)});
    i.onchange=()=>{gekozen=een?[e]:i.checked?[...gekozen,e]:gekozen.filter(x=>x!==e);
      if(een){titelZelf=false}else document.querySelectorAll('#keuzes input').forEach((x,n)=>x.disabled=gekozen.length>=MAX&&!gekozen.includes(ev[n]));
      ververs()};
    return maak('li',{},maak('label',{},i,maak('span',{},e.titel,maak('small',{textContent:[v(e.wie).kort,plat(e.datum,{weekday:'short',day:'numeric',month:'short'}),e.uur].filter(Boolean).join(', ')}))));
  }));
}
function toonFotos(){
  const w=gekozen[0]?.wie||'kk'; if(fotoVan===w) return; fotoVan=w;
  const l=[...(window.FOTOS[w]||[]),...(w==='kk'?Object.values(window.FOTOS).flatMap(x=>x.slice(0,1)):[])];
  const kies=(u,b)=>{foto=u;document.querySelectorAll('#fotos button').forEach(x=>x.setAttribute('aria-pressed',x===b));teken()};
  const kn=l.map(x=>{const b=maak('button',{type:'button'},maak('img',{src:x.f,alt:x.a||'Foto'}));b.onclick=()=>kies(x.f,b);b.setAttribute('aria-pressed',false);return b});
  document.getElementById('fotos').replaceChildren(...kn);
  foto=l[0]?.f||null; kn[0]?.setAttribute('aria-pressed',true);
}
function ververs(){
  f.querySelectorAll('.alleen-een').forEach(x=>x.hidden=vorm()!=='een');
  if(!titelZelf){f.titel.value=vorm()==='een'?gekozen[0]?.titel||'':'Binnenkort';f.uur.value=gekozen[0]?.uur||'';f.plaats.value=gekozen[0]?.plaats||''}
  if(vorm()==='een') toonFotos();
  teken();
}

// ---------- tekenen ----------
const zet=(px,dik=700)=>{c.font=`${dik} ${px}px Familjen, sans-serif`;c.letterSpacing=(dik>600?-.035*px:0)+'px'};
function regels(t,br){
  const uit=[]; let r='';
  for(const w of t.split(/\s+/).filter(Boolean)){const n=r?r+' '+w:w; if(r&&c.measureText(n).width>br){uit.push(r);r=w}else r=n}
  return r?[...uit,r]:uit;
}
// grootste letter waarbij de tekst past; geeft de hoogte terug
function blok(t,x,y,br,ho,groot,klein,{dik=700,lijn=.96,onder=false,meet=false}={}){
  let px=groot, l; const past=()=>{zet(px,dik);l=regels(t,br);return l.length*px*lijn<=ho&&l.every(r=>c.measureText(r).width<=br)};
  while(!past()&&px>klein) px-=2;
  const n=Math.max(1,Math.floor(ho/(px*lijn)));
  if(l.length>n){l=l.slice(0,n);l[n-1]+='…'}
  l=l.map(r=>{if(c.measureText(r).width<=br)return r;while(r.length>1&&c.measureText(r+'…').width>br)r=r.slice(0,-1);return r+'…'});
  const h=l.length*px*lijn; if(meet) return h;
  c.textBaseline='alphabetic'; const y0=onder?y-h:y;
  l.forEach((r,i)=>c.fillText(r,x,y0+px*.78+i*px*lijn)); return h;
}
const vlak=(kl,...p)=>{c.beginPath();p.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();if(kl){c.fillStyle=kl;c.fill()}};
function merk(x,y,ho,kl){
  const s=document.querySelector('.merk svg'), [vx,vy,vw,vh]=s.getAttribute('viewBox').split(/[ ,]+/).map(Number), k=ho/vh;
  c.save();c.translate(x,y);c.scale(k,k);c.translate(-vx,-vy);c.fillStyle=kl;s.querySelectorAll('path').forEach(p=>c.fill(new Path2D(p.getAttribute('d'))));c.restore();return vw*k;
}
function voet(y,kl){
  const b=merk(72,y,84,kl); c.fillStyle=kl; c.textBaseline='alphabetic'; zet(38);
  c.fillText('Kultureel',72+b+22,y+36); c.fillText('Konvent',72+b+22,y+74);
  zet(36,500); c.textAlign='right'; c.fillText(f.onder.value,W-72,y+74); c.textAlign='left';
}
let beurt=0;
async function teken(){
  const ik=++beurt, H=+f.maat.value;
  let im=null; if(vorm()==='een'&&foto) try{im=await laad(foto)}catch{}
  await Promise.all([700,500].map(d=>document.fonts.load(d+' 60px Familjen')));
  if(ik!==beurt) return;
  doek.width=W; doek.height=H; const story=H>1500, boven=story?250:72, onder=story?H-330:H-150;
  vorm()==='een'?een(H,im,onder):overzicht(H,boven,onder);
  document.getElementById('download').disabled=!gekozen.length;
}
function een(H,im,onder){
  const e=gekozen[0], a=v(e?.wie||'kk'), P=90;
  c.fillStyle=a.bg; c.fillRect(0,0,W,H);
  const fh=Math.round(H*(im?.5:.2));
  if(im){
    c.save(); vlak(null,[0,0],[W,0],[W,fh-P],[0,fh]); c.clip();
    const k=Math.max(W/im.width,fh/im.height), bw=im.width*k, bh=im.height*k; c.drawImage(im,(W-bw)/2,(fh-bh)*.4,bw,bh); c.restore();
  }
  c.fillStyle=a.fg; const ruimte=onder-50-fh;
  if(!e){blok('Kies een activiteit',72,fh+40,W-144,200,90,50);voet(onder,a.fg);return}
  // datum groot, titel, en daaronder wie, uur en plaats
  const dag=plat(e.datum,{weekday:'long'}), dm=plat(e.datum,{day:'numeric',month:'long'});
  const info=[f.titel.value.toLowerCase().includes(a.naam.toLowerCase())?'':a.naam,[dag,f.uur.value].filter(Boolean).join(', '),f.plaats.value].filter(Boolean);
  let y=fh+30; y+=blok(dm,72,y,W-144,190,190,90)+26;
  const ih=info.length*54, th=blok(f.titel.value||e.titel,72,y,W-144,Math.max(90,ruimte-(y-fh)-ih-20),104,46)+24; y+=th;
  info.forEach(r=>{y+=blok(r,72,y,W-144,54,42,28,{dik:500,lijn:1.28})});
  voet(onder,a.fg);
}
function overzicht(H,boven,onder){
  c.fillStyle=GEEL; c.fillRect(0,0,W,H); c.fillStyle=INKT;
  const th=blok(f.titel.value||'Binnenkort',72,boven,W-144,H>1500?250:180,H>1500?196:150,70);
  const l=[...gekozen].sort((a,b)=>(a.datum+a.uur).localeCompare(b.datum+b.uur)), n=l.length, P=46;
  if(n){
    const y0=boven+th+44, rij=Math.min((onder-50-P-y0)/n,H>1500?290:230);
    l.forEach((e,i)=>{
      const a=v(e.wie), y=y0+i*rij, li=i%2?0:P, re=i%2?P:0, laatste=y+rij;
      const kl=a.bg===GEEL?'#ffffff':a.bg, let_=a.bg===GEEL?INKT:a.fg;
      vlak(kl,[0,y+li],[W,y+re],[W,laatste+li+1],[0,laatste+re+1]);
      c.fillStyle=let_; const m=y+P/2+rij/2;
      const dn=String(+e.datum.slice(8)), g=Math.min(rij*.56,150); zet(g); c.textBaseline='alphabetic'; c.fillText(dn,72,m+g*.2);
      zet(g*.27,600); c.letterSpacing='0px'; c.fillText(plat(e.datum,{month:'long'}),72,m+g*.52);
      const x=300, br=W-72-x, inf=[a.kort,plat(e.datum,{weekday:'long'}),e.uur].filter(Boolean).join(', ');
      const kh=rij*.52, hh=blok(e.titel,x,0,br,kh,rij*.27,30,{meet:true}), y1=m-(hh+50)/2;
      blok(e.titel,x,y1,br,kh,rij*.27,30); blok(inf,x,y1+hh+10,br,44,34,24,{dik:500,lijn:1.2});
    });
  }
  voet(onder+(H>1500?20:10),INKT);
}

// ---------- knoppen ----------
f.onsubmit=e=>e.preventDefault();
f.vorm.forEach(r=>r.onchange=()=>{titelZelf=false;eersteKeuze();toonKeuzes();ververs()});
f.maat.forEach(r=>r.onchange=teken);
f.titel.oninput=()=>{titelZelf=true;teken()}; f.onder.oninput=f.uur.oninput=f.plaats.oninput=teken;
document.getElementById('upload').onchange=e=>{const b=e.target.files[0];if(!b)return;foto=URL.createObjectURL(b);document.querySelectorAll('#fotos button').forEach(x=>x.setAttribute('aria-pressed',false));teken()};
document.getElementById('toevoegen').onclick=()=>{
  const g=n=>f['e-'+n].value.trim(), st=f.querySelector('.eigen [role=status]');
  if(!g('titel')||!g('datum')){st.textContent='Vul een titel en een datum in.';return}
  const e={titel:g('titel'),datum:g('datum'),uur:g('uur'),plaats:g('plaats'),wie:g('wie'),soort:'podium',link:''};
  ev=[...ev,e].sort((a,b)=>(a.datum+a.uur).localeCompare(b.datum+b.uur));
  if(vorm()==='een'){gekozen=[e];titelZelf=false}else if(gekozen.length<MAX) gekozen=[...gekozen,e];
  ['titel','datum','uur','plaats'].forEach(n=>f['e-'+n].value=''); st.textContent=gekozen.includes(e)?'Toegevoegd.':'Toegevoegd aan de lijst. Er passen er maar '+MAX+' op, haal er dus eerst een weg.'; toonKeuzes(); ververs();
};
const bestand=()=>new Promise(ok=>doek.toBlob(b=>ok(new File([b],'kk-'+(vorm()==='een'?gekozen[0].wie+'-'+gekozen[0].datum:'overzicht')+'.png',{type:'image/png'})),'image/png'));
document.getElementById('download').onclick=async()=>{const b=await bestand(), u=URL.createObjectURL(b);maak('a',{href:u,download:b.name}).click();setTimeout(()=>URL.revokeObjectURL(u),9000)};
const deel=document.getElementById('deel');
if(navigator.canShare?.({files:[new File(['x'],'x.png',{type:'image/png'})]})){deel.hidden=false;deel.onclick=async()=>{if(!gekozen.length)return;try{await navigator.share({files:[await bestand()]})}catch{}}}
eersteKeuze();toonKeuzes();ververs();
})();
