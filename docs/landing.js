const tabs=document.querySelectorAll('nav button');
tabs.forEach((tab,i)=>tab.onclick=()=>{
 tabs.forEach(t=>t.setAttribute('aria-pressed',String(t===tab)));
 document.querySelectorAll('aside').forEach((a,j)=>a.hidden=i!==j);
});
const field=document.querySelector('textarea'),statusLine=document.querySelector('[role=status]');
document.querySelector('#copy').onclick=async()=>{
 try{await navigator.clipboard.writeText(field.value);statusLine.textContent=field.dataset.copied}
 catch{document.querySelector('details').open=true;field.focus();field.select();statusLine.textContent=field.dataset.manual}
};
