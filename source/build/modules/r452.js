<script>
/* ============ R452 · THE WEB SEARCH ANSWERS AGAIN (Ingenium 8.70, Phaistos 3.64, 22 December 2026) ============
   Her words (22 December 2026), with a picture of Phaistos on her Windows laptop: "Phaistos does not seem to work and go online when I have
   web search on in the chat pages. To be more specific, when I request anything online it keeps on saying that the web search can't be
   reached and that no sources were found."
   What was found, tested on 22 December 2026:
   - DuckDuckGo's page without scripts (html.duckduckgo.com) answered the app's plain lookup (a GET) with its challenge ("Unfortunately,
     bots use DuckDuckGo too"), each time it was tried. The same search sent as the form that page sends itself (a POST), under the app's
     own name, came back with ten results in five tries of five, on that page and on its lighter page (lite.duckduckgo.com). Under the
     browser's name that the computer apps' relay lends, the form was refused three times in four.
   - Wikipedia refused that lent browser name: "We suspect this request is automated: if so, please respect our robot policy"
     (https://w.wiki/4wJS). It asks a program to say what it is, so the app now names itself: Api-User-Agent, and User-Agent through the
     computer apps' relay and the phone apps' own network layer. A browser keeps its own name, and nothing changes there.
   - The search that labels each source (scholarly sources and the web) read the web search's reason from a copy that did not carry it,
     so every failure said "no sources were found". build_page.py R870 mends that line, so the real reason is shown.
   So DuckDuckGo is asked with the form, under the app's name and version; if it refuses or finds nothing, its lighter page is asked the
   same way; a Brave key that fails falls back to DuckDuckGo; Wikipedia is asked under the app's name; and only when all of these give
   nothing, DuckDuckGo's documented short answers (api.duckduckgo.com: a summary from a named source) are asked before the reply goes on
   from the model alone. The same words of her message go to the same services as before; nothing else is sent. */
(function(){
  var W=window;
  if(typeof netFetch!=="function"||typeof webSearch!=="function")return;
  function mode(){try{return typeof netMode==="function"?netMode():"web";}catch(e){return "web";}}
  /* the app's own name and version: Phaistos in Phaistos */
  function me(){var phx=typeof W.PHX_VERSION==="string"&&W.PHX_VERSION;
    return (phx?"Phaistos/"+phx:"Ingenium/"+(typeof ING_VERSION==="string"?ING_VERSION:""))+" (The Offline Project; local model app)";}
  /* a browser sends its own name and may not be given another; the relay and the phone apps send the app's */
  function heads(more,wiki){var h={"Accept-Language":navigator.language||"en"};
    if(mode()!=="web"){h["User-Agent"]=me();if(wiki)h["Api-User-Agent"]=me();}
    for(var k in more)if(Object.prototype.hasOwnProperty.call(more,k))h[k]=more[k];
    return h;}
  var BOT="DuckDuckGo asked to confirm that a person is searching, which an app cannot do";
  function refused(r,t){return r.status===202||/anomaly-modal|bots use DuckDuckGo/i.test(t);}
  function where(href){var url=String(href||""),m=/[?&]uddg=([^&]+)/.exec(url);
    if(m){try{url=decodeURIComponent(m[1]);}catch(e){return "";}}
    if(/^\/\//.test(url))url="https:"+url;
    return (/^https?:\/\//i.test(url)&&!/duckduckgo\.com\/y\.js/.test(url))?url:"";}
  function words(el){return el?String(el.textContent||"").replace(/\s+/g," ").trim():"";}
  function readFull(t,n){var doc=new DOMParser().parseFromString(t,"text/html"),out=[];
    doc.querySelectorAll(".result").forEach(function(div){if(out.length>=n||/\bresult--ad\b/.test(div.className))return;
      var a=div.querySelector("a.result__a");if(!a)return;var url=where(a.getAttribute("href"));
      if(url)out.push({title:words(a),url:url,snippet:words(div.querySelector(".result__snippet"))});});
    return out;}
  function readLite(t,n){var doc=new DOMParser().parseFromString(t,"text/html"),out=[];
    doc.querySelectorAll("a.result-link").forEach(function(a){if(out.length>=n)return;var url=where(a.getAttribute("href"));if(!url)return;
      var row=a.closest("tr"),sn=null;
      for(var r=row&&row.nextElementSibling,i=0;r&&i<3&&!sn;r=r.nextElementSibling,i++){if(r.querySelector("a.result-link"))break;sn=r.querySelector(".result-snippet");}
      out.push({title:words(a),url:url,snippet:words(sn)});});
    return out;}
  function form(url,q){
    return netFetch(url,{method:"POST",headers:heads({"Accept":"text/html","Content-Type":"application/x-www-form-urlencoded"}),body:"q="+encodeURIComponent(q),timeout:20})
      .then(function(r){return r.text().then(function(t){return {r:r,t:t};});});}
  W.ddgSearch=function(q,n){var why="";
    return form("https://html.duckduckgo.com/html/",q).then(function(a){
      if(a.r.ok&&!refused(a.r,a.t)){var got=readFull(a.t,n);if(got.length)return got;}
      else why=refused(a.r,a.t)?BOT:"DuckDuckGo answered "+a.r.status;
      return form("https://lite.duckduckgo.com/lite/",q).then(function(b){
        if(refused(b.r,b.t))throw new Error(BOT);
        if(!b.r.ok)throw new Error(why||("DuckDuckGo answered "+b.r.status));
        return readLite(b.t,n);});});};
  W.wikiSearch=function(q,n){var lang=((navigator.language||"en").split("-")[0]||"en").replace(/[^a-z]/g,"")||"en";
    function clean(s){try{return stripTags(s);}catch(e){return String(s||"").replace(/<[^>]+>/g,"").replace(/\s+/g," ").trim();}}
    function at(l){return netFetch("https://"+l+".wikipedia.org/w/api.php?action=query&list=search&format=json&origin=*&srlimit="+n+"&srsearch="+encodeURIComponent(q),{headers:heads({},true),timeout:20})
      .then(function(r){if(!r.ok)throw new Error("Wikipedia answered "+r.status);return r.json();}).then(function(d){
        return ((d&&d.query&&d.query.search)||[]).map(function(x){return {title:x.title+" (Wikipedia)",url:"https://"+l+".wikipedia.org/wiki/"+encodeURIComponent(x.title.replace(/ /g,"_")),snippet:clean(x.snippet)};});});}
    return at(lang).then(function(r){return (r.length||lang==="en")?r:at("en");},function(e){if(lang!=="en")return at("en");throw e;});};
  /* DuckDuckGo's documented short answers: only a summary that names its source and its address */
  function answers(q){
    return netFetch("https://api.duckduckgo.com/?q="+encodeURIComponent(q)+"&format=json&no_html=1&skip_disambig=1&t="+(W.PHX_VERSION?"phaistos":"ingenium"),{headers:heads({"Accept":"application/json"}),timeout:20})
      .then(function(r){if(!r.ok)throw new Error("DuckDuckGo answered "+r.status);return r.json();}).then(function(d){d=d||{};
        var out=[];if(d.AbstractText&&/^https?:\/\//i.test(String(d.AbstractURL||"")))out.push({title:(d.Heading||q)+(d.AbstractSource?" ("+d.AbstractSource+")":""),url:d.AbstractURL,snippet:String(d.AbstractText)});
        return out;});}
  W.webSearch=function(q,n){var key="",errs=[],web=mode()==="web";
    try{key=(state.search&&String(state.search.braveKey||"").trim())||"";}catch(e){}
    function keep(e){errs.push(e&&e.message?e.message:String(e));return [];}
    var first=web?Promise.resolve([]):key?braveSearch(q,n,key).catch(function(e){keep(e);return W.ddgSearch(q,n).catch(keep);}):W.ddgSearch(q,n).catch(keep);
    return Promise.all([first,W.wikiSearch(q,key?2:3).catch(keep)]).then(function(rs){var all=rs[0].concat(rs[1]);
        if(web||all.some(function(x){return x&&x.url;}))return all;
        return answers(q).catch(keep);})
      .then(function(all){var seen={},out=[];
        all.forEach(function(x){if(x&&x.url&&!seen[x.url]){seen[x.url]=1;out.push(x);}});
        if(!out.length)throw new Error(errs.length?errs.join("; "):"no results");
        out=out.slice(0,n);if(errs.length)out.partial=errs.join("; ");return out;});};
  try{ddgSearch=W.ddgSearch;wikiSearch=W.wikiSearch;webSearch=W.webSearch;}catch(e){}
  try{window.__ingParts["p452"]="ok";}catch(_){}
})();
</script>
