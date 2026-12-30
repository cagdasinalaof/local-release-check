document.documentElement.classList.add('js');
document.querySelectorAll('button[data-copy]').forEach(button=>{
  button.addEventListener('click',async()=>{
    const node=document.getElementById(button.dataset.copy);
    if(!node)return;
    const previous=button.textContent;
    try {await navigator.clipboard.writeText(node.textContent.trim());button.textContent=button.dataset.after;setTimeout(()=>button.textContent=previous,1800);}
    catch {const range=document.createRange();range.selectNodeContents(node);const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);}
  });
});
