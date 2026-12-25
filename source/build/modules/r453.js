<script>
/* ============ R453 · THE CODE PAGE'S IDEA KEYS WRITE IN THE LANGUAGE CHOSEN (Ingenium 8.74, Phaistos 3.68, 23 December 2026) ============
   Her words (23 December 2026): "there are still large sections of both apps that are still showing up in English when the app is set to
   another language, please fix that."
   The four idea keys on the Code page (Find and fix any errors in the console, and the three beside it) are drawn by ccHello in the base
   page. Their words now have lines of their own in each language, so the keys read in the language chosen. A press puts the key's English
   words into the message box, because the key keeps its English line for the box; so a press now puts the words of the language chosen
   there instead, as the key shows them. In English nothing changes, and words without a line in the language chosen stay as they are. */
(function(){
  var W=window,D=document,o=W.ccHello;
  if(typeof o!=="function"||o.__r453)return;
  function inLang(){
    var L=W.IngLang;if(!L||typeof L.lang!=="function"||L.lang()==="en"||typeof L.has!=="function")return;
    var ci=D.getElementById("chatInput");if(!ci)return;
    var en=String(ci.value||"");if(!en||!L.has(en))return;
    var t=L.t(en);if(!t||t===en)return;
    ci.value=t;try{ci.dispatchEvent(new Event("input",{bubbles:true}));}catch(_){}
  }
  var n=function(c){
    var w=o.apply(this,arguments);
    /* the key's own press runs first and writes its English words; this one, added after it, puts them in the language chosen */
    try{if(w&&w.querySelectorAll)w.querySelectorAll(".cc-idea").forEach(function(k){k.addEventListener("click",inLang);});}catch(e){}
    return w;};
  n.__r453=1;W.ccHello=n;
})();
</script>
