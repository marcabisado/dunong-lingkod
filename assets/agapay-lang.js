/* Dunong Agapay: one English / Tagalog choice for the whole site. Made by Dunong (https://dunong.org).
   - [data-ab="en"] and [data-ab="tl"] blocks: only the chosen language shows.
   - [data-tl="…"] on an element: its Tagalog HTML; the English stays in the page for search engines.
   - [data-tl-href] on a link: its Tagalog address.
   - [data-ag-lang="en|tl"] buttons switch the language. Apps with their own switch call AgapayLang.set(). */
(function(){
  var K='agapay-lang',OLD=['certmaker-lang','idmaker-lang','register-lang','raffle-lang','raffle-join-lang','sermonslides-lang','songs-lang','presenter-lang','agapay-guide-lang'];
  function norm(v){return v==='tl'||v==='fil'?'tl':v==='en'?'en':''}
  function get(){
    try{var v=norm(localStorage.getItem(K));if(v)return v;
      for(var i=0;i<OLD.length;i++){v=norm(localStorage.getItem(OLD[i]));if(v)return v}}catch(e){}
    return /^(tl|fil)/i.test(navigator.language||'')?'tl':'en';
  }
  var cur='';
  function show(l){
    l=norm(l)||'en';cur=l;
    var ab=document.querySelectorAll('[data-ab]');for(var i=0;i<ab.length;i++)ab[i].hidden=ab[i].getAttribute('data-ab')!==l;
    var t=document.querySelectorAll('[data-tl]');for(i=0;i<t.length;i++){var e=t[i];if(e._en==null)e._en=e.innerHTML;var h=l==='tl'?e.getAttribute('data-tl'):e._en;if(e.innerHTML!==h)e.innerHTML=h}
    var a=document.querySelectorAll('[data-tl-href]');for(i=0;i<a.length;i++){var x=a[i];if(x._en==null)x._en=x.getAttribute('href');x.setAttribute('href',l==='tl'?x.getAttribute('data-tl-href'):x._en)}
    var at=document.querySelectorAll('[data-tl-aria]');for(i=0;i<at.length;i++){var y=at[i];if(y._ena==null)y._ena=y.getAttribute('aria-label');y.setAttribute('aria-label',l==='tl'?y.getAttribute('data-tl-aria'):y._ena)}
    var b=document.querySelectorAll('[data-ag-lang]');for(i=0;i<b.length;i++)b[i].setAttribute('aria-pressed',b[i].getAttribute('data-ag-lang')===l?'true':'false');
    if(document.documentElement.hasAttribute('data-ag-doclang'))document.documentElement.lang=l==='tl'?'fil':'en';
    try{document.dispatchEvent(new CustomEvent('agapaylang',{detail:l}))}catch(e){}
  }
  function set(l){l=norm(l)||'en';try{localStorage.setItem(K,l)}catch(e){}show(l)}
  window.AgapayLang={get:get,set:set,show:show,now:function(){return cur||get()}};
  document.addEventListener('click',function(e){var b=e.target&&e.target.closest&&e.target.closest('[data-ag-lang]');if(b){e.preventDefault();set(b.getAttribute('data-ag-lang'))}});
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){show(get())});else show(get());
})();
