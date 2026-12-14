(function () {
  'use strict';
  const mobile = matchMedia('(max-width: 720px)');
  const narrow = matchMedia('(max-width: 924px)');
  const toggle = document.querySelector('.abd-top-toggle');
  const links = document.querySelector('.abd-main-links');
  const topics = document.querySelector('.abd-topic-menu');
  function syncMenu() {
    if (!toggle || !links) return;
    toggle.hidden = !mobile.matches;
    links.hidden = mobile.matches;
    toggle.setAttribute('aria-expanded', String(!links.hidden));
  }
  if (toggle && links) {
    syncMenu();
    toggle.addEventListener('click', () => {
      links.hidden = !links.hidden;
      toggle.setAttribute('aria-expanded', String(!links.hidden));
    });
    mobile.addEventListener('change', syncMenu);
  }
  if (topics) {
    topics.open = !narrow.matches;
    narrow.addEventListener('change', () => { topics.open = !narrow.matches; });
    const targets = Array.from(topics.querySelectorAll('a[href^="#"]')).map(a => ({a, el:document.getElementById(a.hash.slice(1))})).filter(x=>x.el);
    function setActive(id) {
      targets.forEach(({a,el}) => { if(el.id===id) a.setAttribute('aria-current','location'); else a.removeAttribute('aria-current'); });
    }
    function updateActive() {
      if (!targets.length) return;
      let current=targets[0];
      const threshold=Math.min(150, window.innerHeight*.3);
      targets.forEach(t=>{if(t.el.getBoundingClientRect().top<=threshold) current=t;});
      if (window.scrollY+window.innerHeight>=document.documentElement.scrollHeight-4 && window.scrollY>0) current=targets[targets.length-1];
      setActive(current.el.id);
    }
    let ticking=false;
    addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(()=>{updateActive();ticking=false;});}}, {passive:true});
    addEventListener('resize', updateActive);
    targets.forEach(({a,el})=>a.addEventListener('click',()=>{setActive(el.id); if(narrow.matches) topics.open=false;}));
    updateActive();
  }
  // Make the existing homepage avatar and name clickable without changing its image structure.
  const avatar=document.querySelector('.profile_box > .author__avatar');
  if(avatar && !avatar.querySelector('a')) {
    if(getComputedStyle(avatar).position==='static') avatar.style.position='relative';
    const a=document.createElement('a'); a.href='/';a.className='abd-profile-home-hit';a.setAttribute('aria-label','Return to homepage');avatar.append(a);
  }
  const name=document.querySelector('.profile_box .author__name');
  if(name && !name.querySelector('a')) {const a=document.createElement('a');a.href='/';a.className='abd-profile-name-link';a.textContent=name.textContent;name.replaceChildren(a);}
  function bindDemo(el, update) {
    const controls=Array.from(el.querySelectorAll('input[type="range"]'));
    const refresh=()=>{controls.forEach(c=>{const o=el.querySelector('[data-value="'+c.name+'"]');if(o)o.textContent=c.value+(c.dataset.unit||'');});update(el,Object.fromEntries(controls.map(c=>[c.name,Number(c.value)])));};
    controls.forEach(c=>c.addEventListener('input',refresh));refresh();
  }
  const cap=document.querySelector('[data-demo="capacitive"]');
  if(cap) bindDemo(cap,(el,v)=>{
    const d=v.compression/100, y=40+85*d;
    el.querySelector('[data-top]').setAttribute('y',y);
    el.querySelector('[data-dielectric]').setAttribute('y',y+10);
    el.querySelector('[data-dielectric]').setAttribute('height',85*(1-d));
    el.querySelectorAll('[data-field]').forEach(p=>p.setAttribute('y1',y+10));
    el.querySelector('[data-result]').textContent='C / C₀ = '+(1/(1-d)).toFixed(2);
  });
  const opt=document.querySelector('[data-demo="optical"]');
  if(opt) bindDemo(opt,(el,v)=>{
    // An explicitly hypothetical channel response, not a reconstruction algorithm.
    const x=40+v.position*2.4, amount=v.pressure/100;
    const touch=el.querySelector('[data-touch]');touch.setAttribute('cx',x);touch.setAttribute('rx',10+12*amount);touch.setAttribute('opacity',amount?'.7':'0');
    const vals=[];el.querySelectorAll('[data-ray]').forEach((ray,i)=>{const c=40+i*48;const signal=1-.8*amount*Math.exp(-Math.pow((x-c)/55,2));ray.setAttribute('opacity',signal);vals.push(Math.round(signal*100));});
    el.querySelector('[data-result]').textContent='Relative channel signals: '+vals.join(' · ')+' %';
  });
  const pal=document.querySelector('[data-demo="palpation"]');
  if(pal) bindDemo(pal,(el,v)=>{
    const delta=v.indent, yy=83+delta*7;
    el.querySelector('[data-probe]').setAttribute('height',yy-10);
    el.querySelector('[data-tissue]').setAttribute('d',`M15 83 Q85 83 130 ${yy} H190 Q235 83 305 83 V180 H15 Z`);
    const force=v.modulus*1000*100e-6*delta/20;
    el.querySelector('[data-result]').textContent='Force = '+force.toFixed(2)+' N';
  });
})();
