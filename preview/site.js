// Galleries (arrows, counter, full-screen view) and the logo carousel. Without JS: swipeable strip and plain logo grid.
(()=>{
const el=(tag,props)=>Object.assign(document.createElement(tag),props);
const wrap=(i,n)=>(i+n)%n;
console.assert(wrap(-1,5)===4&&wrap(5,5)===0,'wrap');

const box=el('dialog',{className:'lightbox'});
const big=el('img',{alt:''}), count=el('p',{});
let set=[], at=0;
const show=i=>{at=wrap(i,set.length);big.src=set[at].src;big.alt=set[at].alt;count.textContent=`${at+1} / ${set.length}`};
// text 'left' | 'right' | 'x' becomes an icon; '' stays an empty button (wraps a photo)
const btn=(label,icon,fn)=>{const b=el('button',{type:'button'});if(icon)b.append(el('span',{className:`ico ico-${icon}`,ariaHidden:'true'}));b.setAttribute('aria-label',label);b.addEventListener('click',fn);return b};
const bar=el('div',{});
bar.append(btn('Eelmine pilt','left',()=>show(at-1)),count,btn('Järgmine pilt','right',()=>show(at+1)),btn('Sulge','x',()=>box.close()));
box.append(big,bar);document.body.append(box);
box.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(at-1);if(e.key==='ArrowRight')show(at+1)});

document.querySelectorAll('.gal,.album').forEach(g=>{
  const list=g.querySelector('ul'), imgs=[...list.querySelectorAll('img')];
  imgs.forEach((img,i)=>{
    const open=btn(`Ava suurelt: ${img.alt}`,'',()=>{set=imgs;show(i);box.showModal()});
    img.replaceWith(open);open.append(img);
  });
  if(!g.classList.contains('gal'))return;
  const n=imgs.length, now=()=>Math.round(list.scrollLeft/list.clientWidth);
  const go=i=>list.scrollTo({left:wrap(i,n)*list.clientWidth,behavior:'smooth'});
  const label=el('p',{textContent:`1 / ${n}`}), nav=el('div',{className:'gal-nav'});
  nav.append(btn('Eelmine pilt','left',()=>go(now()-1)),label,btn('Järgmine pilt','right',()=>go(now()+1)));
  g.append(nav);
  // moves by itself while on screen; an arrow click or pause stops it, hover and focus hold it
  if(n<2)return;
  let on=!matchMedia('(prefers-reduced-motion: reduce)').matches, seen=false;
  const play=btn('','pause',()=>set_(!on));
  const set_=v=>{on=v;play.firstChild.className=`ico ico-${on?'pause':'play'}`;play.setAttribute('aria-label',on?'Peata pildid':'Käivita pildid')};
  nav.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>set_(false)));
  list.addEventListener('pointerdown',()=>set_(false));
  nav.append(play);set_(on);
  new IntersectionObserver(([e])=>seen=e.isIntersecting,{threshold:.6}).observe(list);
  setInterval(()=>{if(on&&seen&&!box.open&&!document.hidden&&!g.matches(':hover')&&!list.matches(':focus-within'))go(now()+1)},4000);
  list.addEventListener('scroll',()=>label.textContent=`${now()+1} / ${n}`,{passive:true});
});

// gallery page: the buttons filter albums in place (without JS they stay anchor links)
document.querySelectorAll('.jump').forEach(bar=>{
  bar.prepend(Object.assign(el('a',{textContent:'Kõik'}),{href:'#'}));
  const links=[...bar.querySelectorAll('a')], heads=[...document.querySelectorAll('.album')].map(a=>a.previousElementSibling);
  const filter=id=>{
    heads.forEach(h=>h.hidden=h.nextElementSibling.hidden=!!id&&h.id!==id);
    links.forEach(a=>a.setAttribute('aria-pressed',a.getAttribute('href')==='#'+id));
    console.assert(heads.filter(h=>!h.hidden).length===(id?1:heads.length),'filter');
  };
  links.forEach(a=>{a.setAttribute('role','button');a.addEventListener('click',e=>{e.preventDefault();filter(a.getAttribute('href').slice(1))})});
  filter(heads.some(h=>'#'+h.id===location.hash)?location.hash.slice(1):'');
});

// home hero video (YouTube, muted loop). Without JS or with reduced motion the photo stays.
document.querySelectorAll('.hero[data-video]').forEach(hero=>{
  if(matchMedia('(prefers-reduced-motion: reduce), (max-width:640px)').matches)return;
  const id=hero.dataset.video, img=hero.querySelector(':scope>img'), media=el('div',{className:'hero-media'});
  img.before(media);media.append(img);
  const frame=el('iframe',{title:'Taustavideo Botikust',tabIndex:-1,allow:'autoplay; encrypted-media',
    src:`https://www.youtube-nocookie.com/embed/${id}?autoplay=1&mute=1&loop=1&playlist=${id}&controls=0&rel=0&modestbranding=1&iv_load_policy=3&disablekb=1&fs=0&playsinline=1&enablejsapi=1`});
  media.append(frame);
  let on=true;
  const toggle=btn('Peata video','pause',()=>{
    on=!on;
    frame.contentWindow.postMessage(JSON.stringify({event:'command',func:on?'playVideo':'pauseVideo',args:[]}),'https://www.youtube-nocookie.com');
    toggle.firstChild.className=`ico ico-${on?'pause':'play'}`;toggle.setAttribute('aria-label',on?'Peata video':'Käivita video');
  });
  toggle.className='video-toggle';media.append(toggle);
});

// room plan: one room at a time
document.querySelectorAll('.map').forEach(map=>{
  const rooms=[...map.querySelectorAll('.map-info article')], keys=[...map.querySelectorAll('[data-room]')];
  const pick=n=>{rooms.forEach(r=>r.hidden=r.id!==`ruum-${n}`);keys.forEach(k=>k.setAttribute('aria-pressed',k.dataset.room===n));
    console.assert(rooms.filter(r=>!r.hidden).length===1,'map')};
  keys.forEach(k=>k.addEventListener('click',()=>{pick(k.dataset.room);
    const info=map.querySelector('.map-info');if(info.getBoundingClientRect().top>innerHeight*.7)info.scrollIntoView({block:'nearest'})}));
  pick('1');
});

if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
document.querySelectorAll('ul.logos').forEach(list=>{
  const m=el('div',{className:'marquee'}), track=el('div',{className:'track'}), copy=list.cloneNode(true);
  copy.setAttribute('aria-hidden','true');
  list.querySelectorAll('img').forEach(i=>i.loading='eager');copy.querySelectorAll('img').forEach(i=>{i.loading='eager';i.alt=''});
  list.before(m);list.classList.remove('rise');copy.classList.remove('rise');track.append(list,copy);m.append(track);
  const stop=el('button',{type:'button',className:'pause',textContent:'Peata liikumine'});
  stop.addEventListener('click',()=>{const p=m.classList.toggle('paused');stop.textContent=p?'Jätka liikumist':'Peata liikumine'});
  m.after(stop);
});

// Offer cards: edge-to-edge strip you swipe or step with arrows. Without JS it is still a scrolling strip.
document.querySelectorAll('.packs ul.cards').forEach(list=>{
  list.tabIndex=0;list.setAttribute('role','region');list.setAttribute('aria-label','Näidiskavad, kerides vasakule ja paremale');
  const step=dir=>{const li=list.querySelector('li');const gap=parseFloat(getComputedStyle(list).columnGap)||0;list.scrollBy({left:dir*(li.offsetWidth+gap),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};
  const prev=btn('Eelmised kavad','left',()=>step(-1)), next=btn('Järgmised kavad','right',()=>step(1));
  const rail=el('div',{className:'rail'});rail.append(prev,next);list.after(rail);
  const sync=()=>{prev.disabled=list.scrollLeft<4;next.disabled=list.scrollLeft+list.clientWidth>=list.scrollWidth-4};
  list.addEventListener('scroll',sync,{passive:true});addEventListener('resize',sync);sync();
});
})();
