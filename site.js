const root=document.documentElement, es=root.lang==="es";
function setTheme(t){root.dataset.theme=t;const b=document.querySelector("#theme");if(b){b.setAttribute("aria-pressed",String(t==="light"));b.textContent=es?(t==="light"?"Modo oscuro":"Modo claro"):(t==="light"?"Dark mode":"Light mode")}}
let saved;try{saved=localStorage.getItem("sc31-theme")}catch{}
setTheme(saved==="light"?"light":"dark");
document.querySelector("#theme").addEventListener("click",()=>{const t=root.dataset.theme==="light"?"dark":"light";setTheme(t);try{localStorage.setItem("sc31-theme",t)}catch{}});
const alt=document.querySelector("#language");function sync(){alt.href=alt.dataset.path+location.hash}sync();window.addEventListener("hashchange",sync);
const status=document.querySelector("#share-status");
document.querySelector("#share").addEventListener("click",async()=>{try{await navigator.clipboard.writeText(location.href);status.textContent=es?"Enlace copiado.":"Link copied."}catch{const f=document.querySelector("#share-url");f.hidden=false;f.value=location.href;f.focus();f.select();status.textContent=es?"Copia el enlace seleccionado.":"Copy the selected link."}});
document.querySelector("#print").addEventListener("click",()=>window.print());
const filter=document.querySelector("#filter"), groups=[...document.querySelectorAll(".source-group")];
filter.addEventListener("input",()=>{const norm=s=>s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");const q=norm(filter.value.trim());let matches=0;for(const group of groups){const rows=[...group.querySelectorAll("li")];let n=0;for(const row of rows){const ok=!q||norm(row.textContent+" "+group.querySelector("summary").textContent).includes(q);row.hidden=!ok;n+=Number(ok)}matches+=n;group.hidden=!n;if(q&&n)group.open=true}document.querySelector("#no-sources").hidden=matches!==0});
