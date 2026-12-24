// de Engelse pagina's gebruiken dit bestand ook
const EN=document.documentElement.lang.startsWith('en'), T=(nl,en)=>EN?en:nl;
function start(){
  const $=(s,p=document)=>p.querySelector(s), $$=(s,p=document)=>[...p.querySelectorAll(s)];
  // menu op gsm
  const m=$('.menu'), n=$('.kop nav');
  m.onclick=()=>m.setAttribute('aria-expanded',n.classList.toggle('open'));
  // keuze per kunstvorm
  $$('.chips button').forEach(b=>b.onclick=()=>{
    $$('.chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));
    $$('.vouw a').forEach(a=>a.classList.toggle('uit',b.dataset.k!=='alles'&&a.dataset.k!==b.dataset.k));
  });
  // het logo leeft: om de beurt gaat een driehoek open of dicht
  clearInterval(window.kkTik);
  const vl=$$('.held .vlak');
  if(vl.length&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
    let vorige=-1;
    window.kkTik=setInterval(()=>{
      const open=vl.filter(v=>v.style.opacity==='0'), dicht=vl.filter(v=>v.style.opacity!=='0');
      const lot=l=>l[Math.random()*l.length|0];
      lot(dicht).style.opacity='0'; lot(open).style.opacity='1';
    },1800);
  }
  agenda(); abonneer();
}

// ---------- agenda: DSA-gegevens (dsa.js) plus eigen evenementen (evenementen.js) ----------
const SOORTEN=T({podium:'Concerten en voorstellingen',kennis:'Audities en proeflessen',repetitie:'Repetities en lessen',leden:'Ledenactiviteiten'},{podium:'Concerts and performances',kennis:'Auditions and trial classes',repetitie:'Rehearsals and classes',leden:'Member activities'});
const KORT=Object.fromEntries(Object.entries(window.VERENIGINGEN||{}).map(([k,v])=>[k,v.kort]));
const iso=d=>[d.getFullYear(),d.getMonth()+1,d.getDate()].map(x=>String(x).padStart(2,'0')).join('-');
// met ?vandaag=2026-09-20 achter het adres zie je de site zoals op die dag
const VANDAAG=(new URLSearchParams(location.search).get('vandaag')||'').match(/^20\d\d-[01]\d-[0-3]\d$/)?.[0]||iso(new Date());
const maak=(t,o={},...k)=>{const e=document.createElement(t);for(const [a,b] of Object.entries(o))a in e?e[a]=b:e.setAttribute(a,b);e.append(...k);return e};
const nl=(d,o)=>new Date(d+'T12:00').toLocaleDateString(T('nl-BE','en-GB'),o);
const naam=w=>(window.VERENIGINGEN||{})[w]?.naam||w;
const webLink=u=>/^https?:\/\//.test(u||'');
function alleEvenementen(){
  return [...((window.DSA||{}).evenementen||[]),...(window.EVENEMENTEN||[])]
    .map(e=>({soort:'podium',uur:'',plaats:'',link:'',...e})).map(e=>EN?{...e,uur:e.uur.replace(/(\d{1,2})u(\d\d)?/g,(_,a,b)=>a+':'+(b||'00'))}:e).filter(e=>KORT[e.wie]).sort((a,b)=>(a.datum+a.uur).localeCompare(b.datum+b.uur));
}
// laatste dag van een evenement; wat vóór 6 uur 's ochtends eindigt, telt bij de avond ervoor
function einde(e){
  if(!e.tot) return e.datum;
  const d=new Date(e.tot); if(isNaN(d)) return e.datum;
  d.setHours(d.getHours()-6); const x=iso(d); return x>e.datum?x:e.datum;
}
function rij(e,oud){
  const p=maak('p',{},e.wie==='kk'?naam(e.wie):maak('a',{href:e.wie+'.html',textContent:naam(e.wie)}));
  const extra=[e.uur,e.plaats].filter(Boolean).join(', '); if(extra) p.append(', '+extra);
  const r=maak('article',{className:'ev'},
    maak('time',{dateTime:e.datum},String(+e.datum.slice(8)),maak('span',{textContent:oud?nl(e.datum,{month:'long',year:'numeric'}):nl(e.datum,{weekday:'long'})+', '+nl(e.datum,{month:'long'})})),
    maak('div',{},maak('h3',{lang:'nl',textContent:e.titel}),p));
  if(webLink(e.link)) r.append(maak('a',{href:e.link,target:'_blank',rel:'noopener',textContent:T('Meer info','More info')}));
  return r;
}
function agenda(){
  const doel=document.getElementById('agenda-lijst'); if(!doel) return;
  const vandaag=VANDAAG, alles=alleEvenementen();
  proef(alles,vandaag);
  const straks=alles.filter(e=>einde(e)>=vandaag&&(e.soort==='podium'||e.soort==='kennis'));
  if(straks.length) doel.replaceChildren(...straks.slice(0,doel.dataset.kort?3:20).map(e=>rij(e)));
  const oud=document.getElementById('agenda-voorbij'), voorbij=alles.filter(e=>einde(e)<vandaag&&e.soort==='podium').reverse();
  if(oud&&voorbij.length){oud.hidden=false;oud.querySelector('div').replaceChildren(...voorbij.slice(0,12).map(e=>rij(e,true)))}
  kalender(alles,vandaag);
}
// homepage: audities, proeflessen en open repetities van de komende twee maanden, per vereniging
function proef(alles,vandaag){
  const p=document.getElementById('proef'); if(!p) return;
  const tot=new Date(vandaag+'T12:00'); tot.setDate(tot.getDate()+60);
  const l=alles.filter(e=>e.soort==='kennis'&&einde(e)>=vandaag&&e.datum<=iso(tot)&&!/(tweede|2e|laatste) ronde/i.test(e.titel))
    .filter((e,i,a)=>a.findIndex(x=>x.wie===e.wie&&x.datum===e.datum&&x.titel===e.titel)===i);
  p.hidden=!l.length;
  p.querySelector('ul').replaceChildren(...[...new Set(l.map(e=>e.wie))].map(w=>{
    const v=window.VERENIGINGEN[w], eigen=l.filter(e=>e.wie===w), li=maak('li',{});
    li.style.setProperty('--bg',v.bg); li.style.setProperty('--fg',v.fg);
    li.append(maak('h3',{},w==='kk'?v.naam:maak('a',{href:w+'.html',textContent:v.naam})),
      maak('ul',{},...eigen.slice(0,4).map(e=>maak('li',{},maak('b',{textContent:nl(e.datum,{weekday:'short',day:'numeric',month:'short'})+(e.uur?', '+e.uur:'')}),' '+e.titel,e.plaats?maak('span',{textContent:e.plaats}):''))));
    if(eigen.length>4) li.append(maak('a',{className:'rest',href:'evenementen.html',textContent:T(`Nog ${eigen.length-4} in de agenda`,`${eigen.length-4} more in the calendar`)}));
    return li}));
}
// agendapagina: links om je te abonneren (agenda/*.ics, gemaakt door bron/agenda_ics.py)
function abonneer(){
  const f=document.querySelector('.abonneer form'); if(!f) return;
  const kopie=f.querySelector('.kopie'); let u='';
  const zet=()=>{
    u=window.KK_BRON+'agenda/'+f.wie.value+(f.alles.checked?'-alles':'')+'.ics'; const w=u.replace(/^https?:/,'webcal:'), q=encodeURIComponent;
    const naam=f.wie.value==='iedereen'?'Kultureel Konvent Gent':f.wie.selectedOptions[0].textContent;
    [`https://calendar.google.com/calendar/render?cid=${q(w)}`,w,`https://outlook.office.com/calendar/0/addfromweb?url=${q(u)}&name=${q(naam)}`]
      .forEach((x,i)=>f.querySelector(`[data-soort="${i}"]`).href=x);
    kopie.textContent=T('Kopieer de link','Copy the link');
  };
  f.onsubmit=e=>e.preventDefault(); f.onchange=zet; zet();
  kopie.onclick=async()=>{try{await navigator.clipboard.writeText(u);kopie.textContent=T('Gekopieerd','Copied')}catch{prompt(T('Kopieer deze link:','Copy this link:'),u)}};
}
// alle soorten staan standaard aan
let kalMaand='', kalSoort=new Set(Object.keys(SOORTEN)), kalWie='';
function kalender(alles,vandaag){
  const k=document.getElementById('kalender'); if(!k||!alles.length) return;
  k.hidden=false;
  const eerste=[alles[0].datum.slice(0,7),vandaag.slice(0,7)].sort()[0], laatste=[...alles.map(e=>einde(e).slice(0,7)),vandaag.slice(0,7)].sort().pop();
  if(!kalMaand) kalMaand=vandaag.slice(0,7);
  const $=s=>k.querySelector(s);
  const schuif=n=>{const [j,m]=kalMaand.split('-').map(Number);return iso(new Date(j,m-1+n,1)).slice(0,7)};
  const knop=(aan,tekst,klik,wie)=>{const b=maak('button',{type:'button',onclick:klik},tekst);b.setAttribute('aria-pressed',aan);if(wie)b.style.setProperty('--w',window.VERENIGINGEN[wie].bg);return b};
  const punt=()=>maak('i',{className:'punt'});
  const item=e=>{
    const kort=KORT[e.wie]||e.wie, b=maak('span',{className:'it '+e.soort},punt());
    b.style.setProperty('--w',(window.VERENIGINGEN[e.wie]||{}).bg); b.style.setProperty('--f',(window.VERENIGINGEN[e.wie]||{}).fg);
    const t=e.titel.replace(new RegExp('^'+kort.replace(/\W/g,'\\$&')+'[ -]| '+kort.replace(/\W/g,'\\$&')+'$','i'),'');
    b.append(maak('span',{},maak('b',{textContent:kort}),' '+t[0].toUpperCase()+t.slice(1))); return b};
  function dagOpen(d,lijst){
    const g=document.getElementById('dag');
    g.querySelector('h2').textContent=nl(d,{weekday:'long',day:'numeric',month:'long'});
    g.querySelector('div').replaceChildren(...lijst.map(e=>{
      const p=maak('p',{},maak('b',{textContent:naam(e.wie)}));
      if(e.uur) p.append(', '+(einde(e)>e.datum?T('vanaf ','from ')+nl(e.datum,{day:'numeric',month:'long'})+' ':'')+e.uur);
      const a=maak('article',{},maak('h3',{lang:'nl',textContent:e.titel}),p);
      if(e.plaats) a.append(maak('p',{textContent:e.plaats}));
      const l=maak('p',{}); if(webLink(e.link)) l.append(maak('a',{href:e.link,target:'_blank',rel:'noopener',textContent:T('Meer info','More info')}),' ');
      if(e.wie!=='kk') l.append(maak('a',{href:e.wie+'.html',textContent:T('Naar ','To ')+naam(e.wie)})); a.append(l); return a}));
    g.showModal();
  }
  function teken(){
    const [j,m]=kalMaand.split('-').map(Number), n=new Date(j,m,0).getDate(), leeg=(new Date(j,m-1,1).getDay()+6)%7;
    $('.maand').textContent=nl(kalMaand+'-01',{month:'long',year:'numeric'});
    $('.vorige').disabled=kalMaand<=eerste; $('.volgende').disabled=kalMaand>=laatste;
    $('.soorten').replaceChildren(...Object.entries(SOORTEN).map(([s,t])=>knop(kalSoort.has(s),t,()=>{kalSoort.has(s)?kalSoort.delete(s):kalSoort.add(s);teken();$('.soorten').children[Object.keys(SOORTEN).indexOf(s)].focus()})));
    const wie=['',...Object.keys(KORT)];
    $('.wie').replaceChildren(...wie.map((w,i)=>{const b=knop(kalWie===w,w?KORT[w]:T('Iedereen','Everyone'),()=>{kalWie=w;teken();$('.wie').children[i].focus()},w);if(w)b.prepend(punt());return b}));
    const zicht=alles.filter(e=>kalSoort.has(e.soort)&&(!kalWie||e.wie===kalWie)), volg=Object.keys(SOORTEN); let tel=0;
    const cellen=[...Array(leeg)].map(()=>maak('li',{className:'buiten'}));
    for(let i=1;i<=n;i++){
      const d=kalMaand+'-'+String(i).padStart(2,'0');
      const l=zicht.filter(e=>e.datum<=d&&einde(e)>=d).sort((a,b)=>volg.indexOf(a.soort)-volg.indexOf(b.soort)||a.uur.localeCompare(b.uur)); tel+=l.length;
      const kop=maak('span',{className:'nr'},maak('span',{className:'wd',textContent:nl(d,{weekday:'long'})+' '}),String(i));
      const c=maak('li',{className:(l.length?'':'niets ')+(d===vandaag?'vandaag':'')});
      if(l.length){
        const b=maak('button',{type:'button',onclick:()=>dagOpen(d,l)},kop,...l.map(item));
        if(l.length>4) b.append(maak('span',{className:'rest',textContent:T('nog '+(l.length-3),l.length-3+' more')}),);
        if(l.length>4) b.classList.add('veel');
        c.append(b);
      } else c.append(kop);
      cellen.push(c);
    }
    while(cellen.length%7) cellen.push(maak('li',{className:'buiten'}));
    $('.dagen').replaceChildren(...cellen);
    $('.geen').hidden=tel>0;
  }
  $('.vorige').onclick=()=>{kalMaand=schuif(-1);teken()};
  $('.volgende').onclick=()=>{kalMaand=schuif(1);teken()};
  const g=document.getElementById('dag'); g.onclick=e=>{if(e.target===g||e.target.closest('.sluit,a[href$=".html"]'))g.close()};
  teken();
}
start();
// Staat de site niet op GitHub, haal dan daar de versie van vannacht op. Lukt dat niet, dan blijft dsa.js gelden.
if(window.KK_BRON&&!location.hostname.endsWith('github.io'))
  fetch(window.KK_BRON+'dsa.json').then(r=>r.ok?r.json():null).then(d=>{
    if(d&&Array.isArray(d.evenementen)&&d.evenementen.length&&d.bijgewerkt>((window.DSA||{}).bijgewerkt||'')){window.DSA=d;agenda()}
  }).catch(()=>{});
