/* Ô nhập số nhận cả dấu phẩy thập phân: 2,5 được hiểu là 2.5 */
(function(){
  var HOP=/^-?\d*\.?\d*$/;
  function doi(el){
    if(el.getAttribute('type')!=='number')return;
    var v=el.value;
    if(!el.hasAttribute('inputmode'))el.setAttribute('inputmode','decimal');
    el.setAttribute('data-so','');
    el.setAttribute('type','text');
    el.setAttribute('autocomplete','off');
    el.value=v;
  }
  function quet(n){
    if(n.nodeType!==1)return;
    if(n.matches('input[type=number]'))doi(n);
    n.querySelectorAll('input[type=number]').forEach(doi);
  }
  function la(e){var t=e.target;return t&&t.hasAttribute&&t.hasAttribute('data-so')?t:null;}
  document.addEventListener('beforeinput',function(e){var el=la(e);if(el)el._cu=el.value;},true);
  function sua(e){
    var el=la(e);if(!el)return;
    var v=el.value.replace(/\s/g,'').replace(/,/g,'.').replace(/\u2212/g,'-');
    if(!HOP.test(v))v=el._cu||'';
    if(v!==el.value){
      var p=el.selectionStart;el.value=v;
      try{if(document.activeElement===el)el.setSelectionRange(p,p);}catch(_){}
    }
    el._cu=v;
  }
  document.addEventListener('input',sua,true);
  document.addEventListener('change',sua,true);
  quet(document.documentElement);
  new MutationObserver(function(ds){ds.forEach(function(d){d.addedNodes.forEach(quet);});}).observe(document.documentElement,{childList:true,subtree:true});
})();
