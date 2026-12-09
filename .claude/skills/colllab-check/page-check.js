// Paste into the browser pane's javascript_tool on http://localhost:8765/
// Visits every page, scrolls it through, then reports per page:
// media count, broken images, sideways overflow, text under 14 px, visible placeholders.
// Run it once at desktop width and once at 375 px (resize_window preset "mobile", reload first).
const routes=['','#about','#timeline','#keramat','#playscape','#duologue','#bamboo','#flowscape','#paws-eden','#star-of-the-sea','#cambodia','#sinderut','#nyamok','#new-villages','#renrenji','#sinmin','#unreel','#gap-space','#charcoal','#reel-life','#shoka','#rezeki'];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const urls=new Set(), out={};
const PH=/\b(tbc|to confirm|lorem|placeholder|add email|xxx|todo)\b/i;
for(const r of routes){
  location.hash=r; await sleep(1200);
  const H=document.documentElement.scrollHeight;
  for(let y=0;y<H;y+=innerHeight){scrollTo(0,y); await sleep(100);}
  const list=[];
  document.querySelectorAll('img').forEach(i=>{const u=i.currentSrc||i.src; if(u) list.push(u);});
  document.querySelectorAll('video').forEach(v=>{if(v.src) list.push(v.src); if(v.poster) list.push(v.poster); v.querySelectorAll('source').forEach(s=>list.push(s.src));});
  document.querySelectorAll('*').forEach(e=>{const m=getComputedStyle(e).backgroundImage.match(/url\("?([^")]+)"?\)/); if(m) list.push(m[1]);});
  list.forEach(u=>urls.add(u));
  const W=innerWidth;
  const overflow=[...document.querySelectorAll('body *')].filter(e=>{
    const b=e.getBoundingClientRect(); if(!e.offsetParent||!b.width||b.right<=W+1||getComputedStyle(e).position==='fixed') return false;
    for(let p=e.parentElement;p;p=p.parentElement){if(/hidden|auto|scroll|clip/.test(getComputedStyle(p).overflowX)) return false;} return true;
  }).slice(0,3).map(e=>e.tagName+'.'+e.className);
  const small=new Set();
  if(W<600) document.querySelectorAll('body *').forEach(e=>{
    if(!e.offsetParent||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())) return;
    const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<14) small.add(fs+'px "'+e.textContent.trim().slice(0,30)+'"');
  });
  const text=document.body.innerText; const ph=[...new Set((text.match(new RegExp('.{0,30}'+PH.source+'.{0,30}','gi'))||[]))];
  out[r||'home']={media:list.length,
    broken:[...document.querySelectorAll('img')].filter(i=>i.complete&&i.naturalWidth===0&&(i.currentSrc||i.src)).map(i=>i.currentSrc||i.src),
    pageWidth:document.documentElement.scrollWidth, viewport:W, overflow, under14px:[...small].slice(0,8), placeholders:ph};
}
const missing=[];
for(const u of urls){ if(!u.startsWith(location.origin)) continue; const res=await fetch(u,{method:'HEAD'}); if(!res.ok) missing.push(res.status+' '+u.replace(location.origin,'')); }
JSON.stringify({pages:out, mediaChecked:urls.size, missing},null,1);
