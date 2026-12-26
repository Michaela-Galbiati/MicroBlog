"use strict";
const normalize = value=>value.normalize("NFD").replace(/\p{Diacritic}/gu,"").toLowerCase().trim();
const query=document.querySelector("#query"),category=document.querySelector("#category"),cards=[...document.querySelectorAll("[data-article]")];
if(query&&category){
 const params=new URLSearchParams(location.search);
 const cat=params.get("tema");
 if([...category.options].some(o=>o.value===cat))category.value=cat;
 query.value=(params.get("q")||"").slice(0,100);
 function filter(){
  const words=normalize(query.value).split(/\s+/).filter(Boolean);
  let count=0;
  cards.forEach(card=>{const match=(category.value==="all"||category.value===card.dataset.category)&&words.every(word=>normalize(card.dataset.search).includes(word));card.hidden=!match;if(match)count++});
  document.querySelector("#result").textContent=count===1?"1 artigo encontrado":count+" artigos encontrados";
  document.querySelector("#empty").hidden=count!==0;
  const p=new URLSearchParams();if(query.value)p.set("q",query.value);if(category.value!=="all")p.set("tema",category.value);history.replaceState(null,"",location.pathname+(p.size?"?"+p.toString():""));
 }
 query.addEventListener("input",filter);category.addEventListener("change",filter);
 document.querySelector("#clear").addEventListener("click",()=>{query.value="";category.value="all";filter();query.focus()});
 document.querySelector(".controls").hidden=false;filter();
}
const toggle=document.querySelector(".menu-toggle");
toggle.hidden=false;toggle.addEventListener("click",()=>{const expanded=toggle.getAttribute("aria-expanded")==="true";toggle.setAttribute("aria-expanded",String(!expanded));document.querySelector("#nav").classList.toggle("expanded",!expanded)});
const dialog=document.querySelector("#image-dialog"),large=document.querySelector("#large-image"),dialogTitle=document.querySelector("#image-title"),caption=document.querySelector("#image-credit"),close=document.querySelector(".close-modal");
let previous,priorOverflow;
document.querySelectorAll(".photo-zoom").forEach(button=>button.addEventListener("click",()=>{
 const image=button.querySelector("img");previous=button;priorOverflow=document.body.style.overflow;
 large.src=image.src;large.alt=image.alt;dialogTitle.textContent=image.alt;
 caption.replaceChildren(...[...button.parentElement.querySelector("figcaption").childNodes].map(node=>node.cloneNode(true)));
 dialog.showModal();document.body.style.overflow="hidden";close.focus();
}));
close.addEventListener("click",()=>dialog.close());
dialog.addEventListener("click",event=>{if(event.target===dialog){const rect=dialog.getBoundingClientRect();if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)dialog.close()}});
dialog.addEventListener("close",()=>{document.body.style.overflow=priorOverflow||"";previous?.focus();large.removeAttribute("src")});
const reduced=matchMedia("(prefers-reduced-motion: reduce)").matches;
if(!reduced&&"IntersectionObserver" in window){
 const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add("in-view");observer.unobserve(entry.target)}}),{threshold:.09});
 document.querySelectorAll(".reveal").forEach((item)=>observer.observe(item));
}
const progress=document.querySelector(".read-progress");
function progressUpdate(){const max=document.documentElement.scrollHeight-innerHeight;progress.style.transform="scaleX("+(max>0?Math.min(1,Math.max(0,scrollY/max)):0)+")";}
addEventListener("scroll",progressUpdate,{passive:true});addEventListener("resize",progressUpdate);progressUpdate();

;window.__mgMenuOptions={"bg": "#182b65", "fg": "#fff8e8", "accent": "#f4b858", "title": "MicroBlog"};
;(()=>{
  if(window.__mgMenuInstalled)return;window.__mgMenuInstalled=true;
  const opts=window.__mgMenuOptions||{}, mobile=matchMedia('(max-width:800px)');
  let original=null,trigger=null,layer=null,scrollBefore='',open=false;
  const label='Menu', cleanName=n=>(n.innerText||n.textContent||'').trim().replace(/\s+/g,' ');
  const init=()=>{
    const nav=document.querySelector('header nav[aria-label], .sidebar nav[aria-label]');
    if(!nav||!nav.querySelector('a[href]')){if(open)close(false);return}
    if(nav===original&&trigger?.isConnected)return;
    if(open)close(false);
    trigger?.remove();original=nav;
    nav.setAttribute('data-mg-menu-source','');document.documentElement.setAttribute('data-mg-menu-ready','');
    const sidebar=!!nav.closest('.sidebar');document.documentElement.classList.toggle('mg-sidebar-menu',sidebar);
    trigger=document.createElement('button');trigger.className='mg-menu-open';trigger.type='button';trigger.setAttribute('aria-expanded','false');trigger.setAttribute('aria-controls','mg-menu-layer');trigger.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span>Menu</span>';
    if(sidebar){const old=document.querySelector('header .mobile-toggle');if(old)old.after(trigger);else document.querySelector('header')?.append(trigger)}
    else nav.before(trigger);
    trigger.addEventListener('click',show);
  };
  function ensure(){
    if(layer)return;
    layer=document.createElement('dialog');layer.className='mg-menu-layer';layer.id='mg-menu-layer';layer.setAttribute('aria-labelledby','mg-menu-title');
    layer.style.setProperty('--mg-nav-bg',opts.bg||'#fefcf9');layer.style.setProperty('--mg-nav-fg',opts.fg||'#18253b');layer.style.setProperty('--mg-nav-accent',opts.accent||'#6ea4ec');
    layer.innerHTML='<div class="mg-menu-head"><strong class="mg-menu-title" id="mg-menu-title"></strong><button type="button" class="mg-menu-close" aria-label="Fechar menu">×</button></div><div class="mg-menu-links"></div>';
    layer.querySelector('.mg-menu-title').textContent=opts.title||label;
    layer.querySelector('.mg-menu-close').addEventListener('click',()=>close(true));
    layer.addEventListener('cancel',e=>{e.preventDefault();close(true)});
    layer.addEventListener('click',e=>{if(e.target===layer){const r=layer.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close(true)}});
    layer.addEventListener('keydown',e=>{if(e.key!=='Tab')return;const all=[...layer.querySelectorAll('button,a[href]')];if(!all.length)return;if(e.shiftKey&&document.activeElement===all[0]){e.preventDefault();all.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===all.at(-1)){e.preventDefault();all[0].focus()}});
    document.body.append(layer);
  }
  function show(){if(open||!mobile.matches||!original?.isConnected)return;
    ensure();const list=layer.querySelector('.mg-menu-links');list.replaceChildren();
    const entries=[...original.querySelectorAll('a[href]')];
    if(original.closest('.sidebar'))entries.push(...original.closest('.sidebar').querySelectorAll('.side-bottom button'));
    for(const item of entries){const kind=item.matches('a')?'a':'button';const link=document.createElement(kind);if(kind==='a')link.href=item.href;else link.type='button';
      link.textContent=cleanName(item)||item.getAttribute('aria-label')||'Opção';if(item.getAttribute('aria-current'))link.setAttribute('aria-current',item.getAttribute('aria-current'));
      link.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();close(false);item.click()});list.append(link)}
    if(typeof layer.showModal!=='function')return;
    open=true;scrollBefore=document.documentElement.style.overflow;document.documentElement.classList.add('mg-menu-scroll');trigger.setAttribute('aria-expanded','true');layer.showModal();layer.querySelector('.mg-menu-close').focus();
  }
  function close(restore=true){if(!open)return;open=false;layer?.close();document.documentElement.classList.remove('mg-menu-scroll');document.documentElement.style.overflow=scrollBefore;trigger?.setAttribute('aria-expanded','false');if(restore&&trigger?.isConnected&&mobile.matches)trigger.focus({preventScroll:true})}
  mobile.addEventListener('change',()=>close(false));window.addEventListener('hashchange',()=>close(false));window.addEventListener('popstate',()=>close(false));
  const run=()=>{init();new MutationObserver(init).observe(document.body,{childList:true,subtree:true})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run,{once:true});else run();
})()

