<style id="r451-css">
/* ============ R451 · USAGE, ONE PRESS FROM THE TEXTBOX (Ingenium 8.68, 22 December 2026) ============
   Her words (21 December 2026): "I want to see my weekly and hourly limits from Claude, Ollama, ChatGPT and every other providers inside
   of Ingenium and Phaistos, the same way I can view them on their own apps and websites ... without constantly having to leave the app
   to go see it." Then (22 December 2026), of a card in Settings: "I hate everything about this, this is just a long boring list", and:
   "I want the usage limits to be shown in the same way it is shown on Claude and ChatGPT in a small little section drop down panel from
   the chat textboxes and other locations where it makes the most sense."
   So there is no card in Settings. A small key sits in the chat textbox (Chat and Code), beside Who answers: a ring that fills as the
   service answering now is used, and its share used ("64%"). It opens a small panel above the textbox, laid out as Claude and ChatGPT show
   usage (Claude: Settings, Usage, "Current session" and "Weekly limit"; ChatGPT: Settings, Usage, "remaining allowance and reset times"):
   each limit with its name, the share used, a bar, and when it resets. Under it, each other service connected, one row each, which opens
   that service in full; then where Claude's and ChatGPT's own plans show their limits, one press away in the app's own browser. The same
   panel opens from Who answers in the top bar, and from any other textbox that asks for it (IngUsage.addKey).
   What each service publishes, read in its own documentation on 22 December 2026:
   - Ollama Cloud: GET https://ollama.com/api/balance (the plan's included balance and its period; on older plans the share of the
     session and of the week that is left, each with its reset) and GET /api/usage?range=24h|7d. At most ten asks a minute.
   - OpenRouter: GET https://openrouter.ai/api/v1/key (the key's limit, what is left and its reset, a budget, the free models today).
   - Kimi (Moonshot AI): GET https://api.moonshot.ai/v1/users/me/balance (the balance, in vouchers and in cash).
   - Claude (the Anthropic API) and OpenAI: the limits per minute come with every answer, in its headers; on a computer the app's relay
     carries them back (desktop/app_usage_868.py).
   - Claude's and ChatGPT's plan limits, and how much of Gemini's limits is left: no address is published for other apps, so the panel
     says so and opens their own pages (claude.ai/settings/usage; ChatGPT's Settings, Usage; Google AI Studio's rate-limit page).
   Each service is asked with its own key only, never in the background: when the panel opens (each at most once a minute, again every
   two minutes while it stays open), and for the service answering now when the textbox comes into view or after an answer, at most once
   in ten and in three minutes. Keys stay on this device and go only to their own service; nothing of a message is kept.
   The looks: the panel is the textbox's own panel (the Effort panel's face, its rise and its rows that lift under the pointer). Day and
   Night each have their own steps (Phaistos's in phaistos/design.css): a carved track, a solid fill in the app's colour, never a sheen.
   Running low, almost used up and used up are said in words, with a small mark, never by colour alone. */
.us-key,.us-menu{--us-track:#ebe5f3;--us-well:inset 0 1px 2px rgba(40,22,68,.17),inset 0 0 0 1px rgba(40,22,68,.05);
  --us-fill-a:#8a62d4;--us-fill-b:#6a3fb5;--us-fill-edge:inset 0 -1px 0 rgba(40,16,80,.30);--us-ring-track:rgba(106,63,181,.20);
  --us-chip-bg:rgba(106,63,181,.11);--us-chip-ink:#57309b;--us-sub:#5f586d;--us-warn:#a35a0b;--us-bad:#b3302c;--us-icon:#6a3fb5}
body[data-theme="night"] .us-key,body[data-theme="night"] .us-menu{--us-track:#15101e;--us-well:inset 0 1px 2px rgba(0,0,0,.55),inset 0 0 0 1px rgba(205,184,240,.07);
  --us-fill-a:#d0bbf3;--us-fill-b:#a98ae0;--us-fill-edge:inset 0 -1px 0 rgba(30,10,60,.40);--us-ring-track:rgba(183,156,230,.24);
  --us-chip-bg:rgba(183,156,230,.16);--us-chip-ink:#ddcff6;--us-sub:#b8adcb;--us-warn:#f0b35e;--us-bad:#f2918a;--us-icon:#c4abef}
/* ---- the key in the textbox ---- */
.us-wrap{position:relative;display:inline-flex;flex:0 0 auto}
.chat-top-key.us-key{gap:6px;min-height:28px;padding:4px 11px 4px 8px;white-space:nowrap;font-variant-numeric:tabular-nums}
.chat-top-key.us-key.only{width:31px;min-width:31px;padding:4px 0;justify-content:center}
.us-key .us-ring{display:block;width:16px;height:16px;flex:0 0 auto;transform:rotate(-90deg)}
.us-ring circle{fill:none;stroke-width:2.7}
.us-ring .t{stroke:var(--us-ring-track)}
.us-ring .f{stroke:var(--us-fill-b);stroke-linecap:round;transition:stroke-dasharray .5s cubic-bezier(.2,.8,.2,1)}
.us-key.warn .us-ring .f{stroke:var(--us-warn)}.us-key.bad .us-ring .f{stroke:var(--us-bad)}
.us-key .us-pc{font-weight:650;color:var(--ink-1)}
#page-chat .composer.cb-tight .composer-bar .us-key{width:31px;min-width:31px;padding:4px 0;justify-content:center}
#page-chat .composer.cb-tight .composer-bar .us-key .us-pc{display:none}
@media (max-width:560px){#page-chat .composer-bar .us-key{width:31px;min-width:31px;padding:4px 0;justify-content:center}#page-chat .composer-bar .us-key .us-pc{display:none}}
/* ---- the panel: the Effort panel's own face and rise (r215, r442), its own parts ---- */
.eff-menu.us-menu{width:min(344px,calc(100vw - 20px));max-height:min(600px,calc(100vh - 80px));padding:6px 6px 5px;transform-origin:bottom right}
.eff-menu.us-menu.down{transform-origin:top right}
.us-top{display:flex;align-items:center;gap:9px;padding:6px 4px 6px 10px}
.us-top .us-gauge{width:18px;height:18px;flex:0 0 auto;color:var(--us-icon)}
.us-title{flex:1 1 auto;font:700 14.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--ink-1);letter-spacing:.005em}
.chat-top-key.sq.us-again{width:29px;min-width:29px;min-height:29px;height:29px;padding:0;color:var(--ink-2)}
.us-again svg{width:15px;height:15px;display:block}
.us-again.busy svg{animation:usTurn 1s linear infinite}
@keyframes usTurn{to{transform:rotate(360deg)}}
.us-sec{padding:0 4px 2px}
.us-sh{display:flex;align-items:center;flex-wrap:wrap;gap:4px 8px;padding:8px 6px 0}
.us-sh .us-nm{font:700 11px/1.2 var(--sans,system-ui,sans-serif);letter-spacing:.08em;text-transform:uppercase;color:var(--ink-2)}
.us-chip{display:inline-block;padding:3px 7px 3px;border-radius:999px;background:var(--us-chip-bg);color:var(--us-chip-ink);font:650 10.5px/1 var(--sans,system-ui,sans-serif);letter-spacing:.02em}
.us-lim{padding:9px 6px 5px}
.us-lim+.us-lim{border-top:1px solid var(--hairline,rgba(34,26,46,.10))}
.us-lim-top{display:flex;align-items:baseline;gap:10px}
.us-lim-nm{flex:1 1 auto;min-width:0;font:600 13px/1.3 var(--sans,system-ui,sans-serif);color:var(--ink-1)}
.us-lim-pc{flex:0 0 auto;font:600 12.5px/1.3 var(--sans,system-ui,sans-serif);color:var(--ink-2);font-variant-numeric:tabular-nums;white-space:nowrap}
.us-lim-pc.warn,.us-lim-pc.bad{color:var(--ink-1)}
.us-lim-pc.warn::before,.us-lim-pc.bad::before{content:"";display:inline-block;width:7px;height:7px;margin:0 6px 1px 0;border-radius:1.5px;transform:rotate(45deg);background:var(--us-warn)}
.us-lim-pc.bad::before{background:var(--us-bad)}
.us-bar{position:relative;display:block;height:8px;margin:7px 0 6px;border-radius:999px;background:var(--us-track);box-shadow:var(--us-well);overflow:hidden}
.us-bar>i{position:absolute;left:0;top:0;bottom:0;display:block;border-radius:999px;background:linear-gradient(180deg,var(--us-fill-a),var(--us-fill-b));box-shadow:var(--us-fill-edge);
  transition:width .55s cubic-bezier(.2,.8,.2,1)}
.us-lim-sub{font:12px/1.4 var(--sans,system-ui,sans-serif);color:var(--us-sub);font-variant-numeric:tabular-nums}
.us-lim-sub b{font-weight:650;color:var(--ink-1)}
.us-facts{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;padding:8px 6px 4px;font:12px/1.4 var(--sans,system-ui,sans-serif)}
.us-facts dt{color:var(--us-sub)}.us-facts dd{margin:0;color:var(--ink-1);text-align:right;font-variant-numeric:tabular-nums}
.us-note{padding:7px 6px 3px;font:12px/1.45 var(--sans,system-ui,sans-serif);color:var(--us-sub)}
.us-note b{font-weight:650;color:var(--ink-1)}
.us-said{margin:7px 6px 3px;padding:6px 9px;border-radius:9px;border-left:3px solid var(--us-bad);background:var(--us-chip-bg);font:12px/1.45 var(--sans,system-ui,sans-serif);color:var(--ink-1)}
.us-wait{padding:9px 6px 6px}
.us-wait i{display:block;height:8px;margin:8px 0;border-radius:999px;background:var(--us-track);box-shadow:var(--us-well);opacity:.8}
.chat-top-key.us-go{gap:5px;min-height:27px;padding:4px 11px;font-size:12px}
.us-go .ar{font-size:11px;opacity:.7}
.us-gos{display:flex;flex-wrap:wrap;gap:7px;padding:7px 6px 4px}
.us-sep{height:1px;margin:6px 8px;background:var(--hairline,rgba(34,26,46,.12))}
.us-h{padding:7px 10px 3px;font:700 11px/1.2 var(--sans,system-ui,sans-serif);letter-spacing:.08em;text-transform:uppercase;color:var(--us-sub)}
/* the other services: one row each, calm at rest, lifted under the pointer (the panel's own rows) */
.eff-menu .eff-opt.us-row{display:flex;align-items:center;gap:10px;width:100%;text-align:left;padding:8px 10px}
.us-row .us-row-t{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:2px}
.us-row .us-row-nm{font:600 13px/1.3 var(--sans,system-ui,sans-serif);color:var(--ink-1)}
.us-row .us-row-sub{font:12px/1.35 var(--sans,system-ui,sans-serif);color:var(--us-sub);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.us-row .us-row-f{flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;font:600 12px/1 var(--sans,system-ui,sans-serif);color:var(--ink-2);font-variant-numeric:tabular-nums}
.us-row .us-ring{display:block;width:15px;height:15px;transform:rotate(-90deg)}
.us-row.warn .us-ring .f{stroke:var(--us-warn)}.us-row.bad .us-ring .f{stroke:var(--us-bad)}
.us-row .us-chev{font-size:13px;color:var(--us-sub);margin-left:2px}
.us-foot{padding:8px 10px 5px;font:11.5px/1.45 var(--sans,system-ui,sans-serif);color:var(--us-sub)}
/* when more lies below, the panel's last lines fade into its own face (its colour read when it opens), never a hard cut */
.us-fade{position:sticky;bottom:0;display:block;height:30px;margin:-30px -6px 0;pointer-events:none;opacity:0;transition:opacity .2s ease;background:linear-gradient(to bottom,rgba(0,0,0,0),var(--us-bg,rgba(0,0,0,0)))}
.us-menu.more .us-fade{opacity:1}
body[data-motion="minimal"] .us-bar>i,body.calm .us-bar>i,body[data-motion="minimal"] .us-ring .f,body.calm .us-ring .f{transition:none}
body[data-motion="minimal"] .us-again.busy svg,body.calm .us-again.busy svg{animation:none}
@media (prefers-reduced-motion:reduce){.us-bar>i,.us-ring .f{transition:none}.us-again.busy svg{animation:none}}
#waPop .wa-row.us-wa .wa-sub{white-space:normal}
</style>
<script>try{(window.__ingParts=window.__ingParts||{})["p451"]="started";}catch(_){}
(function(){"use strict";
if(window.__r451)return;window.__r451=1;
var W=window,D=document;
function $(id){return D.getElementById(id);}
function mk(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function wrap(o,f){try{Object.keys(o).forEach(function(k){if(!(k in f))f[k]=o[k];});}catch(e){}return f;}
function sound(r){try{if(W.IngSound&&W.IngSound.play)W.IngSound.play(r);}catch(e){}}

/* ---------- 1. what is kept: this app's own counts by hour, the limits that came with the last answer, what each service said ---------- */
function U(){try{var s=state.usage868;if(!s||s.v!==1)s=state.usage868={v:1,n:{},rl:{},said:{},svc:{}};["n","rl","said","svc"].forEach(function(k){if(!s[k]||typeof s[k]!=="object")s[k]={};});return s;}catch(e){return {v:1,n:{},rl:{},said:{},svc:{}};}}
var saveT=0;function later(){clearTimeout(saveT);saveT=setTimeout(function(){try{saveState();}catch(e){}},2500);}
function hostOf(u){try{return new URL(String(u||""),location.href).host.toLowerCase();}catch(e){return "";}}
function isLocal(h){h=String(h||"").replace(/:\d+$/,"").replace(/^\[|\]$/g,"");
  return !h||h==="localhost"||h==="::1"||/\.local$/.test(h)||/^127\./.test(h)||/^10\./.test(h)||/^192\.168\./.test(h)||/^172\.(1[6-9]|2\d|3[01])\./.test(h)||/^169\.254\./.test(h);}
var HOURS=8*24,WEEK=7*86400000,MINUTE=60000;
function fp(s){s=String(s||"");var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0;}return ("0000000"+h.toString(16)).slice(-8);}
function keyIn(h){var v="";try{if(h&&typeof h.get==="function")v=h.get("x-api-key")||h.get("authorization")||h.get("x-goog-api-key")||"";
  else if(h&&typeof h==="object")Object.keys(h).forEach(function(k){var kk=k.toLowerCase();if(!v&&(kk==="x-api-key"||kk==="authorization"||kk==="x-goog-api-key"))v=String(h[k]||"");});}catch(e){v="";}
  return String(v).replace(/^Bearer\s+/i,"").trim();}
function slotOf(host,headers){return host+"|"+fp(keyIn(headers));}
function tidy(){var u=U(),H=Math.floor(Date.now()/3600000),now=Date.now();
  Object.keys(u.n).forEach(function(s){var m=u.n[s];Object.keys(m).forEach(function(k){if(+k<=H-HOURS)delete m[k];});if(!Object.keys(m).length)delete u.n[s];});
  ["rl","said"].forEach(function(w){Object.keys(u[w]).forEach(function(s){if(!u[w][s]||now-u[w][s].at>WEEK)delete u[w][s];});});}
function bump(slot,inTok,outTok,answered){if(!slot)return;var n=U().n,m=n[slot]=n[slot]||{},H=Math.floor(Date.now()/3600000),b=m[H]=m[H]||[0,0,0];
  if(answered)b[0]++;b[1]+=Math.max(0,Math.round(+inTok||0));b[2]+=Math.max(0,Math.round(+outTok||0));
  tidy();later();paintSoon();if(answered)afterAnswer(slot);}
function counted(slot,hours){var m=(U().n||{})[slot]||{},H=Math.floor(Date.now()/3600000),r=[0,0,0];
  Object.keys(m).forEach(function(k){if(+k>H-hours){var b=m[k];r[0]+=b[0];r[1]+=b[1];r[2]+=b[2];}});return r;}
var LIM=/^(?:anthropic-ratelimit-|anthropic-priority-|x-ratelimit-)[a-z0-9-]{1,60}$|^retry-after$/;
function keepLimits(slot,h){if(!slot||!h||typeof h!=="object")return;var o={},n=0;
  Object.keys(h).forEach(function(k){var kk=String(k).toLowerCase();if(LIM.test(kk)&&n<40){o[kk]=String(h[k]).slice(0,120);n++;}});
  if(n&&Object.keys(o).some(function(k){return k!=="retry-after";})){U().rl[slot]={at:Date.now(),h:o};later();paintSoon();}}
function keepSaid(slot,status,text){if(!slot)return;var msg="";
  try{var d=JSON.parse(text);var e=d&&d.error;msg=(e&&typeof e==="object"?(e.message||e.type||""):(typeof e==="string"?e:""))||(d&&d.message)||"";}catch(_){msg="";}
  msg=String(msg||"").replace(/\s+/g," ").trim().slice(0,320);
  U().said[slot]={at:Date.now(),st:status,msg:msg};later();paintSoon();}

/* ---------- 2. the counts each service gives with its answers (read as r195 reads them), and its refusals ---------- */
var CHAT_URL=/\/v1\/messages(\?|$)|\/chat\/completions(\?|$)|\/api\/chat(\?|$)|\/v1\/responses(\?|$)/;
function reader(kind,box,inner){var buf="";
  function line(l){var d,u;
    if(kind==="o"){if(!l.trim())return;try{d=JSON.parse(l);}catch(e){return;}if(d&&d.done){box.i=+d.prompt_eval_count||box.i;box.o=+d.eval_count||box.o;}return;}
    if(l.indexOf("data:")!==0)return;var s=l.slice(5).trim();if(!s||s==="[DONE]")return;try{d=JSON.parse(s);}catch(e){return;}if(!d)return;
    if(kind==="a"){if(d.type==="message_start"&&d.message&&(u=d.message.usage))box.i=(+u.input_tokens||0)+(+u.cache_read_input_tokens||0)+(+u.cache_creation_input_tokens||0);
      else if(d.type==="message_delta"&&(u=d.usage)){var inn=(+u.input_tokens||0)+(+u.cache_read_input_tokens||0)+(+u.cache_creation_input_tokens||0);if(inn)box.i=inn;box.o=+u.output_tokens||box.o;}return;}
    if(d.usage&&(+d.usage.prompt_tokens||+d.usage.completion_tokens||+d.usage.input_tokens||+d.usage.output_tokens)){box.i=+d.usage.prompt_tokens||+d.usage.input_tokens||box.i;box.o=+d.usage.completion_tokens||+d.usage.output_tokens||box.o;}}
  return function(t){try{var s=String(t);if(box.head.length<4000)box.head+=s.slice(0,4000-box.head.length);buf+=s;var i;while((i=buf.indexOf("\n"))>=0){var l=buf.slice(0,i).replace(/\r$/,"");buf=buf.slice(i+1);line(l);}}catch(e){}
    return inner.apply(this,arguments);};}
function fromBody(text,box){try{var d=JSON.parse(text),u=d&&d.usage;if(u){box.i=(+u.input_tokens||0)+(+u.cache_read_input_tokens||0)+(+u.cache_creation_input_tokens||0)||+u.prompt_tokens||0;box.o=+u.output_tokens||+u.completion_tokens||0;}
  else if(d&&(d.prompt_eval_count||d.eval_count)){box.i=+d.prompt_eval_count||0;box.o=+d.eval_count||0;}}catch(e){}}
if(typeof W.netFetch==="function"){var oNet=W.netFetch;
  var nNet=wrap(oNet,function(url,o){var host="",slot="",box=null;
    try{var u=String(url||"");host=hostOf(u);if(host&&!isLocal(host)&&CHAT_URL.test(u)&&String((o&&o.method)||"GET").toUpperCase()==="POST"){slot=slotOf(host,o&&o.headers);
        box={i:0,o:0,head:""};var o2=Object.assign({},o||{});
        if(typeof o2.onChunk==="function")o2.onChunk=reader(/\/v1\/messages/.test(u)?"a":/\/api\/chat/.test(u)?"o":"c",box,o2.onChunk);
        o=o2;}}catch(e){box=null;}
    var p=oNet.call(this,url,o);
    if(box&&p&&typeof p.then==="function")p.then(function(r){try{var st=+r.status||0;
        if(st>=200&&st<300){var go=function(){bump(slot,box.i,box.o,true);};
          if(!box.i&&!box.o&&r.text)r.text().then(function(t){fromBody(t,box);go();},go);else go();}
        else if(st===429||st===402||st===403){var said=function(t){t=t||box.head;if(st===403&&!/limit|quota|credit|balance|spend|billing/i.test(t))return;keepSaid(slot,st,t);};if(r.text)r.text().then(said,function(){said("");});else said("");}}catch(e){}},function(){});
    return p;});
  if(oNet.__r318)nNet.__r318=oNet.__r318;W.netFetch=nNet;}
/* the limits per minute come in the headers: on a computer the app's relay sends them back (X-Upstream-Limits, app_usage_868.py);
   in a browser a service may let the page read them; the iPhone, iPad and tablet apps do not pass headers yet */
var HOSTS=/(^|\.)(api\.anthropic\.com|api\.openai\.com|openrouter\.ai|api\.moonshot\.ai|api\.moonshot\.cn|ollama\.com|generativelanguage\.googleapis\.com)$/;
if(typeof W.fetch==="function"){var oF=W.fetch;
  var nF=function(input,init){var p=oF.apply(W,arguments);
    try{var url=typeof input==="string"?input:(input&&input.url)||"";
      if(/(^|\/)_relay$/.test(url.replace(/[?#].*$/,""))){var rq={};try{rq=JSON.parse((init&&init.body)||"{}")||{};}catch(_){rq={};}
        var th=hostOf(rq.url||"");if(th&&!isLocal(th)){var sl=slotOf(th,rq.headers);p=p.then(function(r){try{var h=r.headers&&r.headers.get("X-Upstream-Limits");if(h)keepLimits(sl,JSON.parse(h));}catch(_){}return r;});}}
      else{var hh=hostOf(url).replace(/:\d+$/,"");if(HOSTS.test(hh)){var sd=slotOf(hostOf(url),(init&&init.headers)||(input&&input.headers));
        p=p.then(function(r){try{var o={},n=0;if(r.headers&&r.headers.forEach)r.headers.forEach(function(v,k){if(LIM.test(String(k).toLowerCase())&&n<40){o[k]=v;n++;}});if(n)keepLimits(sd,o);}catch(_){}return r;});}}
    }catch(_){}
    return p;};
  if(oF.__r318)nF.__r318=oF.__r318;W.fetch=nF;}

/* ---------- 3. the services connected, each with its own key ---------- */
var NAME={"ollama-cloud":"Ollama Cloud","anthropic":"Claude API","openai":"OpenAI API","moonshot":"Kimi","openrouter":"OpenRouter","gemini":"Gemini","openai-compat":"Another service"};
var OWN={"ollama-local":1,"ollama-lan":1,"lmstudio":1,"ingenium":1,"phaistos":1};
function baseFor(k){var b=String(k.base||"").trim();if(!b)try{b=cloudDefaultBase(k.provider)||"";}catch(e){b="";}return b.replace(/\/+$/,"");}
function labelOf(k){if(NAME[k.provider]&&k.provider!=="openai-compat")return NAME[k.provider];try{if(W.IngConnections&&W.IngConnections.label)return W.IngConnections.label(k);}catch(e){}return NAME[k.provider]||String(k.provider||"");}
function conns(){var L=[],out=[],seen={},own=[];
  try{L=((W.IngConnections&&W.IngConnections.kept&&W.IngConnections.kept())||state.cxKept||[]).slice();}catch(e){L=[];}
  try{var c=state.cloud||{};if(c.provider&&!L.some(function(k){return k&&k.provider===c.provider&&String(k.base||"")===String(c.base||"")&&String(k.key||"")===String(c.key||"");}))L.unshift({provider:c.provider,base:c.base||"",key:c.key||"",model:c.model||""});}catch(e){}
  L.forEach(function(k){if(!k||!k.provider)return;var base=baseFor(k),host=hostOf(base);
    if(OWN[k.provider]||(k.provider==="openai-compat"&&isLocal(host))){var nm=labelOf(k);if(own.indexOf(nm)<0)own.push(nm);return;}
    var id=k.provider+"|"+host+"|"+fp(k.key);if(seen[id])return;seen[id]=1;
    out.push({p:k.provider,base:base,host:host,key:String(k.key||""),id:id,slot:host+"|"+fp(k.key),name:labelOf(k)});});
  var by={};out.forEach(function(c){by[c.p]=(by[c.p]||0)+1;});
  out.forEach(function(c){if(by[c.p]>1&&c.key.length>8)c.name+=" · key ending "+c.key.slice(-4);});
  return {svc:out,own:own};}
function curId(){try{var c=state.cloud||{};if(!c.provider||!c.on||OWN[c.provider])return "";var k={provider:c.provider,base:c.base||"",key:c.key||""};var base=baseFor(k);if(isLocal(hostOf(base)))return "";return c.provider+"|"+hostOf(base)+"|"+fp(k.key);}catch(e){return "";}}
function curSvc(all){var id=curId();if(!id)return null;return (all||conns()).svc.filter(function(s){return s.id===id;})[0]||null;}

/* ---------- 4. asking each service, with its own key ---------- */
var BUSY={};
function bearer(c){return {"Authorization":"Bearer "+c.key,"Accept":"application/json"};}
function ollamaRoot(b){return String(b||"https://ollama.com").replace(/\/+$/,"").replace(/\/(api|v1)$/,"");}
function getJSON(url,headers){return netFetch(url,{method:"GET",headers:headers,timeout:25}).then(function(r){
  if(r.status===401||r.status===403)throw new Error("The service refused this key ("+r.status+"). Check it in Settings, under Connect a cloud or server model.");
  if(r.status===404)throw new Error("The service gave no figures at this address (404).");
  if(r.status===429)throw new Error("The service was asked too often. It can be asked again in a minute.");
  if(!r.ok)throw new Error("The service answered "+r.status+".");
  return r.json();});}
var ASK={
  "ollama-cloud":function(c){var r=ollamaRoot(c.base),h=bearer(c);
    return Promise.all([getJSON(r+"/api/balance",h),getJSON(r+"/api/usage?range=24h",h).then(null,function(){return null;}),getJSON(r+"/api/usage?range=7d",h).then(null,function(){return null;})])
      .then(function(a){return {balance:a[0],day:a[1],week:a[2]};});},
  "openrouter":function(c){return getJSON(String(c.base||"https://openrouter.ai/api/v1").replace(/\/+$/,"")+"/key",bearer(c)).then(function(d){return {key:(d&&d.data)||d};});},
  "moonshot":function(c){return getJSON(String(c.base||"https://api.moonshot.ai/v1").replace(/\/+$/,"")+"/users/me/balance",bearer(c)).then(function(d){
    if(d&&d.status===false)throw new Error("Kimi did not give the balance"+(d.scode?" ("+d.scode+")":"")+".");return {bal:(d&&d.data)||{},usd:/moonshot\.ai$/.test(c.host)};});}};
/* only the figures shown are kept: never a key's name, nor an account's, a person's or a workspace's id */
function pick(o,keys){var r={};if(!o||typeof o!=="object")return r;keys.forEach(function(k){if(o[k]!=null&&typeof o[k]!=="object")r[k]=o[k];});return r;}
function clean(p,d){try{
  if(p==="ollama-cloud"){var b=d.balance||{},inc=b.included||{},out={balance:{included:pick(inc,["balance_usd","allowance_usd"])}};
    if(inc.period)out.balance.included.period=pick(inc.period,["from","until"]);
    ["session","weekly"].forEach(function(k){if(inc[k])out.balance.included[k]=pick(inc[k],["remaining_percent","resets_at"]);});
    if(b.purchased)out.balance.purchased=pick(b.purchased,["balance_usd"]);
    ["day","week"].forEach(function(k){if(d[k]&&d[k].totals)out[k]={totals:pick(d[k].totals,["request_count","usage_usd","input_tokens","cached_input_tokens","output_tokens"])};});
    return out;}
  if(p==="openrouter"){var k=d.key||{},o=pick(k,["limit","limit_remaining","limit_reset","usage","usage_daily","usage_weekly","usage_monthly","is_free_tier"]);
    if(k.free_model_daily_requests)o.free_model_daily_requests=pick(k.free_model_daily_requests,["limit","remaining","used"]);
    if(k.effective_budget)o.effective_budget=pick(k.effective_budget,["limit_usd","remaining_usd","reset_interval","resets_at","spend_usd"]);
    return {key:o};}
  if(p==="moonshot")return {bal:pick(d.bal,["available_balance","voucher_balance","cash_balance"]),usd:!!d.usd};}catch(e){}
  return {};}
function ask(c,force,fresh){var f=ASK[c.p];if(!f||!c.key)return;var S=U().svc,old=S[c.id];
  if(BUSY[c.id])return;if(old&&Date.now()-old.at<Math.max(MINUTE,fresh||0)&&!(force&&old.err))return;
  BUSY[c.id]=1;paintSoon();
  Promise.resolve().then(function(){return f(c);}).then(function(d){S[c.id]={at:Date.now(),d:clean(c.p,d)};},function(e){S[c.id]={at:Date.now(),err:String((e&&e.message)||e||"The service could not be asked.").slice(0,300),d:old&&old.d,dat:old&&(old.dat||old.at)};})
    .then(function(){delete BUSY[c.id];later();paintSoon();});}
function askAll(force){conns().svc.forEach(function(c){ask(c,force);});}
function seenNow(){return D.visibilityState!=="hidden";}
/* the service answering now: asked when a textbox with the key comes into view (at most once in ten minutes), and after an answer (at
   most once in three), so the key's figure stays true while she works */
function askCur(fresh){if(!seenNow())return;var c=curSvc();if(c)ask(c,false,fresh);}
var aaT=0;function afterAnswer(slot){var c=curSvc();if(!c||c.slot!==slot)return;clearTimeout(aaT);aaT=setTimeout(function(){askCur(3*MINUTE);},4000);}

/* ---------- 5. words and numbers ---------- */
var MS=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],DS=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"];
function tm(d){try{return d.toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"});}catch(e){return ("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2);}}
function day(v){var d=v instanceof Date?v:new Date(v);if(!(d.getTime()>0))return "";var now=new Date();return DS[d.getDay()]+" "+d.getDate()+" "+MS[d.getMonth()]+(d.getFullYear()!==now.getFullYear()?" "+d.getFullYear():"");}
function when(v){var d=v instanceof Date?v:new Date(v);if(!(d.getTime()>0))return "";var now=new Date(),t0=new Date(now.getFullYear(),now.getMonth(),now.getDate()).getTime(),dd=Math.floor((d.getTime()-t0)/86400000);
  if(dd===0)return "today at "+tm(d);if(dd===1)return "tomorrow at "+tm(d);if(dd===-1)return "yesterday at "+tm(d);return day(d)+", "+tm(d);}
function span(ms){var m=Math.round(ms/60000);if(ms<60000)return "under a minute";if(m<60)return m+" min";var h=Math.floor(m/60),r=m%60;if(h>=24){var dd=Math.floor(h/24),hh=h%24;return dd+(dd===1?" day":" days")+(hh?" "+hh+" hr":"");}return h+" hr"+(r?" "+r+" min":"");}
function resets(v,word){word=word||"Resets";var d=v instanceof Date?v:new Date(v),ms=d.getTime()-Date.now();if(!(d.getTime()>0))return "";
  if(ms<=0)return word+" now";if(ms<24*3600000)return word+" in "+span(ms);return word+" "+day(d)+", "+tm(d);}
function ago(t){var ms=Date.now()-t;if(ms<90000)return "just now";if(ms<3600000)return Math.round(ms/60000)+" min ago";return when(t);}
function n0(v){v=+v||0;try{return Math.round(v).toLocaleString("en-GB");}catch(e){return String(Math.round(v));}}
function usd(v){v=+v;if(!isFinite(v))return "";if(v!==0&&Math.abs(v)<0.01)return v<0?"−under $0.01":"under $0.01";return (v<0?"−":"")+"$"+Math.abs(v).toFixed(2);}
function pc(share){var v=Math.max(0,share*100);return (v>0&&v<0.5?"under 1":String(Math.round(v)))+"%";}   /* whole numbers, as Claude and ChatGPT show them */
function inSec(s){s=String(s||"");var t=0,m,re=/(\d+(?:\.\d+)?)(ms|h|m|s)/g;while((m=re.exec(s)))t+=+m[1]*({ms:.001,h:3600,m:60,s:1}[m[2]]);return t;}
function every(r){return {daily:"Resets each day",weekly:"Resets each week",monthly:"Resets each month"}[String(r||"").toLowerCase()]||"";}
function state3(share){return share>=0.95?"bad":share>=0.8?"warn":"";}
function flagWords(share){return share>=1?"Used up":share>=0.95?"Almost used up":share>=0.8?"Running low":"";}

/* ---------- 6. what each service says, as limits (name, share used, words under the bar), facts and notes ---------- */
function L(name,used,whole,detail,reset){var share=whole>0?Math.max(0,used/whole):0;return {name:name,share:share,detail:detail||"",reset:reset||""};}
function perMinute(c,out){var r=U().rl[c.slot];if(!r)return false;var h=r.h,n=0;
  function one(name,lim,rem,reset,unit){var Lm=+h[lim],R=+h[rem];if(!(Lm>0)||!isFinite(R))return;var used=Math.max(0,Lm-R),rs=h[reset],t=null;
    if(rs)t=/^\d{4}-\d\d-\d\dT/.test(rs)?new Date(rs):new Date(r.at+inSec(rs)*1000);
    out.lims.push(L(name,used,Lm,n0(used)+" of "+n0(Lm)+" "+unit,t&&t.getTime()>0?resets(t,"Full again"):""));n++;}
  if(c.p==="anthropic"){one("Requests a minute","anthropic-ratelimit-requests-limit","anthropic-ratelimit-requests-remaining","anthropic-ratelimit-requests-reset","requests");
    one("Input tokens a minute","anthropic-ratelimit-input-tokens-limit","anthropic-ratelimit-input-tokens-remaining","anthropic-ratelimit-input-tokens-reset","tokens");
    one("Output tokens a minute","anthropic-ratelimit-output-tokens-limit","anthropic-ratelimit-output-tokens-remaining","anthropic-ratelimit-output-tokens-reset","tokens");
    if(!h["anthropic-ratelimit-input-tokens-limit"])one("Tokens a minute","anthropic-ratelimit-tokens-limit","anthropic-ratelimit-tokens-remaining","anthropic-ratelimit-tokens-reset","tokens");}
  else{one("Requests","x-ratelimit-limit-requests","x-ratelimit-remaining-requests","x-ratelimit-reset-requests","requests");
    one("Tokens","x-ratelimit-limit-tokens","x-ratelimit-remaining-tokens","x-ratelimit-reset-tokens","tokens");
    one("Project tokens","x-ratelimit-limit-project-tokens","x-ratelimit-remaining-project-tokens","x-ratelimit-reset-project-tokens","tokens");}
  if(n)out.notes.push("As the service said with your answer "+when(r.at)+".");
  return n>0;}
function totals(t){return n0(t.request_count)+" requests"+(t.usage_usd!=null?" · "+usd(t.usage_usd):"");}
var CLAUDE_URL="https://claude.ai/settings/usage",CHATGPT_URL="https://chatgpt.com/",STUDIO_URL="https://aistudio.google.com/rate-limit";
function view(c){var S=U().svc[c.id],d=S&&S.d,o={lims:[],facts:[],notes:[],links:[],said:null,err:S&&S.err||"",at:S&&(S.err?(S.dat||0):S.at)||0,asked:!!ASK[c.p],busy:!!BUSY[c.id],has:!!d};
  if(c.p==="ollama-cloud"&&d){var inc=(d.balance&&d.balance.included)||{};
    if(inc.session&&inc.session.remaining_percent!=null)o.lims.push(L("Current session",100-(+inc.session.remaining_percent||0),100,"",inc.session.resets_at?resets(inc.session.resets_at):""));
    if(inc.weekly&&inc.weekly.remaining_percent!=null)o.lims.push(L("This week",100-(+inc.weekly.remaining_percent||0),100,"",inc.weekly.resets_at?resets(inc.weekly.resets_at):""));
    if(inc.allowance_usd!=null&&inc.balance_usd!=null){var al=+inc.allowance_usd||0,used=al-(+inc.balance_usd||0);
      o.lims.push(L("Your plan this month",used,al,usd(used)+" of "+usd(al),inc.period&&inc.period.until?"Renews "+day(inc.period.until):""));}
    if(d.balance&&d.balance.purchased&&d.balance.purchased.balance_usd!=null)o.facts.push(["Credit bought",usd(d.balance.purchased.balance_usd)+" left"]);
    if(d.day&&d.day.totals)o.facts.push(["Last 24 hours",totals(d.day.totals)]);
    if(d.week&&d.week.totals)o.facts.push(["Last 7 days",totals(d.week.totals)]);
    if(!o.lims.length&&!o.facts.length)o.notes.push("Ollama gave no figures for this key.");}
  else if(c.p==="openrouter"&&d){var k=d.key||{};
    if(k.limit!=null&&+k.limit>0){var lim=+k.limit,left=k.limit_remaining!=null?+k.limit_remaining:lim-(+k.usage||0);o.lims.push(L("This key's limit",lim-left,lim,usd(lim-left)+" of "+usd(lim),every(k.limit_reset)));}
    var bu=k.effective_budget;if(bu&&+bu.limit_usd>0){var bl=+bu.limit_usd,bs=bu.spend_usd!=null?+bu.spend_usd:bl-(+bu.remaining_usd||0);o.lims.push(L("Budget",bs,bl,usd(bs)+" of "+usd(bl),bu.resets_at?resets(bu.resets_at):every(bu.reset_interval)));}
    var fr=k.free_model_daily_requests;if(fr&&+fr.limit>0){var fu=fr.used!=null?+fr.used:(+fr.limit-(+fr.remaining||0));o.lims.push(L("Free models today",fu,+fr.limit,n0(fu)+" of "+n0(fr.limit)+" requests","Resets each day"));}
    if(k.usage_daily!=null)o.facts.push(["Spent today",usd(k.usage_daily)]);if(k.usage_weekly!=null)o.facts.push(["This week",usd(k.usage_weekly)]);if(k.usage_monthly!=null)o.facts.push(["This month",usd(k.usage_monthly)]);
    if(k.limit==null&&!bu)o.notes.push("No spending limit is set on this key.");
    if(k.is_free_tier)o.notes.push("This key is on OpenRouter's free tier.");}
  else if(c.p==="moonshot"&&d){var b=d.bal||{},cur=d.usd?usd:function(v){return (+v).toFixed(2);};
    if(b.available_balance!=null){o.facts.push(["Balance",cur(b.available_balance)+" left"]);o.facts.push(["In vouchers",cur(b.voucher_balance||0)]);o.facts.push(["In cash",cur(b.cash_balance||0)]);
      if(!d.usd)o.notes.push("In the service's own currency.");if(+b.available_balance<=0)o.said="Used up: Kimi refuses answers until the balance is topped up.";}
    else o.notes.push("Kimi gave no balance for this key.");}
  else if(c.p==="anthropic"){if(!perMinute(c,o))o.notes.push("The Claude API's limits are a minute long, and come with each answer. They show here after your next answer on a computer.");
    o.notes.push("Your Claude plan's session and weekly limits are separate: Claude shows them in Settings, Usage.");o.links.push(["Claude usage",CLAUDE_URL]);}
  else if(c.p==="openai"){if(!perMinute(c,o))o.notes.push("The OpenAI API's limits come with each answer. They show here after your next answer on a computer.");
    o.notes.push("Your ChatGPT plan's limits are separate: ChatGPT shows them in Settings, Usage.");o.links.push(["ChatGPT",CHATGPT_URL]);}
  else if(c.p==="gemini"){o.notes.push("Google publishes no address that says how much of your limits is left. Google AI Studio lists them.");o.links.push(["AI Studio limits",STUDIO_URL]);}
  else if(!ASK[c.p])o.notes.push("This service publishes no figures this app can read.");
  var sd=U().said[c.slot];if(sd&&Date.now()-sd.at<WEEK){var who=({anthropic:"Anthropic",openai:"OpenAI",openrouter:"OpenRouter",moonshot:"Kimi","ollama-cloud":"Ollama",gemini:"Google"})[c.p]||"The service";
    o.said=who+" refused an answer "+when(sd.at)+" ("+sd.st+")"+(sd.msg?": “"+sd.msg+"”":".");}
  var dy=counted(c.slot,24);o.mine=dy;
  var lead=null;o.lims.forEach(function(x){if(!lead||x.share>lead.share)lead=x;});o.lead=lead;return o;}

/* ---------- 7. the pieces drawn ---------- */
var NS="http://www.w3.org/2000/svg";
function ring(share,cls){var s=D.createElementNS(NS,"svg");s.setAttribute("viewBox","0 0 16 16");s.setAttribute("class","us-ring"+(cls?" "+cls:""));s.setAttribute("aria-hidden","true");s.setAttribute("focusable","false");
  var C=2*Math.PI*6.4,t=D.createElementNS(NS,"circle"),f=D.createElementNS(NS,"circle");
  [t,f].forEach(function(e){e.setAttribute("cx","8");e.setAttribute("cy","8");e.setAttribute("r","6.4");s.appendChild(e);});t.setAttribute("class","t");f.setAttribute("class","f");
  var v=share==null?0:Math.max(0,Math.min(1,share));f.setAttribute("stroke-dasharray",(v*C).toFixed(2)+" "+C.toFixed(2));if(!(v>0))f.style.display="none";return s;}
var GAUGE='<svg class="us-gauge" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4.6 17a8 8 0 1 1 14.8 0"/><path d="M12 14.2l3.7-4.4"/><circle cx="12" cy="14.6" r="1.3"/></svg>';
var TURN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v4.6h-4.6"/></svg>';
function openSite(u){try{if(W.IngBrowser&&W.IngBrowser.open){close();W.IngBrowser.open(u);return;}}catch(e){}try{W.open(u,"_blank","noopener");}catch(e){}}
function goKey(lab,u,title){var b=mk("button","chat-top-key us-go");b.type="button";b.appendChild(D.createTextNode(lab));b.appendChild(mk("span","ar","↗"));b.title=title||("Opens "+u.replace(/^https:\/\//,"")+" in this app's browser");
  b.addEventListener("click",function(e){e.stopPropagation();sound("keys");openSite(u);});return b;}
function limit(x,grow){var box=mk("div","us-lim"),top=mk("div","us-lim-top"),st=state3(x.share);
  top.appendChild(mk("span","us-lim-nm",x.name));top.appendChild(mk("span","us-lim-pc"+(st?" "+st:""),pc(x.share)+" used"));box.appendChild(top);
  var bar=mk("span","us-bar");bar.setAttribute("role","meter");bar.setAttribute("aria-valuemin","0");bar.setAttribute("aria-valuemax","100");bar.setAttribute("aria-valuenow",String(Math.round(Math.min(1,x.share)*100)));
  var words=[flagWords(x.share),x.detail,x.reset].filter(Boolean);bar.setAttribute("aria-label",x.name+": "+pc(x.share)+" used"+(words.length?". "+words.join(". "):""));
  var i=mk("i");var w=(Math.min(1,x.share)*100).toFixed(1)+"%";i.style.width=grow?"0%":w;bar.appendChild(i);box.appendChild(bar);
  if(grow)requestAnimationFrame(function(){requestAnimationFrame(function(){i.style.width=w;});});
  var sub=mk("div","us-lim-sub"),fw=flagWords(x.share);if(fw){sub.appendChild(mk("b",null,fw));if(x.detail||x.reset)sub.appendChild(D.createTextNode(" · "));}
  sub.appendChild(D.createTextNode([x.detail,x.reset].filter(Boolean).join(" · ")));if(sub.textContent)box.appendChild(sub);return box;}
function facts(list){var dl=mk("dl","us-facts");list.forEach(function(f){dl.appendChild(mk("dt",null,f[0]));dl.appendChild(mk("dd",null,f[1]));});return dl;}
function lineOf(c,o){if(o.lead){var x=o.lead,fw=flagWords(x.share);return x.name+" · "+pc(x.share)+" used"+(fw?" · "+fw.toLowerCase():"");}
  if(o.facts.length)return o.facts[0][0]+": "+o.facts[0][1];
  if(o.busy)return "Asking…";if(o.err)return "Could not ask";
  if(c.p==="anthropic"||c.p==="openai")return "Limits a minute, with each answer";
  if(c.p==="gemini")return "Listed in Google AI Studio";
  if(o.asked)return "Not asked yet";return "No figures published";}

/* ---------- 8. the panel ---------- */
var menu=null,anchor=null,FOCUS="",openAt=0,liveT=0;
function svcSection(c,o,isCur,grow){var sec=mk("section","us-sec");sec.setAttribute("aria-label",c.name);
  var sh=mk("div","us-sh");sh.appendChild(mk("span","us-nm",c.name));if(isCur)sh.appendChild(mk("span","us-chip","answering now"));sec.appendChild(sh);
  if(o.lims.length)o.lims.forEach(function(x){sec.appendChild(limit(x,grow));});
  else if(o.asked&&!o.has&&(o.busy||!o.err)){var wt=mk("div","us-wait");wt.setAttribute("aria-label","Asking "+c.name);wt.appendChild(mk("i"));wt.appendChild(mk("i"));sec.appendChild(wt);}
  if(o.facts.length)sec.appendChild(facts(o.facts));
  if(o.err)sec.appendChild(mk("div","us-note",o.err+(o.has&&o.at?" The figures shown are from "+when(o.at)+".":"")));
  o.notes.forEach(function(t){sec.appendChild(mk("div","us-note",t));});
  if(o.said)sec.appendChild(mk("div","us-said",o.said));
  var m=o.mine;if(m&&m[0]){var n=mk("div","us-note");n.appendChild(mk("b",null,"Counted by this app: "));n.appendChild(D.createTextNode(n0(m[0])+(m[0]===1?" answer":" answers")+" in the last 24 hours"+(m[1]||m[2]?" · "+n0(m[1]+m[2])+" tokens":"")));sec.appendChild(n);}
  if(o.links.length){var g=mk("div","us-gos");o.links.forEach(function(l){g.appendChild(goKey(l[0],l[1]));});sec.appendChild(g);}
  return sec;}
function row(c,o,isCur){var b=mk("button","eff-opt us-row");b.type="button";var st=o.lead?state3(o.lead.share):"";if(st)b.classList.add(st);
  var t=mk("span","us-row-t");t.appendChild(mk("span","us-row-nm",c.name+(isCur?" · answering now":"")));t.appendChild(mk("span","us-row-sub",lineOf(c,o)));b.appendChild(t);
  var f=mk("span","us-row-f");if(o.lead){f.appendChild(ring(o.lead.share));f.appendChild(D.createTextNode(pc(o.lead.share)));}f.appendChild(mk("span","us-chev","›"));b.appendChild(f);
  b.setAttribute("aria-label",c.name+": "+lineOf(c,o)+". Show it in full.");
  b.addEventListener("click",function(e){e.stopPropagation();sound("keys");FOCUS=c.id;build(true);try{menu.scrollTop=0;}catch(_){}});return b;}
function build(grow){if(!menu)return;var all=conns(),cur=curSvc(all),list=all.svc;
  var focus=list.filter(function(s){return s.id===FOCUS;})[0]||cur||null;
  var keepScroll=menu.scrollTop;menu.innerHTML="";
  var top=mk("div","us-top");top.insertAdjacentHTML("beforeend",GAUGE);top.appendChild(mk("span","us-title","Usage"));
  var again=mk("button","chat-top-key sq us-again"+(Object.keys(BUSY).length?" busy":""));again.type="button";again.innerHTML=TURN;again.setAttribute("aria-label","Ask the services again");again.title="Ask again";
  again.addEventListener("click",function(e){e.stopPropagation();sound("keys");askAll(true);build(false);});top.appendChild(again);menu.appendChild(top);
  if(focus){var fo=view(focus);menu.appendChild(svcSection(focus,fo,!!cur&&focus.id===cur.id,grow));}
  else{var sec=mk("section","us-sec"),sh=mk("div","us-sh");sh.appendChild(mk("span","us-nm",list.length?"On your own device":"No cloud service yet"));if(list.length||all.own.length)sh.appendChild(mk("span","us-chip","answering now"));sec.appendChild(sh);
    sec.appendChild(mk("div","us-note",list.length?"The model answering now runs on your own device or computer: it has no limits.":"Connect a cloud service in Settings, under Connect a cloud or server model, and its usage and limits show here."));menu.appendChild(sec);}
  var others=list.filter(function(s){return !focus||s.id!==focus.id;});
  if(others.length){menu.appendChild(mk("div","us-sep"));menu.appendChild(mk("div","us-h",focus?"Your other services":"Your cloud services"));
    others.forEach(function(s){menu.appendChild(row(s,view(s),!!cur&&s.id===cur.id));});}
  if(all.own.length){menu.appendChild(mk("div","us-note us-own","On your own computers, with no limits: "+all.own.join(", ")+"."));}
  menu.appendChild(mk("div","us-sep"));menu.appendChild(mk("div","us-h","Claude and ChatGPT plans"));
  menu.appendChild(mk("div","us-note","Their session and weekly limits are shown only on their own sites, under Settings, Usage. One press opens them here."));
  var g=mk("div","us-gos");g.appendChild(goKey("Claude usage",CLAUDE_URL));g.appendChild(goKey("ChatGPT",CHATGPT_URL,"Opens chatgpt.com in this app's browser: then Settings, Usage"));menu.appendChild(g);
  var fs=focus?U().svc[focus.id]:null,ft=mk("div","us-foot");
  ft.textContent=(fs&&fs.at&&!fs.err?"Updated "+ago(fs.at)+". ":"")+"Each service is asked with your own key, only while this is open.";menu.appendChild(ft);
  var fade=mk("div","us-fade");fade.setAttribute("aria-hidden","true");menu.appendChild(fade);
  try{var bg=getComputedStyle(menu).backgroundColor;if(bg&&bg!=="rgba(0, 0, 0, 0)"&&bg!=="transparent")menu.style.setProperty("--us-bg",bg);}catch(_){}
  if(!grow)menu.scrollTop=keepScroll;
  if(!menu.hidden){place();more();}}
function more(){if(menu)menu.classList.toggle("more",menu.scrollHeight-menu.scrollTop-menu.clientHeight>8);}
function place(){if(!menu||!anchor)return;try{var k=anchor.getBoundingClientRect(),w=menu.offsetWidth||344,h=menu.offsetHeight||400,left=Math.max(8,Math.min(k.right-w,innerWidth-w-8));
  var up=!menu.classList.contains("down");if(up&&k.top-h-10<8&&innerHeight-k.bottom>k.top){up=false;}
  menu.classList.toggle("down",!up);menu.style.left=Math.round(left)+"px";
  if(up){menu.style.bottom=Math.round(innerHeight-k.top+8)+"px";menu.style.top="auto";}else{menu.style.top=Math.round(k.bottom+8)+"px";menu.style.bottom="auto";}}catch(e){}}
function ensureMenu(){if(menu)return menu;menu=mk("div","eff-menu us-menu");menu.id="usMenu";menu.setAttribute("role","dialog");menu.setAttribute("aria-label","Usage");menu.hidden=true;D.body.appendChild(menu);
  menu.addEventListener("click",function(e){e.stopPropagation();});
  menu.addEventListener("scroll",more,{passive:true});
  menu.addEventListener("keydown",function(e){if(e.key==="Escape"){e.preventDefault();var a=anchor;close();try{a&&a.focus();}catch(_){}}
    else if(e.key==="ArrowDown"||e.key==="ArrowUp"){var bs=[].slice.call(menu.querySelectorAll("button")),i=bs.indexOf(D.activeElement);if(!bs.length)return;e.preventDefault();var n=bs[(i+(e.key==="ArrowDown"?1:bs.length-1)+bs.length)%bs.length];if(n)n.focus();}});
  D.addEventListener("click",function(){if(menu&&!menu.hidden)close();});
  W.addEventListener("resize",function(){if(menu&&!menu.hidden)place();});
  W.addEventListener("scroll",function(){if(menu&&!menu.hidden)place();},true);
  return menu;}
function open(from,down){ensureMenu();if(!menu.hidden&&anchor===from){close();return;}
  if(!menu.hidden)close();anchor=from;FOCUS="";menu.classList.toggle("down",!!down);menu.hidden=false;openAt=Date.now();
  KEYS.forEach(function(k){k.setAttribute("aria-expanded",k===from?"true":"false");});
  askAll(false);build(true);place();more();sound("cards");
  try{var f=menu.querySelector(".us-again");if(f&&from&&from.matches&&from.matches(":focus-visible"))f.focus();}catch(_){}
  clearInterval(liveT);var n=0;liveT=setInterval(function(){if(!menu||menu.hidden){clearInterval(liveT);return;}if(!seenNow())return;n++;if(n%4===0)askAll(false);build(false);},30000);}
function close(){if(!menu||menu.hidden)return;menu.hidden=true;clearInterval(liveT);KEYS.forEach(function(k){k.setAttribute("aria-expanded","false");});}
var pt=0;function paintSoon(){if(pt)return;pt=setTimeout(function(){pt=0;try{paintKeys();}catch(e){}if(menu&&!menu.hidden)try{build(false);}catch(e){}},120);}

/* ---------- 9. the key, in the chat textbox and wherever a textbox asks for it ---------- */
var KEYS=[];
function glance(){var all=conns(),c=curSvc(all);if(!c)return all.svc.length?{t:"The model answering now has no limits",share:null}:{t:"No cloud service connected yet",share:null};
  var o=view(c);if(o.lead)return {t:c.name+": "+o.lead.name.toLowerCase()+" "+pc(o.lead.share)+" used"+(o.lead.reset?". "+o.lead.reset:""),share:o.lead.share,lead:o.lead};
  if(o.facts.length)return {t:c.name+": "+o.facts[0][0].toLowerCase()+" "+o.facts[0][1],share:null};
  return {t:c.name+": "+lineOf(c,o).toLowerCase(),share:null};}
function paintKey(k,g){k.innerHTML="";var sh=g.share;k.appendChild(ring(sh));
  k.classList.remove("warn","bad");var st=sh!=null?state3(sh):"";if(st)k.classList.add(st);
  if(sh!=null){k.appendChild(mk("span","us-pc",pc(sh)));k.classList.remove("only");}else k.classList.add("only");
  k.setAttribute("aria-label","Usage. "+g.t+". Press to see every limit.");k.title=g.t;}
function paintKeys(){KEYS=KEYS.filter(function(k){return D.body.contains(k);});var g=glance();KEYS.forEach(function(k){paintKey(k,g);});}
function addKey(bar,before){if(!bar)return null;var have=bar.querySelector(":scope > .us-wrap");if(have)return have.firstChild;
  var w=mk("span","us-wrap"),k=mk("button","chat-top-key us-key");k.type="button";k.setAttribute("aria-haspopup","dialog");k.setAttribute("aria-expanded","false");w.appendChild(k);
  if(before&&before.parentNode===bar)bar.insertBefore(w,before);else bar.appendChild(w);
  k.addEventListener("click",function(e){e.stopPropagation();sound("keys");open(k,false);});
  KEYS.push(k);paintKey(k,glance());
  try{if("IntersectionObserver" in W){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)askCur(10*MINUTE);});},{threshold:0.2});io.observe(k);}}catch(e){}
  try{if(W.IngEffort&&typeof W.IngEffort.fit==="function")W.IngEffort.fit();}catch(e){}
  return k;}
function chatKey(){var bar=D.querySelector("#page-chat .composer-bar");if(!bar)return false;var mb=$("chatModelBtn");addKey(bar,mb&&mb.parentNode===bar?mb:$("chatSend"));return true;}

/* ---------- 10. Who answers, in the top bar: the service at a glance, and the panel one press away ---------- */
function addToWho(p){if(!p)return;var old=p.querySelector(".us-wa");if(old){var s=old.querySelector(".wa-sub");if(s)s.textContent=glance().t;return;}var sep=p.querySelector(".wa-sep");if(!sep)return;
  var b=mk("button","wa-row us-wa");b.type="button";b.setAttribute("role","menuitem");var t=mk("span","wa-txt");t.appendChild(mk("span",null,"Usage"));
  t.appendChild(mk("span","wa-sub",glance().t));b.appendChild(t);
  b.addEventListener("click",function(e){e.stopPropagation();p.hidden=true;var pill=$("activeModelPill");try{pill.setAttribute("aria-expanded","false");}catch(_){}
    setTimeout(function(){open(pill||b,true);},30);});
  sep.parentNode.insertBefore(b,sep.nextSibling);}
function watchWho(){var p=$("waPop");
  if(!p){try{var mo=new MutationObserver(function(){if($("waPop")){mo.disconnect();watchWho();}});mo.observe(D.body,{childList:true});}catch(e){}return;}
  try{new MutationObserver(function(){if(!p.hidden)addToWho(p);}).observe(p,{attributes:true,attributeFilter:["hidden"],childList:true});}catch(e){}
  if(!p.hidden)addToWho(p);}

/* ---------- 11. start ---------- */
function start(){if(!chatKey()){setTimeout(start,1200);return;}watchWho();
  try{D.addEventListener("visibilitychange",function(){if(D.visibilityState==="visible")paintKeys();});}catch(e){}
  setInterval(function(){if(seenNow())paintKeys();},60000);}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else setTimeout(start,0);
W.IngUsage={open:function(from,down){open(from||KEYS[0]||D.body,down);},close:close,addKey:addKey,ask:askAll,counted:counted,limits:function(slot){return U().rl[slot]||null;},glance:function(){return glance().t;},paint:paintKeys};
try{window.__ingParts["p451"]="ok";}catch(_){}
})();
</script>
