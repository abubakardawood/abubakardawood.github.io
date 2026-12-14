(function(){
  'use strict';
  const controls=document.querySelector('.pub-controls');
  if(!controls) return;
  const search=document.getElementById('pub-search'), type=document.getElementById('pub-type'), year=document.getElementById('pub-year'), count=document.getElementById('pub-result-count');
  const records=[...document.querySelectorAll('.pub-record')];
  function update(){
    const words=search.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
    let visible=0;
    records.forEach(r=>{
      const match=(!type.value||r.dataset.type===type.value)&&(!year.value||r.dataset.year===year.value)&&words.every(w=>r.textContent.toLocaleLowerCase().includes(w));
      r.hidden=!match; if(match) visible++;
    });
    count.textContent=visible+' of '+records.length+' records shown';
  }
  controls.hidden=false;
  search.addEventListener('input',update);type.addEventListener('change',update);year.addEventListener('change',update);update();
})();
