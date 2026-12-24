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
  // agenda
  const doel=$('#agenda-lijst'); if(!doel) return;
  const nu=new Date(), vandaag=[nu.getFullYear(),nu.getMonth()+1,nu.getDate()].map(x=>String(x).padStart(2,'0')).join('-');
  const alles=[...(window.EVENEMENTEN||[])].sort((a,b)=>a.datum.localeCompare(b.datum));
  const maak=(t,o={},...k)=>{const e=Object.assign(document.createElement(t),o);e.append(...k);return e};
  const rij=(e,oud)=>{
    const d=new Date(e.datum+'T12:00');
    const f=o=>d.toLocaleDateString('nl-BE',o);
    const naam=(window.VERENIGINGEN||{})[e.wie]||e.wie;
    const p=maak('p',{},maak('a',{href:e.wie+'.html',textContent:naam}));
    const extra=[e.uur,e.plaats].filter(Boolean).join(', ')||(oud?'':'Meer info volgt'); if(extra) p.append(', '+extra);
    const r=maak('article',{className:'ev'},
      maak('time',{dateTime:e.datum},String(d.getDate()),maak('span',{textContent:oud?f({month:'long',year:'numeric'}):f({weekday:'long'})+', '+f({month:'long'})})),
      maak('div',{},maak('h3',{textContent:e.titel}),p));
    if(e.link) r.append(maak('a',{href:e.link,target:'_blank',rel:'noopener',textContent:oud?'Naar de website':'Info en tickets'}));
    return r};
  const straks=alles.filter(e=>e.datum>=vandaag), voorbij=alles.filter(e=>e.datum<vandaag).reverse();
  const kort=doel.dataset.kort;
  if(straks.length) doel.replaceChildren(...straks.slice(0,kort?3:99).map(e=>rij(e)));
  const oud=$('#agenda-voorbij');
  if(oud&&voorbij.length){oud.hidden=false;$('div',oud).replaceChildren(...voorbij.slice(0,12).map(e=>rij(e,true)))}
}
start();
