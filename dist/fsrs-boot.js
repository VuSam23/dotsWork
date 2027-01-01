/* Classic-script app bootstrap: app.js cannot read/write learner storage
   until official FSRS initialization completes. The normal scripts retain
   their global lexical bindings in browser classic-script scope. */
(()=>{
 'use strict';
 const main=document.querySelector('main'),settings=document.querySelector('.tools button');
 if(settings)settings.disabled=true;
 if(main){main.setAttribute('aria-busy','true');main.textContent='Đang khởi động bộ xếp lịch FSRS-7…';}
 function fail(err){
  console.error('FSRS boot failed',err);
  if(main){main.setAttribute('aria-busy','false');main.textContent='Không thể khởi động FSRS-7. Hồ sơ trên trình duyệt chưa bị ghi đè. Hãy kiểm tra kết nối và tải lại trang.'}
 }
 try{
  Engine.ready.then(()=>{
   const revision=document.querySelector('meta[name=revision]')?.content||'local';
   const script=document.createElement('script');
   script.src='app.js?v='+encodeURIComponent(revision);
   script.onerror=()=>fail(Error('Cannot load app.js'));
   script.onload=()=>{if(globalThis.HanziAppReady!==true){fail(Error('App initialization did not complete'));return}if(main)main.setAttribute('aria-busy','false');if(settings)settings.disabled=false};
   document.body.appendChild(script);
  }).catch(fail);
 }catch(err){fail(err)}
})();
