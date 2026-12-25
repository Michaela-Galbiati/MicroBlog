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
