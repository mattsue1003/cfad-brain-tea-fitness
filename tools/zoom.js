const ZSEL='.card,.lead,.rule,.bubble,.step,.lv .h,.lovecard,.qc,.day,.cell,.menu,.risk,.bars,.callbox,.pcard,.myth';
const ZCLICK='.card,.lead,.rule,.bubble,.step,.lv .h,.menu,.risk,.bars';
function zItems(){return [...S[cur].querySelectorAll(ZSEL)].filter(x=>!x.parentElement.closest(ZSEL)||x.matches('.card'));}
function openClone(c){zc=c;zin.classList.add('cl');zin.innerHTML='';zoom.classList.add('on');
  if(c.matches('.lead,.rule,.bubble,.lv .h')){zin.classList.remove('cl');zin.innerHTML='<div class="zt">'+c.innerHTML+'</div>';zoom.classList.add('on');zin.style.setProperty('--fs','40px');let lo=30,hi=120;const ok=()=>zin.scrollHeight<=zin.clientHeight+1&&zin.scrollWidth<=zin.clientWidth+1;for(let i=0;i<10;i++){const m=(lo+hi)/2;zin.style.setProperty('--fs',m+'px');ok()?lo=m:hi=m;}zin.style.setProperty('--fs',lo+'px');return;}
  const pc=c.parentElement,w=document.createElement('div');w.className=(pc.matches('.slide')?'':pc.className.replace(/\bon\b/,''))+' zw';const k=c.cloneNode(true);
  Object.assign(k.style,{width:c.offsetWidth+'px',height:c.offsetHeight+'px',position:'relative',left:'auto',top:'auto',transform:'none',animation:'none',margin:'0'});
  w.appendChild(k);zin.appendChild(w);
  const sc=Math.min((zin.clientWidth-60)/c.offsetWidth,(zin.clientHeight-60)/c.offsetHeight,3.2);
  Object.assign(w.style,{width:c.offsetWidth+'px',height:c.offsetHeight+'px',transform:'scale('+sc+')'});}
function stepZoom(d){const cs=zItems();const k=cs.indexOf(zc)+d;if(cs[k])openZoom(cs[k]);}
let lp=null,lpFired=false,lpX=0,lpY=0;
const unhold=()=>{clearTimeout(lp);document.querySelectorAll('.zhold').forEach(x=>x.classList.remove('zhold'));};
stage.addEventListener('pointerdown',e=>{if(zoom.contains(e.target))return;const c=e.target.closest(ZSEL);if(!c||e.target.closest('a,button'))return;
  lpFired=false;lpX=e.clientX;lpY=e.clientY;c.classList.add('zhold');clearTimeout(lp);lp=setTimeout(()=>{lpFired=true;c.classList.remove('zhold');openZoom(c);},450);});
['pointerup','pointercancel','pointerleave'].forEach(t=>stage.addEventListener(t,unhold));
stage.addEventListener('pointermove',e=>{if(Math.hypot(e.clientX-lpX,e.clientY-lpY)>12)unhold();});
stage.addEventListener('click',e=>{if(lpFired){lpFired=false;e.stopPropagation();e.preventDefault();}},true);
stage.addEventListener('contextmenu',e=>{if(e.target.closest(ZSEL))e.preventDefault();});
stage.addEventListener('click',e=>{const c=e.target.closest(ZCLICK);if(c&&!zoom.contains(c)&&!e.target.closest('a,button'))openZoom(c);});
