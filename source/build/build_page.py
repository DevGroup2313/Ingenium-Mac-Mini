"""Build the new ingenium.html from the pristine 3.12 page: exact source edits
(each must match exactly once), then the new modules before the last script."""
import sys, os, re, glob, json, base64
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import editions  # 6.2: ING_EDITION=master (the default), full, gift or demo (editions.py)
ED = editions.name()
_bp = os.path.join(HERE, "base312.html")
if os.path.exists(_bp):
    base = open(_bp, encoding="utf-8").read()
else:  # the repository keeps the 3.12 base gzipped (source/build/base312.html.gz)
    import gzip
    base = gzip.open(_bp + ".gz", "rt", encoding="utf-8").read()
out = base
EDITS = []
def edit(old, new, label, times=1):
    EDITS.append((old, new, label, times))

# ---- 6.7 (security audit, 25 October 2026): on Android the app now gives its bridge only to Ingenium's own frames, as a web
#      message listener named IngeniumNativeMsg (MainActivity.java), because a JavaScript interface reaches every frame,
#      sandboxed previews of pages Ingenium did not write included. This gives the listener the shape the page has always
#      used (IngeniumNative.call and IngeniumNative.saveFile), before any other script runs. On an older web view the app
#      keeps the JavaScript interface, IngeniumNative is already there, and this does nothing. ----
edit('<head>\n<meta charset="utf-8">\n<script>/* R100',
     '<head>\n<meta charset="utf-8">\n<script>(function(){try{var m=window.IngeniumNativeMsg;if(window.IngeniumNative||!m||typeof m.postMessage!=="function")return;'
     'window.IngeniumNative={call:function(j){m.postMessage(String(j));},saveFile:function(n,t,b){m.postMessage(JSON.stringify({method:"saveFile",'
     'args:{name:String(n),mime:String(t),b64:String(b)},callId:""}));return true;}};}catch(e){}})();</script>\n<script>/* R100',
     "6.7 the Android bridge as a message listener, in the page's own frame only")

# ---- 6.7 (security audit, 25 October 2026): one sanitiser for markup that comes from outside Ingenium's own code
#      (safe_html.js). It takes the place of the 3.12 page's sanitizeHtml, which nothing called. Ingenium's page keeps it as
#      IngSafe (its link guard on: a link to another site opens in a new window, never in Ingenium's own); modules/r118.js puts
#      the same source first in each carried app's frame. Sticky notes are drawn through it, their previews and search
#      snippets are read as words in a document with no window, so no markup in them can load or run. ----
_SAFE = open(os.path.join(HERE, "safe_html.js"), encoding="utf-8").read().strip()
if "</script" in _SAFE.lower() or "<!--" in _SAFE:
    sys.exit("safe_html.js: it must not hold </script or <!-- (it is written into a script)")
edit('function sanitizeHtml(html){var t=document.createElement("template");t.innerHTML=html||"";\n'
     '  t.content.querySelectorAll("script,style,iframe,object,embed,link,meta,form").forEach(function(n){n.remove();});\n'
     '  t.content.querySelectorAll("*").forEach(function(n){Array.prototype.slice.call(n.attributes).forEach(function(a){\n'
     '    var nm=a.name.toLowerCase(),v=String(a.value||"").replace(/\\s+/g,"").toLowerCase();\n'
     '    if(nm.indexOf("on")===0||((nm==="href"||nm==="src")&&v.indexOf("javascript:")===0)||(nm==="xlink:href"&&v.indexOf("javascript:")===0))n.removeAttribute(a.name);});});\n'
     '  return t.innerHTML;}',
     _SAFE + '\nvar IngSafe=ingSafeMake(window);IngSafe.src=String(ingSafeMake);IngSafe.install({links:1});\n'
     'function sanitizeHtml(html){return IngSafe.html(html);}',
     "6.7 one sanitiser, and the link guard")
edit('function stickyPreview(n){try{var d=document.createElement("div");d.innerHTML=(n&&n.text)||"";var t=(d.textContent||"").trim();',
     'function stickyPreview(n){try{var t=IngSafe.text((n&&n.text)||"").trim();', "6.7 a note's preview read as words")
edit('body.innerHTML=n.text||"";', 'body.innerHTML=sanitizeHtml(n.text||"");', "6.7 a note drawn as formatting only")
edit('var d=document.createElement("div");d.innerHTML=n.text||"";return (d.innerText||d.textContent||"").trim();',
     'return IngSafe.text(n.text||"").trim();', "6.7 notes handed on as words")
edit('function stripTags(h){var d=document.createElement("div");d.innerHTML=String(h||"");return (d.textContent||"").replace(/\\s+/g," ").trim();}',
     'function stripTags(h){return IngSafe.text(String(h||"")).replace(/\\s+/g," ").trim();}', "6.7 search snippets read as words")
# 6.7 (page-injection 3): the stage keys a page's store by where it comes from (modules/r179.js). The places that open a
# Code app's file say so here: the app's id and the file's name (sid), and when the app was made (born), so every edit and
# version of the app keeps its data and a file of the same name elsewhere cannot reach it.
edit('if(h)csShow({kind:"file",html:h,name:(m?m.name:pr.name)},{user:true});',
     'if(h)csShow({kind:"file",html:h,name:(m?m.name:pr.name),sid:"code:"+pr.id+":"+String(m?m.name:"").slice(0,120),born:pr.made||0},{user:true});',
     "6.7 a Code app's preview keeps its store by the app")
edit('if(/\\.html?$/i.test(f.name))csShow({kind:"file",html:t||"",name:f.name},{user:true});',
     'if(/\\.html?$/i.test(f.name))csShow({kind:"file",html:t||"",name:f.name,sid:"code:"+pr.id+":"+String(f.name).slice(0,120),born:pr.made||0},{user:true});',
     "6.7 a Code app's page keeps its store by the app")
edit('if(e.kind==="page")csShow({kind:"file",html:t,name:e.file},{user:true});',
     'if(e.kind==="page"){var __pr=(typeof ccProj==="function")?ccProj():null;'
     'csShow({kind:"file",html:t,name:e.file,sid:__pr?"code:"+__pr.id+":"+String(e.file).slice(0,120):"chat:"+String(curChat().id).slice(0,40)+":file:"+String(e.file).slice(0,120),born:__pr?(__pr.made||0):0},{user:true});}',
     "6.7 a changed file keeps the store of its app or conversation")

# ---- R123: a window of its own (#ingapp=...) shows one app and never writes Ingenium's own desk, so it can never
#      put an older copy of the desk over the newer one the main window keeps ----
edit('function saveState(){try{\n  state.__deskAt=Date.now();',
     'function saveState(){if(/[#&]ingapp=/.test(location.hash||""))return;try{\n  state.__deskAt=Date.now();', "R123 lite window never saves")

# ---- R125: the chaptered tour opens again. The 3.12 page's short feature tour (seven cards) declared its own
#      tourStart(i) and tourEnd() at the top level, after the chaptered tour's, so it replaced them: the door's tour key,
#      Home's, and every chapter in the Chapters menu opened the seven cards instead of the chaptered tour, and the
#      chaptered tour's End called the short tour's. The short tour keeps its cards under names of its own. ----
edit('function tourStart(i){i=i||0;var s=TOUR[i];if(!s){tourEnd();return;}',
     'function featTourStart(i){i=i||0;var s=TOUR[i];if(!s){featTourEnd();return;}', "R125 short tour start")
edit('sk.onclick=tourEnd;', 'sk.onclick=featTourEnd;', "R125 short tour close")
edit('bk.onclick=function(){tourStart(i-1);};', 'bk.onclick=function(){featTourStart(i-1);};', "R125 short tour back")
edit('nx.onclick=function(){tourStart(i+1);};', 'nx.onclick=function(){featTourStart(i+1);};', "R125 short tour next")
edit('function tourEnd(){var ov=$("tourOv");', 'function featTourEnd(){var ov=$("tourOv");', "R125 short tour end")
edit('if(e.key==="Escape"&&$("tourOv"))tourEnd();', 'if(e.key==="Escape"&&$("tourOv"))featTourEnd();', "R125 short tour escape")

# ---- R125: the short tour's ring rule (a fixed box with a page-wide shade) is kept to its own overlay. The chaptered
#      tour marks the element it describes with the same class, tour-ring, so every element it rang was lifted out of
#      the page (position: fixed) and laid over its neighbours, with a shade round it: Lector's app tiles over the line
#      below them, a reply's thinking over the reply. ----
edit('.tour-ring{position:fixed;border-radius:14px;box-shadow:0 0 0 4px var(--accent),0 0 0 9999px rgba(20,12,36,.42);transition:all .25s ease}',
     '#tourOv .tour-ring{position:fixed;border-radius:14px;box-shadow:0 0 0 4px var(--accent),0 0 0 9999px rgba(20,12,36,.42);transition:all .25s ease}',
     "R125 short tour ring kept to its overlay")

# ---- R125: the tour's example conversation shows again. Opening the Chat page now chooses the conversation the page
#      remembers (ccEnter, in the Chat and Code pages), which came after the tour had chosen its example, so the cards
#      "A reply arrives" and "Reading its thinking" showed an empty page. The example is chosen once the page is open;
#      what the page remembers is left alone. ----
edit('  state.activeChat=c.id;go("chat");\n  if(done&&!c.messages.length){',
     '  go("chat");state.activeChat=c.id;\n  if(done&&!c.messages.length){', "R125 tour example chat")

# ---- R192 (Ingenium 6.9, 30 October 2026): the tour's example conversation, read again. The owner's words: "I want a
#      better example for Ingenium's chat tour because the current one kind of reads a little weird when it shows the
#      "Thinking" box." The packing list's thinking spoke of the person in the third person ("They are walking in hills"),
#      as a note about someone else; the reply was a list of socks. The example is now one she might ask: planning the
#      writing of a research proposal, the thinking in the model's own first person, weighing the weeks before it answers,
#      and a reply that is short, dated and kind. The three texts are the tour's alone (tourDemoChat, tourDemoRun). ----
edit('var TOUR_Q="What should I pack for a weekend walking trip in the hills?";',
     # 7.77 (24 November 2026, her words: "it asks for guidance with planning for PhD applications which feels way too close to home and may
     # give off the wrong idea. I want the demonstration prompt to be replaced with another live demonstration prompt that actually
     # demonstrates using Ingenium's chat pages to actually build an app or something else"): Chat now makes something practical, a
     # week's meal plan on a small budget as a table, with its shopping list; Code builds a small app (modules/r222.js).
     'var TOUR_Q="Make me a simple meal plan for one week on a small budget, as a table, then the shopping list.";', "R192 the tour's question")
edit('var TOUR_A="Here is a light list for two days:\\n\\n1. **Layers**: a warm top and a waterproof jacket.\\n2. **Feet**: comfortable boots and two pairs of thick socks.\\n3. **Food and water**: about 2 litres of water, lunch and snacks.\\n4. **Safety**: a map, a charged phone and a small first-aid kit.\\n\\nCheck the weather forecast the evening before you leave.";',
     'var TOUR_A="Here is a week whose meals share their ingredients, so little is wasted:\\n\\n| Day | Breakfast | Lunch | Dinner |\\n|---|---|---|---|\\n| Monday | Porridge with banana | Egg fried rice | Lentil and tomato stew |\\n| Tuesday | Porridge with banana | Lentil stew, from Monday | Vegetable omelette |\\n| Wednesday | Toast and eggs | Omelette sandwich | Rice with vegetables and egg |\\n| Thursday | Porridge with banana | Rice, from Wednesday | Tomato pasta |\\n| Friday | Toast and eggs | Pasta, from Thursday | Lentil curry with rice |\\n| Saturday | Porridge with banana | Curry, from Friday | Vegetable soup with bread |\\n| Sunday | Toast and eggs | Soup, from Saturday | Pasta with peas and egg |\\n\\n**The shopping list**\\n\\n- **Cupboard**: oats, rice, pasta, red lentils, two tins of tomatoes, curry powder\\n- **Fridge**: a dozen eggs, butter\\n- **Fresh**: bananas, onions, carrots, a loaf of bread\\n- **Frozen**: mixed vegetables, peas\\n\\nCook each dinner for two and keep half for the next day\\u2019s lunch.";',
     "R192 the tour's reply")
edit('var TOUR_THINK="They are walking in hills for a weekend. Weather in hills changes quickly, so layers and a waterproof come first. Two days means food and water for each day. Safety: a map in case the phone has no signal. Keep the list short and practical.";',
     # 6.9.5 (3 November 2026, her words again: "the current one kind of reads a little weird when it shows the "Thinking" box"): the
     # thinking began with nearly the reply's own first sentence ("Three weeks is enough…"), so it read as a first draft of the
     # reply. It now weighs what the reply rests on (what depends on what, the usual trap, a reader's days) and only then decides.
     'var TOUR_THINK="A whole week of meals is a lot to take in at once, so a table with the days down the side will be calmer to read. On a small budget the meals should share their ingredients: oats, eggs, rice, lentils, tinned tomatoes, frozen vegetables and bananas go a long way. If each dinner is cooked for two, half of it is the next day\\u2019s lunch, which saves money and time. Then the shopping list, grouped as a shop is laid out, so nothing is bought twice.";',
     "R192 the tour's thinking")

# ---- R101: the reply keeps at most half the memory; her request is never the part cut ----
edit('  return Math.max(1500,(ctx-replyTokens()-256)*3);}',
     '  /* R101: the reply keeps at most half of the memory, so a document or a change never leaves 1,500 characters for everything else */\n'
     '  return Math.max(1500,(ctx-Math.min(replyTokens(),Math.floor(ctx*0.5))-256)*3);}', "chatBudget")
edit('      if(wantNote&&x.rulesNote)body+=x.rulesNote;}',
     '      if(wantNote&&x.rulesNote)body+=x.rulesNote;if(x.makeNote)body+=x.makeNote;}', "makeNote")
edit('  function size(m){return typeof m.content==="string"?m.content.length:m.content.reduce(function(a,p){return a+(p.text?p.text.length:1200);},0);}',
     '  function size(m){return typeof m.content==="string"?m.content.length:m.content.reduce(function(a,p){return a+(p.text?p.text.length:1200);},0);}\n'
     '  /* R101: what she wrote (with the notes that follow it) is the end of her message; the files and findings come before it */\n'
     '  var tails=hist.map(function(x){return x.role==="me"?String(x.text||"")+(wantNote&&x.rulesNote?x.rulesNote:"")+(x.makeNote||""):"";});', "tails")
edit('  if(used>budget){while(msgs.length>1&&used>budget*0.66){used-=size(msgs.shift());hist.shift();moved=true;}}\n'
     '  while(msgs.length>1&&msgs[0].role==="assistant"){used-=size(msgs.shift());hist.shift();moved=true;}',
     '  if(used>budget){while(msgs.length>1&&used>budget*0.66){used-=size(msgs.shift());hist.shift();tails.shift();moved=true;}}\n'
     '  while(msgs.length>1&&msgs[0].role==="assistant"){used-=size(msgs.shift());hist.shift();tails.shift();moved=true;}', "shift tails")
edit('  if(used>budget&&msgs.length&&typeof msgs[0].content==="string"){var keep=Math.max(800,msgs[0].content.length-(used-budget));\n'
     '    msgs[0].content=msgs[0].content.slice(0,keep)+"\\n[the rest was left out to fit the model\'s memory]";msgs.cut=true;}',
     '  /* R101: when it is still too long, her attached text is shortened in its middle; her request, at the end, is kept whole,\n'
     '     and nothing says "left out" when nothing was */\n'
     '  if(used>budget&&msgs.length&&typeof msgs[0].content==="string"){var over=used-budget,c0=msgs[0].content,tl=tails[0]||"";\n'
     '    if(tl&&c0.length>tl.length+400&&c0.slice(c0.length-tl.length)===tl){var lead=c0.slice(0,c0.length-tl.length),kl=Math.max(600,lead.length-over);\n'
     '      if(kl<lead.length){var hd=Math.floor(kl*0.7);msgs[0].content=lead.slice(0,hd)+"\\n[… part of the attached text was left out here to fit the model\'s memory …]\\n"+lead.slice(lead.length-(kl-hd))+tl;msgs.cut=true;}}\n'
     '    else{var keep=Math.max(800,c0.length-over);if(keep<c0.length){msgs[0].content=c0.slice(0,keep)+"\\n[the rest was left out to fit the model\'s memory]";msgs.cut=true;}}}', "cut")
edit('if(f.media)o.media=f.media;return o;})',
     'if(f.media)o.media=f.media;if(f.docx)o.docx=f.docx;return o;})', "docx ref")
edit('("You are "+n+", a private AI assistant running entirely on the person\'s own device."),',
     '("You are "+n+", a private AI assistant running entirely on the person\'s own device."),\n'
     '    "- You can make and change files here: Ingenium turns what you write into Word and PDF documents, web pages and apps, spreadsheets and slides, and applies your changes to the person\'s own files. Never say that you cannot create, edit or save files.",', "core capability")
edit('    if(p.thinking!=null)body.chat_template_kwargs={enable_thinking:!!p.thinking};',
     '    if(p.thinking!=null)body.chat_template_kwargs={enable_thinking:!!p.thinking};\n'
     '    /* R101: thinking has a budget (llama.cpp ends the thoughts there and the answer begins) */\n'
     '    if(p.thinking&&p.thinking_budget>0){body.thinking_budget_tokens=p.thinking_budget;body.reasoning_budget_message="\\n\\nI have thought enough. Now I write the answer.\\n";}', "thinking budget")

# ---- R102: the chat's grip resizes within the window ----
edit('    function mv(ev){var h=Math.max(320,Math.min(4000,Math.round(h0+ev.clientY-y0)));document.documentElement.style.setProperty("--chat-h",h+"px");}',
     '    function mv(ev){var h=Math.max(320,Math.min(4000,Math.round(h0+ev.clientY-y0)));if(window.r2Grip){r2Grip(h,false);return;}document.documentElement.style.setProperty("--chat-h",h+"px");}', "grip move")
edit('  g.addEventListener("keydown",function(e){if(e.key!=="ArrowUp"&&e.key!=="ArrowDown")return;e.preventDefault();var h=Math.round(wrap.getBoundingClientRect().height)+(e.key==="ArrowDown"?40:-40);h=Math.max(320,Math.min(4000,h));',
     '  g.addEventListener("keydown",function(e){if(e.key!=="ArrowUp"&&e.key!=="ArrowDown")return;e.preventDefault();var h=Math.round(wrap.getBoundingClientRect().height)+(e.key==="ArrowDown"?40:-40);h=Math.max(320,Math.min(4000,h));if(window.r2Grip){r2Grip(h,true);return;}', "grip keys")

# ---- R105: coding models for every device ----
edit('reasons before it writes code."}},\n  /* per device:',
     'reasons before it writes code."},\n    /* R105 (16 October 2026): coding models for every device, her word: "build into Ingenium some really strong, fast and\n       accurate and really powerful local models for coding ... the best models per devices ... for me to choose from".\n       Each file\'s name, size and SHA-256 were read from Hugging Face by .github/workflows/lineup-sources.yml on the day,\n       and each downloads without signing in. Scores are the makers\' own, from their model cards. */\n    "mellum2.1-12b-thinking":{name:"Mellum2.1 12B Thinking",maker:"JetBrains",params:12,thinks:true,\n      file:"Mellum2.1-12B-A2.5B-Thinking-Q4_K_M.gguf",size:8071295264,sha256:"ecc4d5b8107fc219e23c494b2d107552137637b6c6002ee713e0ba8af7fa2755",\n      url:"https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF/resolve/main/Mellum2.1-12B-A2.5B-Thinking-Q4_K_M.gguf",\n      page:"https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"JetBrains\' coding model, updated on 7 October 2026. In its maker\'s tests it scores 82 on LiveCodeBench v6, 91.5 on HumanEval+ and 47 on SWE-bench Verified, well ahead of Mellum2. Only about 2.5B of its 12B parameters work on each word, so it writes quickly, and it reasons before it writes code."},\n    "gemma-4-12b":{name:"Gemma 4 12B",maker:"Google",params:12,thinks:true,\n      file:"gemma-4-12b-it-qat-q4_0.gguf",size:6975879296,sha256:"93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b",\n      url:"https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/resolve/main/gemma-4-12b-it-qat-q4_0.gguf",\n      page:"https://huggingface.co/google/gemma-4-12B-it",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"Google\'s model of May 2026, in Google\'s own 4-bit form: 72% on LiveCodeBench v6 in its maker\'s tests, with broad knowledge besides code and a long memory (256K tokens). It can also read pictures.",\n      vision:{repos:["google/gemma-4-12B-it-qat-q4_0-gguf"],prefer:["mmproj-gemma-4-12b-it-qat-q4_0.gguf"]}},\n    "gemma-4-26b-a4b":{name:"Gemma 4 26B A4B",maker:"Google",params:26,thinks:true,\n      file:"gemma-4-26B_q4_0-it.gguf",size:14439363584,sha256:"3eca3b8f6d7baf218a7dd6bba5fb59a56ee25fe2d567b6f5f589b4f697eca51d",\n      url:"https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/resolve/main/gemma-4-26B_q4_0-it.gguf",\n      page:"https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"Google\'s mixture-of-experts Gemma 4: 77.1% on LiveCodeBench v6 in its maker\'s tests, and only about 3.8B of its 25B parameters work on each word, so it answers almost as fast as a 4B model. For computers with about 24 GB of memory or more."},\n    "gemma-4-e4b":{name:"Gemma 4 E4B",maker:"Google",params:4,thinks:true,\n      file:"gemma-4-E4B_q4_0-it.gguf",size:5154941280,sha256:"676c35070db6dbe52f93e9c864ee0fba4eddea94b9c875d9cb10daff453fbaee",\n      url:"https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf/resolve/main/gemma-4-E4B_q4_0-it.gguf",\n      page:"https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"Google\'s Gemma 4 for phones and tablets: 4.5B parameters at work (52% on LiveCodeBench v6 in its maker\'s tests). For devices with about 12 GB of memory or more."},\n    "gemma-4-e2b":{name:"Gemma 4 E2B",maker:"Google",params:2,thinks:true,\n      file:"gemma-4-E2B_q4_0-it.gguf",size:3349516256,sha256:"fa401b55b07ee70a54c6dae3903c783a6e65064312529ea57175cb5f8dec6634",\n      url:"https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/resolve/main/gemma-4-E2B_q4_0-it.gguf",\n      page:"https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"The smallest Gemma 4: 2.3B parameters at work, and 44% on LiveCodeBench v6 in its maker\'s tests, a large step for its size. For phones and tablets with about 8 GB of memory."},\n    "lfm2.5-8b-a1b":{name:"LFM2.5 8B-A1B",maker:"Liquid AI",params:8,thinks:true,\n      file:"LFM2.5-8B-A1B-Q4_K_M.gguf",size:5155564768,sha256:"4923ec14f06b968b74d663e5949867d2d9c3bf13a20b8be1a9f9af39989b2bb0",\n      url:"https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF/resolve/main/LFM2.5-8B-A1B-Q4_K_M.gguf",\n      page:"https://huggingface.co/LiquidAI/LFM2.5-8B-A1B",licence:"LFM Open License v1.0",licenceUrl:"https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/raw/main/LICENSE",\n      why:"Liquid AI\'s mixture-of-experts model: of its 8.3B parameters only 1.5B work on each word, so it answers quickly even on a processor alone, and it reasons before it answers."},\n    "lfm2.5-24b-a2b":{name:"LFM2.5 24B-A2B",maker:"Liquid AI",params:24,thinks:true,\n      file:"LFM2.5-24B-A2B-Q4_K_M.gguf",size:14526258464,sha256:"d3334405b96228eb9908cdebb5c6194908f2da64282bda852afc3a3910c64e7d",\n      url:"https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF/resolve/main/LFM2.5-24B-A2B-Q4_K_M.gguf",\n      page:"https://huggingface.co/LiquidAI/LFM2.5-24B-A2B",licence:"LFM Open License v1.0",licenceUrl:"https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/raw/main/LICENSE",\n      why:"Liquid AI\'s largest model (9 October 2026), made for agents and tool use: about 2.4B of its 24B parameters work on each word, and its maker calls it competitive with Qwen3.6 35B-A3B on agent and tool tasks. In the maker\'s tests it is ahead on some of these and behind on others, and well behind on SWE-bench Verified, a coding test (51 against 66). For computers with about 24 GB of memory or more."},\n    "granite-4.2-3b":{name:"Granite 4.2 3B",maker:"IBM",params:3,thinks:false,\n      file:"granite-4.2-3b-Q4_K_M.gguf",size:2244011552,sha256:"e0406663965846ae22a403456eb826ccce5f450840491f71952f18a7cb78e7d5",\n      url:"https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF/resolve/main/granite-4.2-3b-Q4_K_M.gguf",\n      page:"https://huggingface.co/ibm-granite/granite-4.2-3b",licence:"Apache 2.0",licenceUrl:"https://www.apache.org/licenses/LICENSE-2.0",\n      why:"IBM\'s small model of August 2026, made for work and code, with a 128K memory. For tablets and phones with about 6 GB of memory or more."},\n    "qwen3-coder-30b-a3b":{name:"Qwen3-Coder 30B-A3B",maker:"Qwen (Alibaba)",params:30,thinks:false,\n      file:"Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf",size:18556689568,sha256:"fadc3e5f8d42bf7e894a785b05082e47daee4df26680389817e2093056f088ad",\n      url:"https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/resolve/main/Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf",\n      page:"https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct",licence:"Apache 2.0",licenceUrl:"https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/raw/main/LICENSE",\n      why:"Qwen\'s coding model for whole programs and whole code bases: 30.5B parameters with 3.3B at work on each word, and a 256K memory. It answers without stopping to think. For computers with about 32 GB of memory or more."},\n    "qwen2.5-coder-1.5b":{name:"Qwen2.5-Coder 1.5B",maker:"Qwen (Alibaba)",params:1.5,thinks:false,\n      file:"qwen2.5-coder-1.5b-instruct-q4_k_m.gguf",size:1117320768,sha256:"cc324af070c2ecbfd324a30884d2f951a7ff756aba85cb811a6ec436933bb046",\n      url:"https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf",\n      page:"https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct",licence:"Apache 2.0",licenceUrl:"https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/raw/main/LICENSE",\n      why:"Qwen\'s small coding model: quick on a tablet with little memory, for short pieces of code, checking and explaining. It knows far less than the larger models."}},\n  /* per device:',
     'R105 coding models')
edit('faber:["lfm2.5-2.6b","qwen3.5-2b","lfm2.5-1.2b-thinking"]}},',
     'faber:["gemma-4-e4b","gemma-4-e2b","lfm2.5-2.6b","granite-4.2-3b","qwen3.5-2b","qwen2.5-coder-1.5b","lfm2.5-1.2b-thinking"]}},',
     'R105 android faber')
edit('magister:["qwen3.5-4b","lfm2.5-2.6b"],faber:"lfm2.5-2.6b"}},',
     'magister:["qwen3.5-4b","lfm2.5-2.6b"],faber:["gemma-4-12b","lfm2.5-8b-a1b","gemma-4-e4b","gemma-4-e2b","lfm2.5-2.6b","granite-4.2-3b","qwen2.5-coder-1.5b"]}},',
     'R105 ios faber')
edit('faber:["mellum2-12b-thinking","lfm2.5-2.6b"]},\n      cpuOnly:{magister:"qwen3.5-4b"}},',
     'faber:["qwen3-coder-30b-a3b","gemma-4-26b-a4b","lfm2.5-24b-a2b","mellum2.1-12b-thinking","gemma-4-12b","lfm2.5-8b-a1b","mellum2-12b-thinking","lfm2.5-2.6b"]},\n      cpuOnly:{magister:"qwen3.5-4b"}},',
     'R105 desktop faber')
edit('faber:["mellum2-12b-thinking","lfm2.5-2.6b"]}}}};',
     'faber:["qwen3-coder-30b-a3b","gemma-4-26b-a4b","lfm2.5-24b-a2b","mellum2.1-12b-thinking","gemma-4-12b","lfm2.5-8b-a1b","mellum2-12b-thinking","lfm2.5-2.6b"]}}}};',
     'R105 mac faber')
edit('"mellum2":{temperature:0.6,top_p:0.95,top_k:20,min_p:0,repeat_penalty:1}};',
     '"mellum2":{temperature:0.6,top_p:0.95,top_k:20,min_p:0,repeat_penalty:1},\n  /* R105: Google\'s for Gemma, Qwen\'s for Qwen3-Coder, and Liquid AI\'s for its reasoning models */\n  "gemma4":{temperature:1.0,top_k:64,top_p:0.95,min_p:0,repeat_penalty:1},\n  "qwen3-coder":{temperature:0.7,top_p:0.8,top_k:20,min_p:0,repeat_penalty:1.05},\n  "lfm2.5-moe":{temperature:0.1,top_k:50,top_p:1,min_p:0,repeat_penalty:1.05}};',
     'R105 sampling')
edit('  if(/lfm2\\.?5/.test(txt)){if(/thinking/.test(txt))return "lfm2.5-1.2b-thinking";',
     '  if(/lfm2\\.?5/.test(txt)&&/8b-a1b|24b-a2b/.test(txt))return "lfm2.5-moe";\n  if(/gemma-?4/.test(txt))return "gemma4";\n  if(/qwen3-coder/.test(txt))return "qwen3-coder";\n  if(/lfm2\\.?5/.test(txt)){if(/thinking/.test(txt))return "lfm2.5-1.2b-thinking";',
     'R105 families')


# ---- R107 (16 October 2026): the master seal she approved goes on the documents about all four apps; a set's own name ----
edit('var seals=personal?[]:apps.filter(function(k){return ING_SEALS[k]&&k!=="master";}).slice(0,4);',
     '/* R107: a document about all four apps carries the master seal of The Offline Project, alone */\n'
     '  var seals=personal?[]:((meta.master||apps.length>=4)&&ING_SEALS.master?["master"]:apps.filter(function(k){return ING_SEALS[k]&&k!=="master";}).slice(0,4));', "R107 master seal")
edit("seals.map(function(k,i){return lxhImage(k,i,1.2)", "seals.map(function(k,i){return lxhImage(k,i,k===\"master\"?1.55:1.2)", "R107 master size")
edit('var name=personal?(author||String(heading||title).split(/·/)[0].trim()):(apps.length?apps.map(function(k){return LXH_NAMES[k];}).join(" and "):String(heading||title).split(/·/)[0].trim());',
     'var name=meta.name||(personal?(author||String(heading||title).split(/·/)[0].trim()):(apps.length?apps.map(function(k){return LXH_NAMES[k];}).join(" and "):String(heading||title).split(/·/)[0].trim()));', "R107 set name")
# ---- 8.39 (7 December 2026): a set with other apps beside her four keeps its crest on the Word cover (modules/r140.js), and each other
#      app's own logo stands beside it (meta.also, from modules/r108.js). Her words: "It still stacks up my apps together with their
#      individual logos instead of the unified "The Offline Project" shield logo." ----
edit('  var seals=personal?[]:((meta.master||apps.length>=4)&&ING_SEALS.master?["master"]:apps.filter(function(k){return ING_SEALS[k]&&k!=="master";}).slice(0,4));',
     '  var seals=personal?[]:((meta.master||apps.length>=4)&&ING_SEALS.master?["master"]:apps.filter(function(k){return ING_SEALS[k]&&k!=="master";}).slice(0,4))'
     '.concat((meta.also||[]).filter(function(k){return ING_SEALS[k]&&!LXH_NAMES[k]&&k!=="master";}));', "8.39 the other apps beside the crest")


# ---- R108: an app whose copy was lost (a store cleared) is kept again when its file is added again ----
edit('if(cur&&cur.sha256===meta.sha256)return Promise.resolve("same");',
     '/* R108: the same app again: "unchanged" only if its copy is really still here; a copy that was lost is kept again */\n'
     '  if(cur&&cur.sha256===meta.sha256)return libText(key).then(function(t){if(t)return "same";return libPut(cur.ref,u8,text).then(function(){return "kept";});},function(){return libPut(cur.ref,u8,text).then(function(){return "kept";});});', "R108 relink")

# ---- R2i (17 October 2026): her word, "give Inkwell's documents the Inkwell colour palette and design and the same for the
# Forge and Carpe Diem". The Word file keeps her house hand (Times New Roman at 12 points, her margins, numbered sections)
# and takes each app's own palette and its door's design: the title in the app's own ink and face, the small capitals
# between two fine gilt lines, "Prepared for" in the app's colour, a gilt rule under the cover, tables ruled in the
# app's colour; a document about two or more apps is set as The Offline Project (vellum ink and the master seal's gilt) ----
edit('var LXH_THEMES={cd:{accent:"1B6B93",sub:"454549",fill:"EAF2F7"},forge:{accent:"17577A",sub:"8A6A22",fill:"F6F0E2"},\n'
     '  ingenium:{accent:"6A3FB5",sub:"4B3A6E",fill:"F1ECFA"},inkwell:{accent:"1F4F68",sub:"8A6526",fill:"F4EFE3"},neutral:{accent:"2B2B33",sub:"454549",fill:"F2F2F4"}};',
     'var LXH_THEMES={cd:{accent:"1B6B93",sub:"145671",fill:"EAF2F7",title:"121218",line:"B88A3A",caps:"1B6B93",ink:"1D1D1F",ink2:"454549",font:"Georgia",rule:"1B6B93",roman:1,frame:"8DB5CA"},\n'
     '  forge:{accent:"17577A",sub:"A55A22",fill:"EEF1F4",title:"121619",line:"A55A22",caps:"1B6B93",ink:"121619",ink2:"39424C",font:"Georgia",rule:"39424C",roman:1,frame:"B4BEC8"},\n'
     '  ingenium:{accent:"6A3FB5",sub:"4B3A6E",fill:"F1ECFA",title:"4E2C8A",line:"B9A6DD",caps:"6A3FB5",ink:"1D1D1F",ink2:"454549",font:null,rule:"4A405A",upper:1,orn:1},\n'
     '  inkwell:{accent:"1F4F68",sub:"8A6526",fill:"F3ECDA",title:"1F4F68",line:"A97E2C",caps:"8A6526",ink:"231D15",ink2:"5F5646",font:"Georgia",rule:"A97E2C",frame:"D6C08E"},\n'
     '  family:{accent:"23364A",sub:"7A5F2E",fill:"F4EEDF",title:"1F2A36",line:"A8843C",caps:"8A6A2C",ink:"1F2A36",ink2:"4A4A52",font:"Georgia",rule:"A8843C",frame:"D2BC86"},\n'
     '  neutral:{accent:"2B2B33",sub:"454549",fill:"F2F2F4",title:"2B2B33",line:"8A7650",caps:"8A7650",ink:"1D1D1F",ink2:"454549",font:null,rule:"4A405A"}};', "R2i themes")
edit("function lxhRun(t,o){o=o||{};return '<w:r><w:rPr><w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\"/>'+(o.b?\"<w:b/>\":\"\")+(o.i?\"<w:i/>\":\"\")+(o.color?'<w:color w:val=\"'+o.color+'\"/>':\"\")+(o.sz?",
     "function lxhRun(t,o){o=o||{};var f=o.font||\"Times New Roman\";return '<w:r><w:rPr><w:rFonts w:ascii=\"'+f+'\" w:hAnsi=\"'+f+'\" w:cs=\"'+f+'\"/>'+(o.b?\"<w:b/>\":\"\")+(o.i?\"<w:i/>\":\"\")+(o.caps?\"<w:caps/>\":\"\")+(o.color?'<w:color w:val=\"'+o.color+'\"/>':\"\")+(o.caps?'<w:spacing w:val=\"'+o.caps+'\"/>':\"\")+(o.sz?", "R2i run face")
edit('var personal=kind==="cv"||kind==="cover",th=LXH_THEMES[personal?"neutral":(apps[0]||"neutral")];',
     'var personal=kind==="cv"||kind==="cover",th=LXH_THEMES[personal?"neutral":(apps.length>1?"family":(apps[0]||"neutral"))]||LXH_THEMES.neutral;', "R2i theme of the set")
edit("""  body.push(lxhPara(lxhRun(name,{b:1,sz:personal?22:20,color:th.accent}),{center:1,after:5,line:1.25}));
  body.push(lxhPara(lxhRun(meta.subtitle||label,{i:1,sz:12,color:"454549"}),{center:1,after:8,line:1.25}));
  if(meta.forText)body.push(lxhPara(lxhRun("Prepared for "+meta.forText,{sz:11,color:"454549"}),{center:1,after:4,line:1.25}));
  if(author&&!personal)body.push(lxhPara(lxhRun(author+"  ·  "+lxhMonth(),{sz:11,color:"454549"}),{center:1,after:4,line:1.25}));
  body.push(lxhPara(lxhRun("",{}),{after:10}));""",
     """  if(personal){body.push(lxhPara(lxhRun(name,{b:1,sz:22,color:th.accent}),{center:1,after:5,line:1.25}));
    body.push(lxhPara(lxhRun(meta.subtitle||label,{i:1,sz:12,color:"454549"}),{center:1,after:8,line:1.25}));
    if(meta.forText)body.push(lxhPara(lxhRun("Prepared for "+meta.forText,{sz:11,color:"454549"}),{center:1,after:4,line:1.25}));
    body.push(lxhPara(lxhRun("",{}),{after:10}));}
  else{/* R2i: the cover in the app's own design: its title, its small capitals between two fine lines, then for whom and by whom */
    var rom=function(n){var v=[[1000,"M"],[900,"CM"],[500,"D"],[400,"CD"],[100,"C"],[90,"XC"],[50,"L"],[40,"XL"],[10,"X"],[9,"IX"],[5,"V"],[4,"IV"],[1,"I"]],r="";v.forEach(function(p){while(n>=p[0]){r+=p[1];n-=p[0];}});return r;},dd=new Date(),
      LAT=["IANVARII","FEBRVARII","MARTII","APRILIS","MAII","IVNII","IVLII","AVGVSTI","SEPTEMBRIS","OCTOBRIS","NOVEMBRIS","DECEMBRIS"];
    /* Carpe Diem and The Forge carry the date as their doors write it (XVII\u00b7OCTOBRIS\u00b7MMXXVI), Ingenium its title in spaced capitals */
    body.push(lxhPara(lxhRun(name,{b:1,sz:th.upper?20:23,color:th.title||th.accent,font:th.font,caps:th.upper?70:0}),{center:1,after:6,line:1.2}));
    body.push(lxhPara(lxhRun("\\u2014\\u2014   ",{sz:9.5,color:th.line})+lxhRun(th.roman?rom(dd.getDate())+"\\u00b7"+LAT[dd.getMonth()]+"\\u00b7"+rom(dd.getFullYear()):(meta.subtitle||label),{b:1,sz:9.5,color:th.caps,caps:44})+lxhRun("   \\u2014\\u2014",{sz:9.5,color:th.line}),{center:1,after:th.roman?4:9,line:1.2}));
    if(th.roman)body.push(lxhPara(lxhRun(meta.subtitle||label,{i:1,sz:13,color:th.accent,font:th.font}),{center:1,after:8,line:1.25}));
    if(meta.forText)body.push(lxhPara(lxhRun("Prepared for "+meta.forText,{i:1,sz:12,color:th.accent}),{center:1,after:4,line:1.25}));
    if(author)body.push(lxhPara(lxhRun(author+"  ·  "+lxhMonth(),{sz:11,color:th.ink2||"454549"}),{center:1,after:4,line:1.25}));
    if(th.orn)body.push(lxhPara(lxhRun("\\u2014\\u2014\\u2014\\u2014\\u2014\\u2014   ",{sz:10,color:th.line})+lxhRun("\\u2726",{sz:13,color:th.accent})+lxhRun("   \\u2014\\u2014\\u2014\\u2014\\u2014\\u2014",{sz:10,color:th.line}),{center:1,before:6,after:18,line:1.2}));
    else body.push('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="'+th.line+'"/></w:pBdr><w:spacing w:before="120" w:after="360"/><w:ind w:left="1700" w:right="1700"/></w:pPr></w:p>');}""", "R2i cover")
# the frame of the app's door around the cover page (first page only)
edit("""+'<w:pgMar w:top="1195" w:right="1181" w:bottom="1094" w:left="1181" w:header="567" w:footer="567" w:gutter="0"/><w:titlePg/></w:sectPr></w:body></w:document>';""",
     """+'<w:pgMar w:top="1195" w:right="1181" w:bottom="1094" w:left="1181" w:header="567" w:footer="567" w:gutter="0"/>'
    +(!personal&&th.frame?'<w:pgBorders w:offsetFrom="page" w:display="firstPage">'+["top","left","bottom","right"].map(function(e){return '<w:'+e+' w:val="single" w:sz="4" w:space="28" w:color="'+th.frame+'"/>';}).join("")+'</w:pgBorders>':'')
    +'<w:titlePg/></w:sectPr></w:body></w:document>';""", "R2i frame")
edit("""    if(b.k==="p"){body.push(refs?lxhPara(lxhInline(b.t,{sz:10.5,color:"1D1D1F"}),{after:4,line:1.3,ind:[432,432]}):lxhPara(lxhInline(b.t,{sz:12,color:"1D1D1F"}),{after:10,line:1.5}));return;}
    if(b.k==="ul"){body.push(lxhPara(lxhRun("•\\t",{sz:12,color:cur.accent})+lxhInline(b.t,{sz:12,color:"1D1D1F"}),{after:5,line:1.35,ind:[432,288]}));return;}
    if(b.k==="ol"){body.push(lxhPara(lxhRun(b.n+".\\t",{sz:12,color:cur.accent})+lxhInline(b.t,{sz:12,color:"1D1D1F"}),{after:5,line:1.35,ind:[432,288]}));return;}
    if(b.k==="quote"){body.push(lxhPara(lxhInline(b.t,{i:1,sz:11.5,color:"454549"}),{after:10,line:1.4,ind:[567,0]}));return;}""",
     """    var INK=th.ink||"1D1D1F",INK2=th.ink2||"454549";
    if(b.k==="p"){body.push(refs?lxhPara(lxhInline(b.t,{sz:10.5,color:INK}),{after:4,line:1.3,ind:[432,432]}):lxhPara(lxhInline(b.t,{sz:12,color:INK}),{after:10,line:1.5}));return;}
    if(b.k==="ul"){body.push(lxhPara(lxhRun("•\\t",{sz:12,color:cur.accent})+lxhInline(b.t,{sz:12,color:INK}),{after:5,line:1.35,ind:[432,288]}));return;}
    if(b.k==="ol"){body.push(lxhPara(lxhRun(b.n+".\\t",{sz:12,color:cur.accent})+lxhInline(b.t,{sz:12,color:INK}),{after:5,line:1.35,ind:[432,288]}));return;}
    if(b.k==="quote"){body.push(lxhPara(lxhInline(b.t,{i:1,sz:11.5,color:INK2}),{after:10,line:1.4,ind:[567,0]}));return;}""", "R2i ink")
edit("""  var b=function(k,on){return '<w:'+k+(on?' w:val="single" w:sz="4" w:space="0" w:color="C8C8CC"/>':' w:val="nil"/>');};""",
     """  var b=function(k,on){return '<w:'+k+(on?' w:val="single" w:sz="'+(k==="insideH"?4:8)+'" w:space="0" w:color="'+(k==="insideH"?"D5D2CC":(th.rule||"C8C8CC"))+'"/>':' w:val="nil"/>');};""", "R2i table rules")
edit("""      +lxhPara(lxhInline(c,{sz:11,b:i===0||k===0,color:i===0?th.accent:"1D1D1F"}),{after:2,line:1.2})+'</w:tc>';});x+='</w:tr>';});""",
     """      +lxhPara(lxhInline(c,{sz:11,b:i===0||k===0,color:i===0?th.accent:(th.ink||"1D1D1F")}),{after:2,line:1.2})+'</w:tc>';});x+='</w:tr>';});""", "R2i table ink")
edit("""  if(note)body.push(lxhPara(lxhInline(note,{i:1,sz:10.5,color:"454549"}),{before:12,after:6,line:1.3}));""",
     """  if(note)body.push(lxhPara(lxhInline(note,{i:1,sz:10.5,color:th.ink2||"454549"}),{before:12,after:6,line:1.3}));""", "R2i note")

# ---- R115 (17 October 2026): every search vetted, with or without the scholarly indexes; Peer-reviewed only ----
edit('    if(!sch&&!(w.web&&w.research))return orig.apply(this,arguments);\n',
     '    /* R115: every search is vetted the same way, with or without the scholarly indexes */\n', "R115 vet every search")
edit('"🎓 Searching scholarly sources and the web…"',
     '(sch?"🎓 Searching scholarly sources and the web…":"🌐 Searching the web; each source is labelled by its kind…")', "R115 status")
edit('      wb.sort(schRank);var all=sc.concat(wb.slice(0,deep?4:3));',
     '      wb.sort(schRank);var all=(typeof schPeerOnly==="function"&&schPeerOnly())?sc.filter(schIsPeer):sc.concat(wb.slice(0,deep?4:3));\n'
     '      if(!all.length&&typeof schPeerOnly==="function"&&schPeerOnly())throw new Error("no journal article or scholarly book was found for this; switch Journal articles and scholarly books only off in Settings to allow preprints and web pages");',
     "R115 peer-reviewed only")
edit('Retracted work is left out, preprints are named as such, and each source shows what was checked.</div></div></div>',
     'Work that OpenAlex, Crossref or Europe PMC marks as retracted is left out (arXiv is not checked for withdrawals), preprints are named as such, and each source shows what was checked.</div></div></div>\n'
     '        <div class="sch-set"><label class="eswitch"><input type="checkbox" id="srchPeer"><span class="etrack"></span></label>\n'
     '          <div><b>Journal articles and scholarly books only</b><div class="small muted">Replies rest on journal articles, reviews and scholarly books alone: no preprints, no encyclopaedias, no web pages. Editorials and letters are left out when the index names them or the title begins with Editorial or Letter, so a few may still come through. Peer review is confirmed only for a journal listed in DOAJ; for other journals and for books it is not checked.</div></div></div>',
     "R115 peer-reviewed switch")

# ---- R119 (17 October 2026): the Inbox, Carpe Diem's 💭; its words on the Focus page, in the guide and on the button ----
edit('<h2 class="sec">Parked thoughts</h2></div>\n          <p class="small muted">Something popped into your head? Park it here and carry on. It waits until you are ready. The 💭 button at the side parks one from any page.</p>\n          <div class="fx-park-in"><input type="text" id="fxParkIn" placeholder="Park a thought, then press Enter" maxlength="500"></div>',
     '<h2 class="sec">💭 The Inbox</h2></div>\n          <p class="small muted">Something popped into your head? Catch it and carry on: Ctrl and the full stop anywhere, or the 💭 at the side. It waits here until you send it where it belongs.</p>\n          <div class="fx-park-in"><input type="text" id="fxParkIn" placeholder="Catch a thought, then press Enter" maxlength="2000"></div>',
     "R119 Focus card")
edit('<b>Park a thought.</b> 💭 at the side keeps a stray thought for later, from any page, so it does not pull you away from what you are doing.',
     '<b>Catch a thought.</b> Ctrl and the full stop, or the 💭 at the side, keeps a stray thought in the Inbox, from any page, so it does not pull you away from what you are doing. Sort it later: to a note, to Tabula, into steps, to the chat, to a reminder, or done.',
     "R119 guide tip")
edit('<div>The thought bubble parks a stray thought for later. It waits on the Focus page.</div>',
     '<div>The thought bubble catches a stray thought (Ctrl and the full stop do the same). It waits in the Inbox, on the Focus page.</div>',
     "R119 guide side tip")
edit('<button class="rail-btn" id="fabPark" title="Park a thought" aria-label="Park a thought">',
     '<button class="rail-btn" id="fabPark" title="Catch a thought" aria-label="Catch a thought">',
     "R119 side button")

# ---- R133 (18 October 2026): a conversation opened from elsewhere is the one the Chat page shows. Since R112 the Chat
#      page opens on the conversation it last showed (ccState().activeChat), so the pages that start a conversation of
#      their own tell it first, as R131 does: Decode a message and Draft a reply (their text had gone into whichever
#      conversation was open, under its title), a chat with one's own AI, and a blend carried on in the chat ----
edit('state.chats.push(c);state.activeChat=c.id;saveState();go("chat");try{renderChat();}catch(e){}\n  var ci=$("chatInput");',
     'state.chats.push(c);state.activeChat=c.id;try{ccState().activeChat=c.id;}catch(_){}saveState();go("chat");try{renderChat();}catch(e){}\n  var ci=$("chatInput");',
     "R133 Decode a message and Draft a reply open their own conversation")
edit('state.activeChat=c.id;aiChooseFor(ai,{quiet:true});go("chat");',
     'state.activeChat=c.id;try{ccState().activeChat=c.id;}catch(_){}aiChooseFor(ai,{quiet:true});go("chat");',
     "R133 a chat with one's own AI opens on it")
edit('state.activeChat=c.id;saveState();go("chat");try{renderChat();}catch(e){}}\n/* repaint only the card that changed',
     'state.activeChat=c.id;try{ccState().activeChat=c.id;}catch(_){}saveState();go("chat");try{renderChat();}catch(e){}}\n/* repaint only the card that changed',
     "R133 a blend carried on in the chat opens on it")

# ---- R132 (18 October 2026): room to grow. The owner's words: "I want for the local storage limits for all of my apps to
#      be expanded please." The desk said whether this view's small store (about 5 MB) took it, and modules/r132.js keeps
#      a desk that store refused in this device's larger store (IndexedDB); the store a page keeps, and the steps back
#      the code keeps, are allowed more room ----
edit('catch(e1){try{SNAPRING.forEach(function(k){localStorage.removeItem(k);});localStorage.setItem(KEY,raw);}catch(e2){ingStoreFull();}}}\n  else memStore[KEY]=raw;',
     'catch(e1){try{SNAPRING.forEach(function(k){localStorage.removeItem(k);});localStorage.setItem(KEY,raw);}catch(e2){lsOk=false;ingStoreFull();}}}\n  else memStore[KEY]=raw;\n'
     '  /* R132: a desk the small store refused (or a view with none) is kept in the larger store on this device */\n'
     '  try{if(window.__deskOverflow)window.__deskOverflow(raw,HAS_LS&&lsOk);}catch(e){}',
     "R132 the desk says whether the small store took it")
edit('  if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);}',
     '  var lsOk=true;\n  if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);}',
     "R132 the small store's answer")
edit('if(txt.length>16*1024*1024){if(!cur.said){cur.said=1;csPush("warn","Ingenium keeps up to 16 MB of what a page stores; this page has stored more, so its newest changes are kept only while it is open.");}return;}',
     'if(txt.length>480*1024*1024){if(!cur.said){cur.said=1;csPush("warn","Ingenium keeps up to 480 MB of what a page stores; this page has stored more, so its newest changes are kept only while it is open.");}return;}',
     "R132 a page's own store: 480 MB (6.3; it was 256 MB)")
edit('/* the steps back that are kept: a large app keeps fewer (each step is a whole copy of the file), about 150 MB a file */',
     '/* the steps back that are kept: a large app keeps fewer (each step is a whole copy of the file), about 600 MB a file (R132; it was 150 MB) */',
     "R132 steps back: the note")
edit('keep=Math.max(5,Math.min(80,Math.floor(150*1024*1024/size)));',
     'keep=Math.max(5,Math.min(200,Math.floor(600*1024*1024/size)));',
     "R132 steps back: 600 MB a file, 200 steps")
edit('if(pr.versions.length>200)pr.versions.splice(0,pr.versions.length-200);',
     'if(pr.versions.length>500)pr.versions.splice(0,pr.versions.length-500);',
     "R132 steps back: 500 in a project")

# ---- R131 (18 October 2026): the trainer can open with a text already given (modules/r131.js hands it the history the
#      owner brought in from Claude) ----
edit('var w={name:"My first model",text:"",size:"tiny",passes:8,fromModel:modelId||null},step=watch?3:(modelId?2:0),poll=null,cores=4,done=null,prevActive=null;',
     'var w={name:"My first model",text:"",size:"tiny",passes:8,fromModel:modelId||null},step=watch?3:(modelId?2:0),poll=null,cores=4,done=null,prevActive=null;\n'
     '  if(window.__trainPreset){var _tp=window.__trainPreset;window.__trainPreset=null;if(_tp.text)w.text=String(_tp.text);if(_tp.name)w.name=String(_tp.name).slice(0,60);if(!watch&&w.text)step=1;}',
     "R131 the trainer opens with a text already given")

# ---- R134: the version shows without a date (the owner's words, 19 October 2026: "I want you to remove the dates from the
#      apps, keep only the build number please"): "Version 5.9", with its build number when the page was stamped by a
#      build, and no longer "page of 19 October 2026" when it was not. The date stays in ING_PAGE_DATE, unshown. ----
edit('function ingVersionLine(){var n=ingBuildNo();return "Version "+ING_VERSION+(n?" · build "+n:" · page of "+ING_PAGE_DATE);}',
     'function ingVersionLine(){var n=ingBuildNo();return "Version "+ING_VERSION+(n?" · build "+n:"");}', "R134 the version line names no date")
# 6.7.3 (the owner's words, 25 October 2026: "there are two \"Take the tour\" buttons on the Guide page, please remove the
#        redundant one"): the key the 3.12 page put under the Guide's heading goes; the guided tour's own card keeps its key
edit('(function tourWire(){var g=$("page-guide");if(g&&!$("tourGo")){var b=el("button","btn primary","Take the tour");b.id="tourGo";b.type="button";b.onclick=function(){tourStart(0);};\n'
     '    var h=g.querySelector(".lede")||g.querySelector("h1,h2");if(h)h.after(b);else g.prepend(b);}})();\n', '',
     "6.7.3 one Take the tour key on the Guide page (the guided tour card's own)")
# 6.8: since 6.7 the houses are in a room of their own (Ingenium's models), not above the list of models
edit('No models yet. Add one below, or install one of the houses above, to get started.',
     'No models yet. Add one below, or install one from Ingenium\'s models, to get started.', "6.8 Your models: where the houses are now")

# ---- 6.1 (20 October 2026): no watermarks. The owner's words: "I don't want any watermarks on its documents or hidden in
#      its texts." Lector's notes and analysis no longer close with a line naming the model, Ingenium and the date; a Word file
#      no longer names Ingenium as its author or as the program that made it; a PDF no longer names Ingenium as its producer
#      and creator. The author of a Word file is the owner's name where Lector knows it, and otherwise left empty. ----
edit('var md="# "+title+"\\n\\n"+pieces.join("\\n\\n")+"\\n\\n---\\n*Drafted by "+lxModelName(run)+" in Ingenium\'s Lector on "+lxDate()+(opts.all?", from its readings of your apps":", from a full reading of "+run.name)+". The measures are exact; the rest is a draft: check every statement before you use it.*";',
     'var md="# "+title+"\\n\\n"+pieces.join("\\n\\n");', "6.1 no closing line on the analysis")
edit('<dc:creator>Ingenium</dc:creator>', '<dc:creator></dc:creator>', "6.1 a Word file names no author it was not given", 3)
edit('lxX(author||"Ingenium")', 'lxX(author||"")', "6.1 Lector's Word file: the owner as author, or none")
edit('<Application>Ingenium</Application>', '', "6.1 a Word file names no program", 3)
edit('<Application>Ingenium Lector</Application>', '', "6.1 Lector's Word file names no program")
edit('" /Producer (Ingenium) /Creator (Ingenium) >>"', '" >>"', "6.1 a PDF names no producer")

# ---- R161 (Ingenium 6.2, 23 October 2026): a quicker start on a computer (desktop/app_quick_62.py, modules/r161.js). A block
#      carried for later may arrive empty, naming where it is (data-defer); it is fetched from the app, once, before it is
#      read. Defined here, ahead of everything that reads one: the page's own engine and the kit store wait for theirs. ----
edit('function ingSlot(id){var e=document.getElementById(id);return (e&&e.textContent.trim().length>100)?e:null;}',
     'var ING_FILL={};\nfunction ingParsed(){return document.readyState!=="loading"?Promise.resolve():new Promise(function(r){document.addEventListener("DOMContentLoaded",function(){r();},{once:true});});}\n'
     # 6.8.1: or it waits at the end of the page itself (tail.py), read whole once the browser has passed it
     'function ingTake(id){var e=document.getElementById(id);if(!e)return null;var d=e.getAttribute("data-defer");if(!d)return e;if(d.charAt(0)!=="#")return null;\n'
     '  var t=document.getElementById(d.slice(1));if(!t||(document.readyState==="loading"&&!t.nextSibling))return null;\n'
     '  e.textContent=t.textContent;t.parentNode.removeChild(t);e.removeAttribute("data-defer");e.removeAttribute("data-defer-bytes");return e;}\n'
     'function ingFill(id){var e=document.getElementById(id);if(!e||!e.getAttribute("data-defer"))return Promise.resolve(e);if(ING_FILL[id])return ING_FILL[id];var src=e.getAttribute("data-defer");\n'
     '  ING_FILL[id]=(src.charAt(0)==="#"?ingParsed().then(function(){if(!ingTake(id))throw new Error("Ingenium could not find its "+id);return null;})\n'
     # 8.34: or it is kept in a file beside the page (carried.py: carried-<id>.txt, or its parts, named one after another), fetched,
     # or read the older way where a fetch is refused (a page a web view opened as a file)
     '    :Promise.all(src.split(/\\s+/).map(function(u){return ingGet(u,id);})).then(function(a){return ingSideOk(e,a.join(""),id);}))\n'
     '    .then(function(t){if(t!==null)e.textContent=t;e.removeAttribute("data-defer");e.removeAttribute("data-defer-bytes");return e;},function(err){delete ING_FILL[id];throw err;});return ING_FILL[id];}\n'
     'function ingGet(u,id){return fetch(u,{cache:"no-store"}).then(function(r){if(!r.ok)throw new Error("Ingenium could not fetch its "+id+" (HTTP "+r.status+")");return r.text();},\n'
     '  function(err){return new Promise(function(res,rej){var no=new Error("Ingenium could not read its "+id+(location.protocol==="file:"?": a page opened as a lone file cannot read the files kept beside it; open it from the Ingenium app":" ("+(err&&err.message||err)+")"));\n'
     '    try{var x=new XMLHttpRequest();x.open("GET",u,true);x.onload=function(){if((x.status===200||x.status===0)&&x.responseText)res(x.responseText);else rej(no);};x.onerror=function(){rej(no);};x.send();}catch(e){rej(no);}});});}\n'
     # 8.34: a text kept beside the page is used only when it is the one the page names, its length and its SHA-256 (carried.py), so the
     # page's own signature covers every file beside it; the same check whole() makes in Python before an app's build carries it
     'function ingSideOk(e,t,id){var want=e.getAttribute("data-side-sha256"),n=+e.getAttribute("data-defer-bytes")||0;if(!want)return t;\n'
     '  if(n&&t.length!==n)throw new Error("Ingenium did not use its "+id+": the file beside the page is not whole (its length differs)");\n'
     '  var u=new TextEncoder().encode(t),h=typeof libSha==="function"?libSha(u):(window.crypto&&crypto.subtle?crypto.subtle.digest("SHA-256",u).then(function(b){var x=new Uint8Array(b),s="";for(var i=0;i<x.length;i++)s+=(x[i]<16?"0":"")+x[i].toString(16);return s;})\n'
     '    :Promise.reject(new Error("Ingenium could not check its "+id+": this browser takes no fingerprints")));\n'
     '  return Promise.resolve(h).then(function(s){if(String(s).toLowerCase()!==want.toLowerCase())throw new Error("Ingenium did not use its "+id+": the file beside the page is not the one this page names (its fingerprint differs)");return t;});}\n'
     'function ingFillAll(){return Promise.all([].slice.call(document.querySelectorAll("script[data-defer]")).map(function(e){return ingFill(e.id);}));}\n'
     'function ingDeferredLeft(){return document.querySelectorAll("script[data-defer]").length;}\n'
     'function ingSlot(id){var e=document.getElementById(id);return (e&&(e.getAttribute("data-defer")||e.textContent.trim().length>100))?e:null;}',
     "R161 a block carried for later, fetched before it is read")
# 6.8.1: a copy of the page saved with its engine leaves out the engine's old blocks wherever they are, at the end too (tail.py)
edit('html=html.replace(/<script id="ingenium-engine-(?:js|wasm|compat-worker|compat-wasm)"[\\s\\S]*?<\\/script>/gi,"");',
     'html=html.replace(/<script id="(?:ing-tail:)?ingenium-engine-(?:js|wasm|compat-worker|compat-wasm)"[\\s\\S]*?<\\/script>/gi,"");', "6.8.1 the engine's old blocks, at the end too")
edit('function ingSlotBlob(e,type){\n', 'function ingSlotBlob(e,type){\n  if(e&&e.getAttribute("data-defer"))return ingFill(e.id).then(function(){return ingSlotBlob(e,type);});\n', "R161 the page's own engine waits for its blocks")
edit('  var s=document.getElementById("ingenium-kit-bundle");\n',
     '  var s=document.getElementById("ingenium-kit-bundle");\n  if(s&&s.getAttribute("data-defer"))return ingFill("ingenium-kit-bundle").then(function(){return kitStore();});\n', "R161 the kit store waits for its block")

# ---- R159 (Ingenium 6.2, 23 October 2026): a long memory (modules/r159.js has the rest). A connected model is given its own
#      window, and Ollama is told how much to keep; a conversation keeps every message its memory holds (it kept 16 to 24);
#      a model's own settings reach as far as its engine goes. ----
edit('if(chatSource()==="cloud"&&state.cloud&&state.cloud.on)ctx=Math.max(ctx,100000);',
     'if(chatSource()==="cloud"&&state.cloud&&state.cloud.on)ctx=Math.max(ctx,typeof ingCloudWindow==="function"?ingCloudWindow():100000);', "R159 a connected model's own window")
edit('if(all.length-st>24)st=all.length-16;',
     'var cap=Math.max(24,Math.floor(budget/1200));if(all.length-st>cap)st=all.length-Math.max(16,Math.floor(cap*0.66));', "R159 a conversation keeps what its memory holds")
edit('options:{num_predict:withThink?replyTokens():maxTok}};',
     'options:{num_predict:withThink?replyTokens():maxTok,num_ctx:typeof ingCloudWindow==="function"?ingCloudWindow():32768}};', "R159 Ollama is told how much to keep")
edit('id="emCtx" min="1024" max="32768" step="1024"', 'id="emCtx" min="1024" max="\'+(typeof ingCtxMax==="function"?ingCtxMax(m):32768)+\'" step="1024"', "R159 a model's own memory reaches as far as its engine")
edit('id="emTokens" min="128" max="4096" step="128"', 'id="emTokens" min="128" max="\'+(typeof ingReplyMax==="function"?ingReplyMax(m):4096)+\'" step="128"', "R159 a model's longest reply reaches as far as it goes")

# ---- R158 (Ingenium 6.2, 23 October 2026): room to grow. The store of large texts (R81) kept every text it was given in
#      memory for the whole session: an app of 100 MB and each changed copy of it. It now keeps in memory only the most
#      recently used large texts (300 million characters on a computer, 100 million on a tablet or a phone), and lets go
#      only of one already written to the device's store and not read by the open conversation; it is read back from
#      the store when it is wanted (modules/r158.js has the rest). ----
edit('var IngBig=(function(){var mem={},dbp=null;',
     'var IngBig=(function(){var mem={},dbp=null,saved={},used={},BIGM=4194304,KEEP=((typeof navigator!=="undefined"&&navigator.deviceMemory&&navigator.deviceMemory<=4)||/Android|iPhone|iPad|Silk|Kindle/i.test((typeof navigator!=="undefined"&&navigator.userAgent)||""))?1e8:3e8;',
     "R158 the large store: what is written, and when each was last used")
edit('function put(id,text){text=String(text==null?"":text);mem[id]=text;',
     'function put(id,text){text=String(text==null?"":text);mem[id]=text;used[id]=Date.now();delete saved[id];', "R158 a text put is new")
edit('var p1=tx("readwrite",function(s){return s.put(text,id);}).catch(function(){});',
     'var p1=tx("readwrite",function(s){return s.put(text,id);}).then(function(){if(mem[id]===text){saved[id]=1;trim();}}).catch(function(){});', "R158 a text written may leave memory")
edit('function get(id){return id&&has(id)?mem[id]:null;}', 'function get(id){if(id&&has(id)){used[id]=Date.now();return mem[id];}return null;}', "R158 a text read is recent")
edit('function load(id){if(!id)return Promise.resolve(null);if(has(id))return Promise.resolve(mem[id]);',
     'function load(id){if(!id)return Promise.resolve(null);if(has(id)){used[id]=Date.now();return Promise.resolve(mem[id]);}', "R158 a text loaded is recent")
edit('if(typeof t==="string"){mem[id]=t;return t;}', 'if(typeof t==="string"){mem[id]=t;saved[id]=1;used[id]=Date.now();trim();return t;}', "R158 a text read back is written already")
edit('function del(id){if(!id)return;delete mem[id];', 'function del(id){if(!id)return;delete mem[id];delete saved[id];delete used[id];', "R158 a text let go")
edit('  function newId(){return "big_"',
     '  /* the large texts beyond the bound leave memory, the least recently used first; never the newest, one not yet written, or\n'
     '     one the open conversation or the message being written reads */\n'
     '  function trim(){var big=[],tot=0;for(var k in mem){if(has(k)&&mem[k].length>=BIGM){big.push(k);tot+=mem[k].length;}}if(tot<=KEEP)return;\n'
     '    var pin={};try{curMsgs().forEach(function(x){if(x.attachRef)pin[x.attachRef]=1;});}catch(e){}try{(stagedFiles||[]).forEach(function(f){if(f.ref)pin[f.ref]=1;});}catch(e){}\n'
     '    big.sort(function(a,b){return (used[a]||0)-(used[b]||0);});\n'
     '    for(var i=0;i<big.length-1&&tot>KEEP;i++){var id=big[i];if(!saved[id]||pin[id])continue;tot-=mem[id].length;delete mem[id];}}\n'
     '  function newId(){return "big_"', "R158 the large texts beyond the bound leave memory")
edit('  return {put:put,get:get,load:load,del:del,newId:newId,gc:gc};})();',
     '  return {put:put,get:get,load:load,del:del,newId:newId,gc:gc,held:function(){var n=0,c=0;for(var k in mem)if(has(k)){n+=mem[k].length;c++;}return {chars:n,texts:c,keep:KEEP};}};})();', "R158 how much the store holds in memory")

# ---- R160 (Ingenium 6.2, 23 October 2026): chats carried over from other assistants (modules/r160.js has the rest). The
#      large store can keep a text without holding it in memory (thousands of imported conversations wait there until
#      they are opened), and the list of conversations shows a conversation carried over, and finds it by its first
#      words, before it is opened. ----
edit('  function newId(){return "big_"',
     '  function cold(id,text){text=String(text==null?"":text);delete mem[id];return tx("readwrite",function(s){return s.put(text,id);}).then(function(){return id;});}\n  function newId(){return "big_"',
     "R160 a text kept without holding it in memory")
edit('return {put:put,get:get,load:load,del:del,newId:newId,gc:gc,held:', 'return {put:put,cold:cold,get:get,load:load,del:del,newId:newId,gc:gc,held:', "R160 the store's cold keeping, offered")
edit('if(!q)return (c.messages||[]).length||c.id===state.activeChat;', 'if(!q)return (c.messages||[]).length||c.imported||c.id===state.activeChat;', "R160 a conversation carried over is listed")
edit('if(chatTitle(c).toLowerCase().indexOf(q)>=0)return true;',
     'if(chatTitle(c).toLowerCase().indexOf(q)>=0)return true;if(c.imported&&String((c.imported.preview||"")+" "+(c.imported.from||"")).toLowerCase().indexOf(q)>=0)return true;', "R160 a conversation carried over is found by its first words")

# ---- R157 (Ingenium 6.2, 22 October 2026): Ingenium's eyes. A picture Ingenium has looked at (modules/r157.js) goes on
#      to a model that reads text only, with what Ingenium saw written before the message; that description stays with
#      the message after a reload, when the picture itself is no longer kept. ----
edit('if(rec.cid&&chatImages[rec.cid]&&!canSee){', 'if(rec.cid&&chatImages[rec.cid]&&!canSee&&!rec.seen){', "R157 a picture Ingenium looked at goes on to the model")
edit('return !x.preview&&!x.live&&(x.text||x.attach||x.attachRef||(x.cid&&chatImages[x.cid]));',
     'return !x.preview&&!x.live&&(x.text||x.attach||x.attachRef||(x.cid&&(chatImages[x.cid]||x.seen)));', "R157 a message whose picture Ingenium saw stays in the history")
edit('    var ci=x.cid&&chatImages[x.cid];\n    if(role==="user"&&ci&&canSee)return',
     '    var ci=x.cid&&chatImages[x.cid];\n    if(role==="user"&&x.seen&&!(ci&&canSee)&&window.IngEyes)body=IngEyes.note(x)+(body?"\\n\\n"+body:"");\n    if(role==="user"&&ci&&canSee)return',
     "R157 what Ingenium saw, before the message, for a model that reads text only")
# the picture as it was chosen is kept beside the smaller copy the chat makes, for this session only, so Ingenium reads a
# screenshot's words at their own size and a photo's camera notes (the smaller copy keeps neither)
edit('stagedImage={name:f.name,dataUrl:url,buf:buf};', 'stagedImage={name:f.name,dataUrl:url,buf:buf,file:f};', "R157 the picture as chosen, kept")
edit('chatImages[rec.cid]={name:img.name,dataUrl:img.dataUrl,buf:img.buf};', 'chatImages[rec.cid]={name:img.name,dataUrl:img.dataUrl,buf:img.buf,file:img.file||null};', "R157 the picture as chosen, with the message")

# ---- R151 (Ingenium 6.1, 20 October 2026): the loading page and the Refresh key. The owner's words: "I want a refresh button
#      added to Ingenium and the Forge, that refreshed the app if it glitches or freezes. I also want a loading page added to
#      the apps that informs the user that the page is still being painted instead of letting a user think that the app has
#      crashed or is lagging and glitching." The loading page (boot/splash.html) is the first thing in the body, so it is
#      painted before the rest is read; its seal is the page's large icon made small here. The key's own work (saving first,
#      asking when a reply is still being written, the keys F5 and Ctrl+R or Command+R) is in modules/r151.js; its press
#      reloads the page even when that module never ran. ----
import io as _io, base64 as _b64s
def _small_seal(uri, px=208):
    try:
        from PIL import Image as _Im
        _im = _Im.open(_io.BytesIO(_b64s.b64decode(uri.split(",", 1)[1]))).convert("RGBA").resize((px, px), _Im.LANCZOS)
        _bo = _io.BytesIO(); _im.save(_bo, "PNG", optimize=True)
        return "data:image/png;base64," + _b64s.b64encode(_bo.getvalue()).decode("ascii")
    except ImportError:  # no Pillow on this machine: the large icon itself, only heavier
        return uri
_PI0 = json.load(open(os.path.join(HERE, "..", "icon", "new", "out", "page_icons.json")))
_splash = open(os.path.join(HERE, "boot", "splash.html"), encoding="utf-8").read().strip("\n")
_splash = _splash.replace("ING_BOOT_SEAL_DAY", _small_seal(_PI0["big"]["day"])).replace("ING_BOOT_SEAL_NIGHT", _small_seal(_PI0["big"]["night"]))
edit('<body data-theme="day" data-motion="full">\n',
     '<body data-theme="day" data-motion="full">\n' + _splash + '\n', "R151 the loading page, first in the body")
# 21 October 2026, the owner's words: "Put the refresh the app button inside of the display panel, that keeps things neater."
# and "The refresh the app button is too big and bulky, it does not need to be that wide, match the look of the other
# buttons on the panel please." It is the Display panel's first row (App, Refresh), a key like the panel's others, in
# words with its arrow; its press reloads the page even when modules/r151.js never ran.
edit('<div id="displayPanel" hidden>\n  <div class="sch-head"><span class="sch-title">Display</span><button class="cl-chev" id="dpClose" title="Close" aria-label="Close the display panel">×</button></div>\n',
     '<div id="displayPanel" hidden>\n  <div class="sch-head"><span class="sch-title">Display</span><button class="cl-chev" id="dpClose" title="Close" aria-label="Close the display panel">×</button></div>\n'
     '  <div class="dp-sec">App</div>\n'
     '  <div class="dp-row dp-refresh"><div class="dp-label">Refresh</div>\n'
     '    <div class="seg"><button type="button" class="seg-btn" id="refreshBtn" title="Refresh the app: start Ingenium again if it glitches or stops answering. Your work is saved first." onclick="(window.ingRefresh||function(){location.reload();})()"><svg class="kico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 12a7.5 7.5 0 1 1-2.2-5.3"/><path d="M19.6 4.2v4.6H15"/></svg>Refresh the app</button></div>\n'
     '    <div class="dp-note">If the app glitches or stops answering. Your work is saved first.</div></div>\n',
     "R151 the Refresh key, first in the Display panel")

# ---- 6.2 (security, modules/r163.js): a page opened in a window of its own runs in a sandboxed frame there, never as Ingenium.
#      It was opened from a blob: address, which belongs to Ingenium's origin, so its code could read what Ingenium keeps ----
edit('$("csOpen").onclick=function(){if(!csCur)return;try{var u=URL.createObjectURL(new Blob([csCur.html],{type:"text/html"}));window.open(u,"_blank");setTimeout(function(){URL.revokeObjectURL(u);},60000);}catch(e){}};',
     '$("csOpen").onclick=function(){if(!csCur)return;ingOpenApart(csCur.html,csCur.name||csCur.docTitle||"App");};', "6.2 the stage's own window keeps to itself")
edit('if($("cpOpen"))$("cpOpen").onclick=function(){if(!window._chatPreviewHtml)return;\n  try{var u=URL.createObjectURL(new Blob([window._chatPreviewHtml],{type:"text/html"}));\n  window.open(u,"_blank");setTimeout(function(){URL.revokeObjectURL(u);},8000);}catch(e){}};',
     'if($("cpOpen"))$("cpOpen").onclick=function(){if(!window._chatPreviewHtml)return;ingOpenApart(window._chatPreviewHtml,"Preview");};', "6.2 the chat preview's own window keeps to itself")
edit('$("openPreview").onclick=function(){try{var u=URL.createObjectURL(new Blob([$("codeEditor").value||""],{type:"text/html"}));\n  window.open(u,"_blank");setTimeout(function(){URL.revokeObjectURL(u);},8000);}catch(e){}};',
     '$("openPreview").onclick=function(){ingOpenApart($("codeEditor").value||"","Build");};', "6.2 Build's own window keeps to itself")

# ---- 6.3 (modules/r165.js, room for more): the stage's Edit in Build hands the page to Build's own opener, which takes a page
#      of any size (part by part past 2.5 MB, R138); it refused anything over 3 MB, from before Build could. And the builder of a
#      personal AI says its own limits as they are now ----
edit('if(h.length>3*1024*1024){ingToast("This page is "+fmtBytes(h.length)+", too large for the Build editor to stay quick. Download it or open it in its own window instead.");return;}\n    go("build");$("codeEditor").value=h;try{runBuild();}catch(e){}});',
     'if(window.IngBuild){IngBuild.open({name:(csCur.name||"page.html"),text:h});return;}\n    go("build");$("codeEditor").value=h;try{runBuild();}catch(e){}});', "6.3 the stage's Edit in Build takes a page of any size")
edit('note("Twelve examples is the most it keeps; remove one first.");', 'note(AI_MAX_EXAMPLES+" examples is the most it keeps; remove one first.");', "6.3 a personal AI's examples: its limit said as it is", 2)
edit('bad.push(f.name+" (six files at most)")', 'bad.push(f.name+" ("+AI_MAX_FILES+" files at most)")', "6.3 a personal AI's files: its limit said as it is")

# ---- 6.3 (modules/r165.js): what is kept of words written is ten times as much, as the boxes now hold ----
edit('it.text=v.slice(0,400);saveState();', 'it.text=v.slice(0,4000);saveState();', "6.3 a remembered item keeps 4,000 characters")
edit('text:text.slice(0,400),at:Date.now(),how:how||"you"};L.unshift(it);\n  if(L.length>200)L.length=200;',
     'text:text.slice(0,4000),at:Date.now(),how:how||"you"};L.unshift(it);\n  if(L.length>2000)L.length=2000;', "6.3 a remembered item added keeps 4,000 characters, and 2,000 are kept")
edit('state.parked.unshift({id:uid(),t:t.slice(0,500),at:Date.now()});if(state.parked.length>200)state.parked.length=200;',
     'state.parked.unshift({id:uid(),t:t.slice(0,5000),at:Date.now()});if(state.parked.length>2000)state.parked.length=2000;', "6.3 a parked thought keeps 5,000 characters, and 2,000 are kept")

# ---- 6.3: the name GitHub only where the owner connects to it (the owner's words, 23 October 2026: "I want you to remove the name
#      "GitHub" from the app except for the sections that directly prompts users to connect to GitHub or the tour section that talks
#      about connecting to GitHub, other than that, I want everything reworded to fit Ingenium and its own identity"): Add from
#      GitHub, its sign-in, the guide to uploading a kit and the tour's card about it keep the name; the rest says it in Ingenium's
#      words ----
edit('The installer or the app from GitHub carries it.',
     'The installed app carries it.', "6.3 words: The installer or the app from GitHub car")
edit('any web host that serves https (for example GitHub Pages),',
     'any web host that serves https,', "6.3 words: any web host that serves https (for exam")
edit('The Android project, built and tested on GitHub.',
     'The Android project, built and tested online.', "6.3 words: The Android project, built and tested on")
edit('The iPhone project, built and tested on GitHub.',
     'The iPhone project, built and tested online.', "6.3 words: The iPhone project, built and tested on ")
edit('The Mac app for Intel Macs, built and tested on GitHub (or on the Mac',
     'The Mac app for Intel Macs, built and tested online (or on the Mac', "6.3 words: The Mac app for Intel Macs, built and te")
edit('larger ones fit. Built and tested on GitHub.',
     'larger ones fit. Built and tested online.', "6.3 words: larger ones fit. Built and tested on Git")
edit('The Windows program, built and tested on GitHub (or on the PC',
     'The Windows program, built and tested online (or on the PC', "6.3 words: The Windows program, built and tested on")
edit('a connection, web search, research or GitHub.</p>',
     'a connection, web search, research, or a copy of an app sent online.</p>', "6.3 words: a connection, web search, research or Gi")
edit('Upload a kit to a private GitHub repository and GitHub builds the app and tests it.',
     'Upload a kit to a private GitHub repository, and the app is built and tested there.', "6.3 words: the guide to uploading a kit names GitHub once")
edit('every step. GitHub builds the Fire tablet, iPhone and iPad apps from their kits;',
     'every step. The Fire tablet, iPhone and iPad apps are built online from their kits;', "6.3 words: every step. GitHub builds the Fire table")

# ---- 6.2: the install kit names the Windows repository by its real name ----
edit('windows:"DevGroup2313/Ingenium-Windows"}', 'windows:"DevGroup2313/Ingenium-HPWindows"}', "6.2 the Windows repository's name")

# ---- 6.5 (24 October 2026): Train a small model from zero, in four sizes. The owner's words (23 October 2026): "I want Ingenium
#      to be able to create and train frontier level models inside of the app." A computer at home cannot train a frontier
#      model (those take weeks on thousands of specialised computers), and the card says so; what it can do grows: beside Tiny
#      (1.3 million numbers) and Small (6 million), Medium (16 million) and Large (41 million), for a strong computer and much
#      more text, each saying how much text it wants. The trainer now trains every weight (desktop/app_train_65.py: llama.cpp
#      left the K and V projections untrained when its batch was smaller than the context), which takes about half as long
#      again; the estimate is cautious, about half as long again as the times measured for each size (source/rig/train_sizes.txt).
#      6.7: the paces and the words now follow those measurements; what was not measured is said to be so ----
edit('function trainEstimate(chars,size,passes,cores){var perPass=18*(chars/144000)*(3/Math.max(1,(cores||4)-1))*(size==="small"?3.4:1);return Math.max(10,Math.round(perPass*passes+3));}',
     'var TRAIN_PACE={tiny:1,small:2.5,medium:6,large:14.5},TRAIN_BASE_PACE=0.5;'
     'function trainEstimate(chars,size,passes,cores){var pace=/^base:/.test(String(size))?TRAIN_BASE_PACE*(+String(size).slice(5)||135000000)/1328256:(TRAIN_PACE[size]||1);'
     'var perPass=26*(chars/144000)*(3/Math.max(1,(cores||4)-1))*pace;return Math.max(10,Math.round(perPass*passes+3));}',
     "6.5 the trainer's estimate for each size")
edit('[["tiny","Tiny","About 1.3 million numbers: the fastest"],["small","Small","About 6 million numbers: learns more, about three and a half times slower"]]',
     '[["tiny","Tiny","About 1.3 million numbers: the fastest. A few pages of text are enough."],'
     '["small","Small","About 6 million numbers: learns more from 50,000 characters or more; about 2.5 times slower than Tiny."],'
     '["medium","Medium","About 16 million numbers: meant for much more text than Small, perhaps 500,000 characters or more (not yet measured), and a strong computer; about 5 to 7 times slower than Tiny."],'
     '["large","Large","About 41 million numbers: meant for still more text, perhaps 2 million characters or more (not yet measured), on a strong computer; about 14 to 15 times slower than Tiny, often hours."]]',
     "6.5 four sizes")
edit('sg.appendChild(seg);b.appendChild(sg);}',
     'sg.appendChild(seg);b.appendChild(sg);'
     'var SZ={tiny:["About 1.3 million numbers",2000],small:["About 6 million numbers",50000],medium:["About 16 million numbers",500000],large:["About 41 million numbers",2000000]}[w.size]||["",0];'
     'var nl=w.text.length,hint=el("div","small muted tr-size");'
     'hint.textContent=SZ[0]+". "+(nl&&nl<SZ[1]?"It is meant for about "+SZ[1].toLocaleString()+" characters or more; you have "+nl.toLocaleString()+"."+(w.size==="medium"||w.size==="large"?" On 150,000 characters, Small learned as much as Medium and Large in three passes, and sooner. A larger size is worth trying with much more text.":""):"It is meant for about "+SZ[1].toLocaleString()+" characters or more.");'
     'b.appendChild(hint);}',
     "6.5 what each size wants")
edit("The tiny model here has about 1.3 million of them; the models in Ingenium\\'s lineup have from about one billion to twelve billion.</li>",
     "The tiny model here has about 1.3 million of them and the large one about 41 million; the models in Ingenium\\'s lineup have from about 350 million to about 30 billion. In the largest, only about 3 billion of them work on each word.</li>",
     "6.5 the lesson names the large size")

# ---- 6.6 (24 October 2026): a model you have, trained further on your own text (desktop/app_studio_65.py has the trainer's
#      side). The size step asks where to start: a new model (random numbers, as before) or one of the person's models that
#      llama.cpp's trainer can take (Llama-shaped, in 32, 16 or 8 bits), each with the memory its training needs; one it
#      cannot take says why. A model started from one already trained starts from what it knew (one pass was enough in the one
#      model measured, source/rig/train_sizes.txt part 4),
#      and the chart's line for guessing at random belongs to a model trained from zero only ----
edit('var w={name:"My first model",text:"",size:"tiny",passes:8,fromModel:modelId||null}',
     'var w={name:"My first model",text:"",size:"tiny",passes:8,fromModel:modelId||null,base:"",bases:null}', "6.6 the wizard remembers where it starts")
edit('Promise.resolve(a.train_available()).then(function(av){cores=(av&&av.cores)||4;});',
     'Promise.resolve(a.train_available()).then(function(av){cores=(av&&av.cores)||4;});'
     'Promise.resolve(typeof a.train_bases==="function"?a.train_bases():null).then(function(r){w.bases=r&&r.models?r.models:[];if(step===2)paint();},function(){w.bases=[];if(step===2)paint();});',
     "6.6 the models it could start from")
edit('      else{var sg=el("div","field");sg.appendChild(el("span",null,"Size"));var seg=el("div","seg");',
     '      else{var fr=el("div","field");fr.appendChild(el("span",null,"Start from"));var fseg=el("div","seg");'
     '[["zero","A new model","It starts as random numbers and learns only from your text"],["model","A model you have","It starts from what it already knows and learns your text\'s way of writing"]].forEach(function(o){'
     'var bt=el("button","seg-btn"+((w.base?"model":"zero")===o[0]?" active":""),o[1]);bt.type="button";bt.title=o[2];'
     'bt.onclick=function(){if(o[0]==="zero"){if(w.base){w.base="";w.passes=8;}}else if(!w.base){var c=(w.bases||[]).filter(function(m){return m.trainable&&m.fits;})[0];w.base=c?c.id:"none";w.passes=1;}paint();};fseg.appendChild(bt);});'
     'fr.appendChild(fseg);b.appendChild(fr);}\n'
     '      if(!w.fromModel&&w.base){var bl=w.bases,okm=(bl||[]).filter(function(m){return m.trainable;}),bf=el("div","field");bf.appendChild(el("span",null,"The model"));'
     'if(bl===null)bf.appendChild(el("div","small muted","Reading your models…"));'
     'else if(!okm.length){w.base="none";bf.appendChild(el("div","small tr-none","None of your models can be trained here yet. A small open model in 16-bit or 8-bit form can, such as SmolLM2 135M Instruct (271 MB) or SmolLM2 360M Instruct (726 MB), made by Hugging Face\'s own team (Apache 2.0): add one from More models on the Models page (its quality For training), then come back."));}'
     'else{var bsel=el("select","tr-base");bsel.setAttribute("aria-label","The model to start from");okm.forEach(function(m){var o=el("option",null,m.name+" · "+Math.round((m.params||0)/1e6)+" million numbers · needs about "+m.needGB+" GB"+(m.fits?"":" (more than this computer has)"));o.value=m.id;o.disabled=!m.fits;bsel.appendChild(o);});'
     'if(!okm.some(function(m){return m.id===w.base&&m.fits;}))w.base=(okm.filter(function(m){return m.fits;})[0]||{}).id||"none";bsel.value=w.base;bsel.onchange=function(){w.base=bsel.value;paint();};bf.appendChild(bsel);}'
     'b.appendChild(bf);var nok=(bl||[]).filter(function(m){return !m.trainable;});if(nok.length)b.appendChild(el("div","small muted tr-why",nok.length+" of your models cannot be trained here. "+nok[0].name+": "+nok[0].why));'
     'b.appendChild(el("div","small muted tr-size","It learns your text\'s way of writing and should keep most of what it knew. A pass reads each part twice. In Ingenium\'s own test, one pass was enough: SmolLM2 135M, trained on part of a novel, read the rest of the novel better and still answered in chat. More passes have not been measured, and training too hard can make a model forget what it knew."));}\n'
     '      else if(!w.fromModel){var sg=el("div","field");sg.appendChild(el("span",null,"Size"));var seg=el("div","seg");',
     "6.6 start from a new model or one you have")
edit('var pl=el("label","field");pl.appendChild(el("span",null,"Passes: "+w.passes));var rg=el("input");rg.type="range";rg.min=2;rg.max=30;rg.value=w.passes;',
     'var pl=el("label","field");pl.appendChild(el("span",null,"Passes: "+w.passes));var rg=el("input");rg.type="range";rg.min=w.base?1:2;rg.max=w.base?5:30;rg.value=w.passes;',
     "6.6 fewer passes for a model you have")
edit('var est=trainEstimate(w.text.length||10000,w.size,w.passes,cores);',
     'var est=trainEstimate(w.text.length||10000,w.base&&!w.fromModel?"base:"+((((w.bases||[]).filter(function(m){return m.id===w.base;})[0])||{}).params||135000000):w.size,w.passes,cores);',
     "6.6 the estimate for a model you have")
edit('a.train_start({name:w.name,text:w.text,size:w.size,passes:w.passes,from_model:w.fromModel||""})',
     '(w.base==="none"&&!w.fromModel?{ok:false,error:"Choose a model to start from first, or start from a new model."}:a.train_start({name:w.name,text:w.text,size:w.size,passes:w.passes,from_model:w.fromModel||"",base:w.fromModel?"":(w.base||"")}))',
     "6.6 the trainer is told where to start")
edit('(w.fromModel?"Train further":"Train a small model from zero")',
     '(w.fromModel?"Train further":w.base?"Train a model you have on your text":"Train a small model from zero")', "6.6 the wizard's title")
edit('var ph={preparing:"Preparing",vocabulary:"Learning a vocabulary of 2,048 pieces from your text",model:"Making the new model with random numbers",training:"Training"}[st.phase]||"";',
     'var ph={preparing:"Preparing",vocabulary:"Learning a vocabulary of 2,048 pieces from your text",model:"Making the new model with random numbers",widening:"Widening the model to 32-bit numbers, which the trainer needs",training:"Training"}[st.phase]||"";',
     "6.6 the widening step, named")
edit('Guessing at random among 2,048 pieces gives about 7.6 (the dotted line).',
     'For a model trained from zero, guessing at random among 2,048 pieces gives about 7.6 (the dotted line).', "6.6 the random line belongs to a new model")
edit('; guessing at random gives about 7.6."));',
     '"+(done.nvocab&&done.nvocab!==2048?".":"; for a model trained from zero, guessing at random gives about 7.6.")));', "6.6 the result's random figure")
edit('function trainChart(hist){var W=420,H=150,L=34,R=12,T=18,B=24,RAND=Math.log(2048);if(!hist||!hist.length)return null;',
     'function trainChart(hist,noRand){var W=420,H=150,L=34,R=12,T=18,B=24,RAND=Math.log(2048);if(!hist||!hist.length)return null;', "6.6 the chart without the random line")
edit('var vals=[RAND];', 'var vals=noRand?[]:[RAND];', "6.6 the chart's scale without the random line")
edit("""+'<line x1="'+L+'" y1="'+y(RAND).toFixed(1)+'" x2="'+(W-R)+'" y2="'+y(RAND).toFixed(1)+'" class="tr-rand"/><text x="'+(W-R)+'" y="'+(y(RAND)-4).toFixed(1)+'" text-anchor="end" class="tr-lab">guessing at random</text>'""",
     """+(noRand?'':'<line x1="'+L+'" y1="'+y(RAND).toFixed(1)+'" x2="'+(W-R)+'" y2="'+y(RAND).toFixed(1)+'" class="tr-rand"/><text x="'+(W-R)+'" y="'+(y(RAND)-4).toFixed(1)+'" text-anchor="end" class="tr-lab">guessing at random</text>')""",
     "6.6 the random line drawn for a new model only")
edit('var c=trainChart(st.history);', 'var c=trainChart(st.history,!!(st.nvocab&&st.nvocab!==2048));', "6.6 the live chart")
edit('var ch=trainChart(done.history);', 'var ch=trainChart(done.history,!!(done.nvocab&&done.nvocab!==2048));', "6.6 the result's chart")

# ---- 6.7 (claims audit, 25 October 2026): what the page says about itself, made true. Each sentence below was checked
#      against the code; where the code was wrong, the code is fixed (the Crossref retractions, the health card's empty
#      state), and where the words said more than the code does, the words now say what it does. The owner's rule: a true,
#      qualified statement, never an inflated one ----
# going online: Ingenium makes no request by itself, and goes online only when the person asks for something that needs it
edit('Nothing here asks for a connection, and nothing leaves it.</p>',
     'Your work stays here. It goes online only when you ask for something that needs it: a cloud model, a search, a download, or Scriba through your browser\'s speech service if you choose it.</p>',
     "6.7 claims: the door says when Ingenium goes online (6.8.4: GitHub no longer named on the door, her request)")
edit('<b>How full offline works here.</b> Two things need to live inside the app: your model (you upload it) and the engine that runs it (about 1 to 2 MB of compiled code, dropped in once on the Models page, or baked into a single copy of this file). After that one-time step, the app never requests anything. No connection, no services, no exceptions.',
     '<b>How offline works here.</b> The engine that runs your models is kept on this device: built into this page or into the app, or added once on the Models page. Each model is a file kept here too. Ingenium makes no request by itself. It goes online only when you ask for something that needs it: a model download, a cloud model, a web search, GitHub, a look-up of a reference, Dictate in some browsers, or Scriba\'s speech model the first time you record.',
     "6.7 claims: Home's note on working offline")
# 6.56: dictation writes on this device; only its speech model is fetched, once (modules/r254.js)
edit("a look-up of a reference, Dictate in some browsers, or Scriba\'s speech model the first time you record.",
     "a look-up of a reference, or the speech model the first time you dictate or record (Scriba\'s, fetched once and kept). Your voice itself never leaves this device.",
     "6.56 Home's note: dictation on this device")
edit('<b>One-time step, honestly scoped.</b> The engine is wllama (llama.cpp compiled to WebAssembly): one small download, added once with "Get the engine for me" above or dropped in as files, then kept on this device for good. Apps made with the build scripts carry it already baked in. It runs single-threaded, so small models (1B to 3B at Q4) move at roughly reading speed on a decent machine while 7B will crawl; the fit warnings below are the guide. The app itself never requests anything.',
     '<b>About the engine.</b> In a web browser the engine is wllama (llama.cpp compiled to WebAssembly), kept on this device: built into this page, or added once with "Get the engine for me" above or as files. It runs on one processor thread, so small models (1B to 3B at Q4) move at roughly reading speed on a decent machine while 7B is slow; the fit warnings below are the guide. The Mac and Windows apps run their own engine instead. The engine makes no request by itself.',
     "6.7 claims: the engine note")
edit('     Everything runs on this device with no connection:\n', '     Everything runs on this device, and goes online only when the person asks for something that needs it:\n',
     "6.7 claims: the page's opening note")
edit('       - after that one-time step the app never requests anything.\n', '       - after that one-time step the engine makes no request by itself.\n',
     "6.7 claims: the page's opening note, the engine")
edit('Everything runs on this device and asks for nothing outside it.</p>',
     'Everything runs on this device, and goes online only when you ask for something that needs it.</p>', "6.7 claims: the old Home's line")
edit('note.textContent="Engine installed. It stays on this device; nothing else will be asked for.";',
     'note.textContent="Engine installed. It stays on this device.";', "6.7 claims: the engine, installed")
edit('note.textContent="Step 3 of 4 · one press. The engine is single-threaded: small models settle in soon, large ones take patience.";',
     'note.textContent="Step 3 of 4 · one press. Small models settle in soon; large ones take patience.";', "6.7 claims: Home's step 3")
edit('note.textContent="Step 4 of 4 · everything is running. Nothing here leaves this device.";',
     'note.textContent="Step 4 of 4 · everything is running, and its answers are written on this device.";', "6.7 claims: Home's step 4")
edit('<p class="small muted" style="margin-bottom:8px">Optional and off by default: the app stays fully offline until you turn a connection on.</p>',
     '<p class="small muted" style="margin-bottom:8px">Optional and off by default. Without one, Chat\'s answers are written on this device.</p>',
     "6.7 claims: Settings, a connection")
edit('Off until you switch on Web search or Research with the + key beside the message box. Then only your question goes to the search service, and the pages found are read by this device.',
     'Off until you switch on Web search or Research with the + key beside the message box. Then the start of your message, up to about 220 characters, goes to search services: DuckDuckGo, or Brave with your key, and Wikipedia; with Scholarly sources first, also OpenAlex, Crossref, Europe PMC and arXiv. Research then opens up to three of the pages found, so those sites see a visit from this device. An email given below goes to OpenAlex and Crossref with each search.',
     "6.7 claims: Settings, what a web search sends")
edit('are stored in this browser only. Nothing leaves the device.</p>',
     'are kept on this device: in this browser, and in the Mac and Windows apps in the app\'s own files too. They leave it only when you send something yourself: to a cloud model, a search or GitHub.</p>',
     "6.7 claims: Settings, the data on this device")
edit('the stronger models of, for example, a Mac mini in another room. Nothing leaves your home network.</p>',
     'the larger models of, for example, a Mac mini in another room. Questions and replies go only to the computer you pair with, on the same network. They are not encrypted, so share only on a network you trust, such as your home Wi-Fi.</p>',
     "6.7 claims: Settings, sharing models")
edit('tip:"Nothing leaves your home network, and only devices with the code are answered."},',
     'tip:"Questions and replies go only to the computer you pair with, on the same network, and only devices with the code are answered. They are not encrypted, so share on a network you trust."},',
     "6.7 claims: the tour, sharing models")
# Dictate uses the browser's speech service: in Chrome, Edge and Safari it may send the sound away to be written down
edit('id="chatMicBtn" title="Dictate instead of typing (listens on this device only; nothing is sent away)"',
     'id="chatMicBtn" title="Dictate instead of typing. Your browser\'s speech service writes it down, and in Chrome, Edge and Safari it may send the sound to Google, Microsoft or Apple to do so."',
     "6.7 claims: Dictate's key")
edit('mb.title="Dictate instead of typing (listens on this device only; nothing is sent away)";}',
     'mb.title="Scriba, through your browser\'s speech service: speak instead of typing. In Chrome, Edge and Safari it may send the sound to Google, Microsoft or Apple to write it down.";}',
     "6.7 claims: Dictate's key, again")
edit('/* R50: dictate into the composer, the Forge\'s Scriba reduced to what a\n   studio needs: one key, the device\'s own speech, nothing uploaded. Hidden\n   where the device offers no speech recognition at all. */',
     '/* R50: dictate into the composer, the Forge\'s Scriba reduced to what a\n   studio needs: one key, the browser\'s own speech service (which in Chrome, Edge\n   and Safari may send the sound away; 6.7 says so). Hidden where the device\n   offers no speech recognition at all. */',
     "6.7 claims: Dictate's note")
# ---- 6.56 (8 November 2026): the key writes with Scriba's speech models on this device (modules/r254.js has the rest). Her words:
#      "I want for Scriba and its speech models to be wired into the Chats pages compose text box instead sending it outside of the
#      app to another provider. I want everything kept in-house where possible." The page's own listener (R50) now acts only when
#      she has chosen the browser's speech service in Settings; its key's words say what it does now. ----
edit('id="chatMicBtn" title="Dictate instead of typing. Your browser\'s speech service writes it down, and in Chrome, Edge and Safari it may send the sound to Google, Microsoft or Apple to do so."',
     'id="chatMicBtn" aria-label="Scriba: speak instead of typing" title="Scriba: speak, and Scriba writes what you say on this device, with its own speech models. Your voice is never sent away."',
     "6.56 the microphone key's words: this device's model")
edit('  mb.addEventListener("click",function(){\n    if(live){off();return;}',
     '  mb.addEventListener("click",function(){\n    if(window.IngEarsBrowser&&!window.IngEarsBrowser())return;\n    if(live){off();return;}',
     "6.56 the browser's speech service only where she chose it")
# the houses, as they are now
edit('<p class="small muted" id="housesNote">Every model in the app belongs to a house, set from its size when it arrives. A model\'s card shows its house, whether it fits this device, how fast it is likely to write, and exactly how the work is shared, all honestly: this engine is a single processor thread with no GPU path, so big houses are slow by nature, not by fault. Change any model\'s house in its own Settings.</p>',
     '<p class="small muted" id="housesNote">Ingenium\'s own models come in four houses: Velox answers at once, Scriba thinks first, Magister is a larger model for hard questions, and Faber writes code. Each kind of device has its own model for each house, shown at the top of this page. A model you add is given a house by its size, as below; Faber is a house by purpose, not size. Change any model\'s house in its own Settings.</p>',
     "6.7 claims: the houses, their note")
edit('<span class="v">Up to about 2.5B parameters. Fast replies, light memory. The Fire tablet\'s comfortable home.</span>',
     '<span class="v">A model you add of up to about 2.5B parameters. Fast replies, light memory.</span>', "6.7 claims: the houses, Velox")
edit('<span class="v">About 3B to 9B. The daily writer; a good desktop pace, too heavy for the tablet.</span>',
     '<span class="v">About 2.6B to 9B. The daily writer.</span>', "6.7 claims: the houses, Scriba")
edit('<span class="v">About 9B to 35B. Considered answers, wants memory and minutes; desktops only.</span>',
     '<span class="v">About 9B to 35B. Considered answers; wants memory and time.</span>', "6.7 claims: the houses, Magister")
edit('<span class="v">Above 35B. The most capable and the slowest; here for completeness, expect a crawl on this engine.</span>',
     '<span class="v">Above 35B, for a model you add. The most demanding: it needs a great deal of memory, and in a web browser it is very slow.</span>', "6.7 claims: the houses, Oracle")
edit('<b>About the numbers.</b> Memory needs and pace on every card are careful estimates from the file\'s size and this device\'s reported memory. The engine always runs every layer on the processor; there is no GPU offload in a standalone page, and pretending otherwise would be lying to you.',
     '<b>About the numbers.</b> Memory needs and pace on every card are estimates from the file\'s size and this device\'s reported memory, until a reply has been timed here. In a web browser the engine runs every layer on one processor thread, with no graphics chip, so large models are slow there. The Mac and Windows apps run their own engine on several processor cores, and use the graphics chip where the engine can.',
     "6.7 claims: the houses, about the numbers")
edit('var hn=$("housesNote");if(hn)hn.textContent="Every model belongs to a house, set from its size when it arrives. A model\'s card shows its house,',
     'var hn=$("housesNote");if(hn)hn.textContent="Ingenium\'s own models come in four houses, each with its model for this device, shown at the top of this page. A model you add is given a house by its size. A model\'s card shows its house,',
     "6.7 claims: the houses, in the phone and tablet apps")
edit('  var n=m&&m.layers;\n  return "Offload: none of it is or can be on a GPU, so "+(n?("all "+n+" layers run"):"everything runs")+" on the processor, single thread.";}',
     '  var n=m&&m.layers;\n'
     '  /* 6.7: in the Mac and Windows apps a model their own engine runs is said to run where that engine runs it */\n'
     '  try{if(DeskAdapter.accepts(m))return "Offload: this app\'s own engine runs it on this computer\'s "+deskWhere(deskEngine)+".";}catch(e){}\n'
     '  return "Offload: in a web browser none of it can be on a graphics chip, so "+(n?("all "+n+" layers run"):"everything runs")+" on the processor, single thread.";}',
     "6.7 claims: where a model runs, in the Mac and Windows apps")
edit('line:"The most capable model this device can hold. Slower; for hard questions and long work."},',
     'line:"Ingenium\'s larger general model for this device, chosen to suit its memory and speed. Slower; for hard questions and long work. More models has larger ones."},',
     "6.7 claims: Magister's line")
# the tag on Magister's tile and in the chat's model chooser ("Magister · strongest") said the same; "deep" is the word the
# houses card already gives Magister, and it claims no rank
edit('{id:"magister",name:"Magister",role:"strongest",',
     '{id:"magister",name:"Magister",role:"deep",', "6.7 claims: Magister's tag")
edit('line:"Made for writing, reading and fixing code. It reasons through a problem before it writes."}],',
     'line:"Made for writing, reading and fixing code."}],', "6.7 claims: Faber's line")
edit('Magister (the strongest this device holds) and Faber (the coding model).',
     'Magister (a larger model, for hard questions) and Faber (the coding model).', "6.7 claims: the Guide, Magister")
edit('Magister is the strongest this device can hold, and Faber writes computer code."},',
     'Magister is a larger model for hard questions, and Faber writes computer code."},', "6.7 claims: the tour, Magister")
edit('Magister is the strongest this device holds, and Faber writes code.',
     'Magister is a larger model for hard questions, and Faber writes code.', "6.7 claims: the short tour, Magister")
# the health card says what it checked
edit('  if(!out.length)out.push(["ok","All is well: the models here fit this device, and their replies come at a comfortable pace."]);return out;}',
     '  /* 6.7: the calm line says only what was checked */\n'
     '  if(!out.length){var ps=perfSummary();\n'
     '    if(!state.models.length)out.push(["ok","No model is here yet, so there is nothing to check."]);\n'
     '    else if(!mem)out.push(["ok","This browser does not say how much memory the device has, so whether the models fit could not be checked."]);\n'
     '    else if(!ps.length)out.push(["ok","No model file here is too large for this device\'s memory. No reply has been timed yet."]);\n'
     '    else{var lo=Math.min.apply(null,ps.map(function(s){return s.avg;})),hi=Math.max.apply(null,ps.map(function(s){return s.avg;}));\n'
     '      out.push(["ok","No model file here is too large for this device\'s memory. Timed replies averaged "+(ps.length>1&&hi-lo>=0.1?"from "+lo.toFixed(1)+" to "+hi.toFixed(1):hi.toFixed(1))+" tokens a second."]);}}\n'
     '  return out;}',
     "6.7 claims: the health card's calm line")
# the Guide, the tour and Settings
edit('Each model answers with the settings its own makers recommend.</div></div>',
     'Models from the families Ingenium knows (LFM2.5, Qwen3.5, Gemma 4, Mellum and Qwen3-Coder) answer with the settings their makers recommend, whether they are Ingenium\'s own or ones you bring (known by the file\'s name); other models use Ingenium\'s general settings. Effort in Controls adjusts both.</div></div>',
     "6.7 claims: the Guide, each model's settings")
edit('<p>Ingenium is built around how attention, time and the senses can work for autistic people and people with ADHD. The Focus page holds the tools;',
     '<p>Ingenium\'s supports were designed with autistic people and people with ADHD in mind: small steps, time you can see, calm and clear words. They have not been tested with a group of users, so what helps one person may not help another. The Focus page holds the tools;',
     "6.7 claims: the Guide, the supports")
edit('<b>One step at a time.</b> Write a task and press Break it down: the model on this device makes 3 to 8 small steps, the first under five minutes. Only the current step shows.',
     '<b>One step at a time.</b> Write a task and press Break it down. The model is asked for 3 to 8 small steps, the first under five minutes. If no model is ready, or it gives no list, the steps are made from the words of your task, and a note says so. Only the current step shows.',
     "6.7 claims: the Guide, Break it down")
edit('<b>Tabula</b> is the writing tablet: a page for drafts and notes, exporting as a page you can keep. <b>Abacus</b> is the reckoning grid: rows, columns, small formulas, and CSV in and out.',
     '<b>Tabula</b> is the writing tablet, with documents, footnotes, letterheads, signatures and exports. <b>Abacus</b> is the reckoning grid: workbooks, formulas, formats, and CSV in and out. With <b>Imago</b> for slides, <b>Scriba</b> for recordings and <b>Fontes</b> for sources, they are apps of their own, carried whole.',
     "6.7 claims: the Guide, the apps")
edit('<div>Tabula and Abacus are pages in the side navigation. Their tools and content are the same as before, now laid out as full pages rather than floating windows.</div>',
     '<div>Each opens on the Desk inside Ingenium, full width, from the side list or Home. It can also float in a window over the page, or open in a window of its own.</div>',
     "6.7 claims: the Guide, where the apps open")
edit('Ingenium is built around how attention, time and the senses can work for autistic people and people with ADHD. Each part below can be changed or switched off.',
     'Ingenium\'s supports were designed with autistic people and people with ADHD in mind. They have not been tested with a group of users, so what helps one person may not help another. Each part below can be changed or switched off.',
     "6.7 claims: Settings, the supports")
edit('<summary>Ingenium\'s ten rules <span class="small muted">· every model follows them, here and connected</span></summary>',
     '<summary>Ingenium\'s ten rules <span class="small muted">· given to every model in a chat, here and connected</span></summary>',
     "6.7 claims: Settings, the ten rules")
edit('<div class="small muted">They come before every other instruction, yours included, and they cannot be switched off. They also reach connected models (Claude, Ollama, your other computer).</div>',
     '<div class="small muted">They come before every other instruction in a chat, yours included, and they cannot be switched off. They also reach connected models (Claude, Ollama, your other computer). They tell a model how to behave; a small model does not always keep to them.</div>',
     "6.7 claims: Settings, the ten rules, how far they reach")
edit('help:"Every model starts with the answer, says exactly what it means, and puts steps in a numbered list."},',
     'help:"Every model is asked to start with the answer, say exactly what it means, and put steps in a numbered list. A small model does not always manage it."},',
     "6.7 claims: Settings, clear answers")
edit('how you like answers: short or detailed, warm or plain. Every model follows it, in every chat."},',
     'how you like answers: short or detailed, warm or plain. Every model is given it at the start of each chat, unless you switch it off."},',
     "6.7 claims: the tour, Your Ingenium")
edit('t:"🎯 Focus: your support room",b:"Focus is built for minds that work in their own way, including autistic people and people with ADHD.',
     't:"🎯 Focus: your support room",b:"Focus holds supports for attention, time and calm, designed with autistic people and people with ADHD in mind.',
     "6.7 claims: the tour, Focus")
edit('Without that switch, nothing goes online."},', 'Without that switch, the web is not searched."},', "6.7 claims: the tour, the + key")
edit('b:"Everything you make stays on this device. Export a backup keeps a copy in one file; Recover an earlier moment brings your desk back from a few minutes ago."}];',
     'b:"What you make is kept on this device, and leaves it only when you send it somewhere. Export a backup keeps a copy in one file. Recover an earlier moment keeps the last three saved moments of your desk, at least 45 seconds apart; a very large desk is not kept that way."}];',
     "6.7 claims: the tour, your data")
edit('t:"🌱 Train a small model from zero",b:"On a Mac or Windows computer, a guided lesson makes a tiny model of your own and trains it on your text, so you can watch an AI learn: the loss falls as it reads. It learns your text\'s words and patterns, and it is far weaker than the models above."},',
     't:"🌱 Train a small model",b:"On a Mac or Windows computer, a guided lesson makes a tiny model of your own from zero and trains it on your text, so you can watch an AI learn: the loss falls as it reads. It learns your text\'s words and patterns, and it is far weaker than the models you install to chat with. The same lesson can train a small model you have further on your text."},',
     "6.7 claims: the tour, training")
# the recovery shelf: three saved moments, at least 45 seconds apart, and none for a very large desk
edit("+'<p class=\"small muted\">The studio keeps the three most recent moments of'\n    +' everything (your notes, documents, sheets, builds, model list and'\n    +' settings), in case of a crash or a bad edit. Pick one to return to.'",
     "+'<p class=\"small muted\">The studio keeps the three latest saved moments of'\n    +' your desk (your notes, documents, sheets, builds, model list and'\n    +' settings), at least 45 seconds apart; a very large desk is not kept this way. Pick one to return to.'",
     "6.7 claims: the recovery shelf (3.12)")
edit('<h3>Recover an earlier moment</h3><p class="small muted">The studio keeps the three most recent moments of everything.',
     '<h3>Recover an earlier moment</h3><p class="small muted">The studio keeps the three latest saved moments of your desk, at least 45 seconds apart. A desk of more than about a million characters is too large to keep this way: export a backup instead, in Settings.',
     "6.7 claims: the recovery shelf")
edit('"Nothing on the shelf yet. The shelf starts filling as you work; come back after a few minutes."',
     '"Nothing on the shelf yet. A moment is kept as you work, at most one every 45 seconds. A very large desk is not kept here, so export a backup now and then."',
     "6.7 claims: the empty recovery shelf", times=2)
# the train card says both things it does
edit('<h2 class="sec">Train a small model from zero</h2>\n        <p class="small muted" style="margin-bottom:10px">See how AI learns by making a tiny model of your own: it starts as random numbers and learns from text you give it, here on this computer. It learns your text\'s words and patterns; it is far weaker than the models above and does not hold a conversation.</p>',
     '<h2 class="sec">Train a small model</h2>\n        <p class="small muted" style="margin-bottom:10px">Make a tiny model of your own from random numbers, or train a small model you have further on your own text, here on this computer. A model made from zero learns your text\'s words and patterns; it is far weaker than the models you install to chat with, and does not hold a conversation. A model you train further starts from what it already knew.</p>',
     "6.7 claims: the train card")
# 6.7: Models and Blend stand in rooms, so nothing is "above" any more
edit('No model is ready on this device yet. Install one from Ingenium\'s models above, or add your own, then come back.',
     'No model is ready on this device yet. Get one in the Ingenium\'s models room, or add your own in Your models, then come back.',
     "6.7 rooms: your own AIs say where the models are")
edit('if(!h&&ch.length<2){blPaintNote("Choose two or more models above, then save them as a house.","bad");return;}',
     'if(!h&&ch.length<2){blPaintNote("Choose two or more models in step 1, then save them as a house.","bad");return;}',
     "6.7 rooms: Blend's houses say where the models are chosen")
edit('if(chosen.length<2){blPaintNote("Choose two or more models above.","bad");return;}',
     'if(chosen.length<2){blPaintNote("Choose two or more models in step 1.","bad");return;}',
     "6.7 rooms: Blend says where the models are chosen")
edit('var why=box.querySelector("#trWhy");why.textContent=TRAIN_STEPS[step].why;',
     'var why=box.querySelector("#trWhy");why.textContent=(step===4&&w.base&&!w.fromModel)?"Begin a sentence and the model continues it in the manner of your text. It started from what it already knew, so it should still answer much as before; in Ingenium\'s own test, SmolLM2 135M Instruct still answered in chat after one pass at the usual setting. More passes have not been measured.":TRAIN_STEPS[step].why;',
     "6.7 claims: Try it, for a model trained further")
# Blend: the largest model, not a measured strength
edit('desc:"Every model answers on its own; then the strongest of them writes one answer that keeps the best of each."},',
     'desc:"Every model answers on its own; then the largest of them writes one answer that keeps the best of each."},',
     "6.7 claims: Blend, compare and combine")
# the scholarly indexes: a retracted paper is left out, not only its notice (Crossref marks the paper "updated-by" a retraction)
edit('+"&select=DOI,title,author,issued,container-title,type,is-referenced-by-count,ISSN,update-to"+schMail();',
     '+"&select=DOI,title,author,issued,container-title,type,is-referenced-by-count,ISSN,update-to,updated-by"+schMail();',
     "6.7 claims: Crossref, ask for the retractions")
edit('    var notice=Array.isArray(w["update-to"])&&w["update-to"].some(function(u){return /retract/i.test(u&&u.type||"");});',
     '    var notice=Array.isArray(w["update-to"])&&w["update-to"].some(function(u){return /retract/i.test(u&&u.type||"");});\n'
     '    /* 6.7: the retracted paper itself carries "updated-by" (from Retraction Watch); its title may also say so */\n'
     '    var gone=(Array.isArray(w["updated-by"])&&w["updated-by"].some(function(u){return /retract|withdraw|remov/i.test(u&&u.type||"");}))||/^\\s*retracted\\b/i.test((w.title&&w.title[0])||"");',
     "6.7 claims: Crossref, a retracted paper")
edit('preprint:w.type==="posted-content",doaj:false,issn:(w.ISSN&&w.ISSN[0])||"",oa:false,oaUrl:"",cites:w["is-referenced-by-count"]||0,retracted:false,notice:notice,',
     'preprint:w.type==="posted-content",doaj:false,issn:(w.ISSN&&w.ISSN[0])||"",oa:false,oaUrl:"",cites:w["is-referenced-by-count"]||0,retracted:gone,notice:notice,',
     "6.7 claims: Crossref, marked retracted")
# Crossref calls an editorial or a letter in a journal a "journal-article", and OpenAlex often calls one an "article": where the
# index does not name it, a record whose title begins "Editorial", "Letter", "Erratum" or "Corrigendum" is taken as one (a check
# on the title only, and the switch's words say so)
edit('function schOpenAlex(q,n){',
     '/* 6.7: the kind of record its title gives, where the index does not say: an editorial, a letter or an erratum */\n'
     'function schTitleKind(t){t=String(t||"").replace(/^\\s+/,"");\n'
     '  if(/^(guest )?editorial\\s*([:.,\\-\\u2013\\u2014]|$)/i.test(t))return "editorial";\n'
     '  if(/^(letters?|correspondence)\\s*([:.,\\-\\u2013\\u2014]|$)/i.test(t)||/^letter to the editor\\b/i.test(t))return "letter";\n'
     '  if(/^(erratum|corrigendum)\\b/i.test(t))return "erratum";\n'
     '  return "";}\n'
     'function schOpenAlex(q,n){', "6.7 claims: the kind of record by its title")
edit('venue:src.display_name||"",venueType:src.type||"",type:type,preprint:preprint',
     'venue:src.display_name||"",venueType:src.type||"",type:(type==="article"&&schTitleKind(w.display_name))||type,preprint:preprint',
     "6.7 claims: OpenAlex, an editorial by its title")
edit('venueType:/journal/.test(w.type||"")?"journal":"",type:w.type==="journal-article"?"article":(w.type||""),',
     'venueType:/journal/.test(w.type||"")?"journal":"",type:w.type==="journal-article"?(schTitleKind(w.title&&w.title[0])||"article"):(w.type||""),',
     "6.7 claims: Crossref, an editorial or a letter by its title")
edit('}).filter(function(x){return !x.notice;});});}',
     '}).filter(function(x){return !x.notice&&!x.retracted;});});}', "6.7 claims: Crossref, left out")
# Europe PMC: an editorial, a letter, a comment or a news item is not a journal article; patents and theses are not either
edit('    var retracted=/retract/.test(types),preprint=w.source==="PPR"||/preprint/.test(types);',
     '    var retracted=/retract/.test(types),preprint=w.source==="PPR"||/preprint/.test(types);\n'
     '    var minor=((types.match(/editorial|letter|news|published erratum/)||[""])[0]).replace("published ","");\n'
     '    if(!minor&&/comment/.test(types)&&!/journal article|research-article|review/.test(types))minor="comment";\n'
     '    if(w.source==="PAT")minor="patent";else if(w.source==="ETH")minor="thesis";',
     "6.7 claims: Europe PMC, the kind of record")
edit('      type:preprint?"preprint":"article",preprint:preprint,doaj:false,issn:"",oa:w.isOpenAccess==="Y",',
     '      type:preprint?"preprint":(minor||schTitleKind(w.title)||"article"),preprint:preprint,doaj:false,issn:"",oa:w.isOpenAccess==="Y",',
     "6.7 claims: Europe PMC, its type")
edit('venue:jt,venueType:jt?"journal":"",\n      type:',
     'venue:jt,venueType:jt&&!/patent|thesis/.test(minor)?"journal":"",\n      type:', "6.7 claims: Europe PMC, no journal for a patent")
edit('    else if(x.venueType==="journal"||x.type==="article"||x.type==="review"){',
     '    else if(/^(editorial|letter|comment|news|erratum|correction|patent|thesis|paratext)$/.test(String(x.type||""))){checks.push((x.type.charAt(0).toUpperCase()+x.type.slice(1))+(x.venue&&x.venueType==="journal"?" in "+x.venue:"")+": not a research article");trust="low";}\n'
     '    else if(x.venueType==="journal"||x.type==="article"||x.type==="review"){',
     "6.7 claims: vetting, a letter or an editorial named as such")
edit('    checks.push("Not retracted ("+x.index+")");',
     '    checks.push(x.index==="arXiv"?"Withdrawal not checked (arXiv)":"No retraction listed ("+x.index+")");',
     "6.7 claims: vetting, what the index says of retraction")
edit('vetted by Ingenium on "+when+". Retracted work has been left out. Each source says what was checked.',
     'gathered by Ingenium on "+when+". Work the indexes mark as retracted has been left out. Each source says what was checked: a scholarly record against its index, a web page by its address only.',
     "6.7 claims: what the model is told of its sources")

# ---- 6.7 (rig/idb, the library tests across IndexedDB implementations): a model file the store refuses is said to be refused.
#      Chromium, when the quota is reached as a transaction commits, aborts it with no request failing, so only abort fires; the
#      model store waited for an error that never came, and a model added on a full device was never marked as kept or as for
#      this session only. WebKit fails the request, which reaches onerror. Both now answer false. ----
edit('tx.oncomplete=function(){res(true);};tx.onerror=function(){res(false);};}catch(e){res(false);}});});}',
     'tx.oncomplete=function(){res(true);};tx.onerror=tx.onabort=function(){res(false);};}catch(e){res(false);}});});}',
     "6.7 idb: the model store answers an aborted write")

# ---- 6.7 (rig/idb): Reset everything waits until the model store is deleted before it starts the page again (or a few
#      seconds, whatever happens). What made the delete go through is modules/r181.js (every connection closes when asked);
#      a review found no engine that needs this wait as well, but it lets the delete's success arrive before the page goes. ----
edit('    try{indexedDB.deleteDatabase("ingenium_files");indexedDB.deleteDatabase("the_foundry_files");}catch(e){}\n'
     '    location.reload();};openModal();};',
     '    var gone=function(n){return new Promise(function(res){try{var q=indexedDB.deleteDatabase(n);q.onsuccess=q.onerror=function(){res();};}catch(e){res();}});};\n'
     '    Promise.race([Promise.all([gone("ingenium_files"),gone("the_foundry_files")]),new Promise(function(res){setTimeout(res,5000);})]).then(function(){location.reload();});};openModal();};',
     "6.7 idb: Reset everything waits for the model store to go")

# ---- R195 (Ingenium 6.9.1, 30 October 2026): a longer memory, seen (modules/r195.js has the rest). The owner's words:
#      "I want for context and tokens to be massively increased inside of Ingenium." These are the lines a wrapper cannot
#      reach: the page's own engine says what memory it loaded and may be given up to its real cap (ingCtxMax); a document
#      asked of a server with Thinking off keeps its room (replyTokens, as with Thinking on); a connected reply reaches the
#      model's own longest reply (ingReplyCap, ingRemoteCap) and the services that count tokens are asked to (ingUsageAsk);
#      the computer engine's own count of the prompt (usage in its last chunk, and the tokens its cache reused) is kept. ----
edit('var lopts={n_ctx:Math.min(model.ctx||4096,8192),n_threads:1,n_gpu_layers:0};',
     'var lopts={n_ctx:Math.min(model.ctx||4096,typeof ingCtxMax==="function"?ingCtxMax(model):8192),n_threads:1,n_gpu_layers:0};WllamaAdapter.loaded={ctx:lopts.n_ctx};',
     "R195 the page's own engine says what memory it loaded")
edit('options:{num_predict:withThink?replyTokens():maxTok,num_ctx:typeof ingCloudWindow==="function"?ingCloudWindow():32768}};',
     'options:{num_predict:replyTokens(),num_ctx:typeof ingCloudWindow==="function"?ingCloudWindow():32768}};',
     "R195 a document asked of Ollama keeps its room with Thinking off")
edit('var ocb={model:model,messages:msgs,stream:true},cap=think?replyTokens():maxTok;',
     'var ocb={model:model,messages:msgs,stream:true},cap=replyTokens();',
     "R195 a document asked of a server keeps its room with Thinking off")
edit('max_tokens:modern?Math.max(maxTok,32000):Math.max(maxTok,4096),messages:msgs,stream:true}',
     'max_tokens:(typeof ingReplyCap==="function"?ingReplyCap(maxTok,modern):(modern?Math.max(maxTok,32000):Math.max(maxTok,4096))),messages:msgs,stream:true}',
     "R195 a connected reply reaches the model's own longest reply")
edit('if(!cxLocal(c.provider,ob))cap=Math.max(cap,16000);',
     'if(!cxLocal(c.provider,ob))cap=typeof ingRemoteCap==="function"?ingRemoteCap(cap):Math.max(cap,16000);if(typeof ingUsageAsk==="function")ingUsageAsk(ocb,c.provider);',
     "R195 a remote server's reply floor, and its count of tokens asked for")
edit('        prompt_tokens:tm.prompt_n,prompt_per_second:tm.prompt_per_second};}}',
     '        prompt_tokens:tm.prompt_n,prompt_per_second:tm.prompt_per_second};if(tm.cache_n!=null)stats.cache_tokens=tm.cache_n;}\n'
     '      if(ch.usage)stats.usage=ch.usage;}',
     "R195 the computer engine's own count of the prompt is kept")

# ---- R114 (Ingenium 6.9.1, 31 October 2026): the chat's GitHub modal shares Fabrica's sign-in (the same state.github.token),
# so its token field is named as what it is now: optional, and filled once she has signed in on GitHub's own page.
edit('Token <span class="muted small">(only for private repositories; kept on this device)</span>',
     'Token <span class="muted small">(optional: filled in once you sign in through Fabrica; kept on this device)</span>',
     "R114 the chat modal's token field, after the sign-in on GitHub's own page")

# ---- R116 (Ingenium 6.9.1, 31 October 2026): LFM2.5 1.2B Thinking's file was replaced upstream (Hugging Face); the lineup's
# entry in the base carries the new size and fingerprint, as build/lineup_quants.json and the Fire app's mobile_models.json do.
edit('file:"LFM2.5-1.2B-Thinking-Q4_K_M.gguf",size:730895360,sha256:"7223a2202405b02e8e1e6c5baa543c43dc98c1d9741a5c2a0ee1583212e1231b"',
     'file:"LFM2.5-1.2B-Thinking-Q4_K_M.gguf",size:730899072,sha256:"4a1e1824f71091f368137b6966094461019f6af3a5aadd96033bee59fc9eaeea"',
     "R116 LFM2.5 1.2B Thinking's new file in the lineup")

# ---- R203 (Ingenium 6.9.2, 31 October 2026): the houses by memory. modules/r203.js holds the lists (new models, compact copies, a list
# of models for a computer with no graphics chip); these two edits are in the rule that reads them. A cpuOnly entry may be a list
# (the first model on it that this device holds, as for the normal list), and a device that cannot tell its memory takes the
# smallest model of a list, which is its last, not its first (a strong model for 32 GB or more would be Scriba's on Safari). ----
edit('  if(d.cpuOnly&&d.cpuOnly[tier]&&(dev||lineupDevice())===lineupDevice()&&lineupCpuOnly()){var c=ING_LINEUP.models[d.cpuOnly[tier]],u=lineupUsableGB();\n'
     '    if(c&&(u==null||lineupNeedGB(c)<=u))return d.cpuOnly[tier];}\n',
     '  /* R203: cpuOnly is a model or a list of models: the first that this device holds; with the memory unknown, the smallest */\n'
     '  if(d.cpuOnly&&d.cpuOnly[tier]&&(dev||lineupDevice())===lineupDevice()&&lineupCpuOnly()){var cl=[].concat(d.cpuOnly[tier]),u=lineupUsableGB();\n'
     '    if(u==null){if(ING_LINEUP.models[cl[cl.length-1]])return cl[cl.length-1];}\n'
     '    else for(var ci=0;ci<cl.length;ci++){var c=ING_LINEUP.models[cl[ci]];if(c&&lineupNeedGB(c)<=u)return cl[ci];}}\n',
     "R203 cpuOnly is a list: the first model that fits")
edit('  if(use==null)return v[0];\n',
     '  if(use==null)return v[v.length-1];  /* R203: memory unknown: the smallest model, the last of the list */\n',
     "R203 unknown memory takes the smallest model")

# ---- R197 (Ingenium 6.9.x, 31 October 2026): a sign-in of her own, and her data sealed on the device (modules/r197.js has the
#      rest). The owner's words: "I also want for the data on the app to be protected with encryption so that my data is protected
#      on the device. I also want an optional sign-in / login screen with user name and password." Off until she turns it on. These
#      edits reach what the base does before any module runs: the desk is read at parse time, and saveState is synchronous. ----
# 1. the boot gate: a sealed desk is kept aside for the sign-in (modules/r197.js opens it), and the page starts from the defaults
edit('state=migrateFrom(loadState());\n',
     'state=(function(){var raw=null,lk=null;try{raw=HAS_LS?localStorage.getItem(KEY):null;lk=HAS_LS?localStorage.getItem("ingenium_lock"):null;}catch(e){}\n'
     '  if((raw&&raw.length>40&&raw.lastIndexOf(\'{"ing":"locked"\',0)===0)||(lk&&lk.length>40)){window.__ingLockedRaw=raw;window.__ingLocked=true;var d={};for(var k in DEFAULTS)d[k]=DEFAULTS[k];return d;}\n'
     '  return migrateFrom(loadState());})();\n',
     "R197 a sealed desk, or a sign-in set up, waits for the sign-in")
# 2. a locked boot can never write a fresh desk over the sealed one
edit('function saveState(){if(/[#&]ingapp=/.test(location.hash||""))return;try{',
     'function saveState(){if(window.__ingLocked)return;if(/[#&]ingapp=/.test(location.hash||""))return;try{',
     "R197 nothing is saved while the desk is locked")
# 3. with the lock on, the desk goes to the lock's own writer, which seals it and then keeps it everywhere the base keeps it
edit('  var lsOk=true;\n  if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);}',
     '  if(window.IngLock&&window.IngLock.on()){window.IngLock.deskWrite(raw);return;}\n  var lsOk=true;\n  if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);}',
     "R197 the desk sealed before it is written")
# 4. the computer app's desk on disk, when it is a sealed one: kept for the sign-in, never read as a desk
edit('    var migrated=migrateFrom(incoming);\n    for(var k in state)delete state[k];\n    for(var k2 in migrated)state[k2]=migrated[k2];\n    var wrote=false;',
     '    if(incoming.ing==="locked"){window.__ingLockedRaw=raw;window.__ingLocked=true;try{if(window.IngLock&&window.IngLock.lockedNow)window.IngLock.lockedNow(raw);}catch(e){}}\n'
     '    else{var migrated=migrateFrom(incoming);\n    for(var k in state)delete state[k];\n    for(var k2 in migrated)state[k2]=migrated[k2];}\n    var wrote=false;',
     "R197 a sealed desk from the disk waits for the sign-in")
#    and R96's care before adopting (a desk here with more in it than the one arriving is kept on disk first) reads a sealed desk's
#    clear count of messages, since its body cannot be counted
edit('try{var cnt=function(t){return (String(t||"").match(/"role":"(?:me|bot)"/g)||[]).length;};',
     'try{var cnt=function(t){t=String(t||"");if(t.lastIndexOf(\'{"ing":"locked"\',0)===0){try{return +((JSON.parse(t).n||{}).messages)||0;}catch(e){return 0;}}return (t.match(/"role":"(?:me|bot)"/g)||[]).length;};',
     "R197 the count before adopting reads a sealed desk's header")
# 5. the store of long texts: what it writes is sealed and what it reads is opened, when the lock is on; a plain record and a sealed one are
#    both taken (the lock may be turned on with texts already there); while the page waits for the sign-in, the store waits with it
edit('  function shell(){var a=(typeof shellApi==="function")?shellApi():null;return a&&typeof a.big_put==="function"?a:null;}\n  function has(id){return Object.prototype.hasOwnProperty.call(mem,id);}',
     '  function shell(){var a=(typeof shellApi==="function")?shellApi():null;return a&&typeof a.big_put==="function"?a:null;}\n'
     '  function lk(){var L=window.IngLock;if(L)return Promise.resolve(L);var has_=false;try{has_=HAS_LS&&!!localStorage.getItem("ingenium_lock");}catch(e){}if(!has_)return Promise.resolve(null);\n'
     '    return new Promise(function(r){var iv=setInterval(function(){if(window.IngLock){clearInterval(iv);r(window.IngLock);}},50);});}\n'
     '  function sealT(id,t){return lk().then(function(L){if(!L||!L.active())return t;return L.ready().then(function(){return L.on()?L.sealText(t,"big:"+id):t;});});}\n'
     '  function openT(id,v){if(typeof v!=="string"||!/^ING1g?\\./.test(v))return Promise.resolve(v);return lk().then(function(L){if(!L)return v;return L.ready().then(function(){return L.openText(v,"big:"+id).catch(function(){return v;});});});}\n'
     '  function has(id){return Object.prototype.hasOwnProperty.call(mem,id);}',
     "R197 the large store seals and opens")
edit('    var p1=tx("readwrite",function(s){return s.put(text,id);}).then(function(){if(mem[id]===text){saved[id]=1;trim();}}).catch(function(){});\n'
     '    var a=shell(),p2=(a&&text.length<=16*1024*1024)?Promise.resolve().then(function(){return a.big_put(id,text);}).catch(function(){}):Promise.resolve();',
     '    var sv=sealT(id,text);\n'
     '    var p1=sv.then(function(v){return tx("readwrite",function(s){return s.put(v,id);});}).then(function(){if(mem[id]===text){saved[id]=1;trim();}}).catch(function(){});\n'
     '    var a=shell(),p2=(a&&text.length<=16*1024*1024)?sv.then(function(v){return a.big_put(id,v);}).catch(function(){}):Promise.resolve();',
     "R197 a text put is sealed, for the store and the disk alike")
edit('return tx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(function(t){\n      if(typeof t==="string"){mem[id]=t;saved[id]=1;used[id]=Date.now();trim();return t;}',
     'return tx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(function(v){return openT(id,v);}).then(function(t){\n      if(typeof t==="string"){mem[id]=t;saved[id]=1;used[id]=Date.now();trim();return t;}',
     "R197 a text read back is opened")
edit('if(r&&r.ok&&typeof r.text==="string"){mem[id]=r.text;tx("readwrite",function(s){return s.put(r.text,id);}).catch(function(){});return r.text;}',
     'if(r&&r.ok&&typeof r.text==="string"){return openT(id,r.text).then(function(t){mem[id]=t;sealT(id,t).then(function(v){return tx("readwrite",function(s){return s.put(v,id);});}).catch(function(){});return t;});}',
     "R197 a text from the disk is opened, and kept sealed")
edit('  function cold(id,text){text=String(text==null?"":text);delete mem[id];return tx("readwrite",function(s){return s.put(text,id);}).then(function(){return id;});}',
     '  function cold(id,text){text=String(text==null?"":text);delete mem[id];return sealT(id,text).then(function(v){return tx("readwrite",function(s){return s.put(v,id);});}).then(function(){return id;});}',
     "R197 a text kept cold is sealed")
# 6. Reset everything takes the lock with it (the sealed texts it leaves are let go by the store's own clearing)
edit('    try{if(HAS_LS){localStorage.removeItem(KEY);OLDKEYS.forEach(function(k){localStorage.removeItem(k);});}else delete memStore[KEY];}catch(e){}',
     '    try{if(HAS_LS){localStorage.removeItem(KEY);localStorage.removeItem("ingenium_lock");OLDKEYS.forEach(function(k){localStorage.removeItem(k);});}else delete memStore[KEY];}catch(e){}',
     "R197 Reset everything removes the lock")
# 7. (Ingenium 8.50, 14 December 2026) the computer app's desk on disk, newer by its saving time but sealed under an EARLIER sign-in than
#    the one kept here, is never taken in the place of the desk sealed under the newer one: until 8.49 it was written over this store's
#    desk and the page started again, so the newest desk was lost from the store and only the earlier sign-in could open what was left.
#    It stays where it is; the sign-in keeps it aside, sealed as it is (modules/r197.js), before anything is written to the disk. Her
#    words: "a sign-in/sign-out that entirely locks me out of my own is absolutely UNACCEPTABLE."
edit('function deskAdopt(api){\n',
     '/* R850: is the arriving desk sealed under an earlier sign-in than the one kept here (the record in the store, or the header of the desk here)? */\n'
     'function deskEarlierSeal(inc,lsRaw){try{var a=+(((inc&&inc.lock)||{}).made)||0,b=0;if(!a||!HAS_LS)return false;\n'
     '  try{var r=JSON.parse(localStorage.getItem("ingenium_lock")||"null");b=+((r||{}).made)||0;}catch(e){}\n'
     '  try{if(lsRaw&&lsRaw.lastIndexOf(\'{"ing":"locked"\',0)===0){var h=JSON.parse(lsRaw);b=Math.max(b,+((h.lock||{}).made)||0);}}catch(e){}\n'
     '  return b>a;}catch(e){return false;}}\n'
     'function deskAdopt(api){\n',
     "R850 a desk sealed under an earlier sign-in is known")
edit('    if(window.name==="desk-adopted"&&lsRaw===raw){deskChecked();return;}\n',
     '    if(window.name==="desk-adopted"&&lsRaw===raw){deskChecked();return;}\n'
     '    if(incoming.ing==="locked"&&deskEarlierSeal(incoming,lsRaw)){deskChecked();return;}  /* R850: never in the place of the newer sign-in\'s desk */\n',
     "R850 a desk sealed under an earlier sign-in never takes the newer one's place")

# ---- R205 (Ingenium 6.9.3, 1 November 2026): models lent between her devices (modules/r205.js has the rest; the computer apps' side is
#      desktop/app_lend_693.py). The owner's words (31 October 2026): "I have two 16 GB RAM HP laptops, I want to be able to use it as a
#      server of sorts for my macbook pro and run its stronger models on the macbook pro or my fire tablet." These are the lines a wrapper
#      cannot reach, in the borrower's own functions: the window and longest reply a lender offers are kept with each model (lkInfoOf, in
#      the three places that kept lineup, file and size); the default pick follows the lender's advice (lkBestAdvised); a refusal's reason
#      reaches the Fire and iPhone (the body of a streamed request is kept when its status is 400 or more); the chat reads the lender's
#      status lines, an error inside the stream (with its code), where the stream ended and why, and waits ten minutes for a lender's
#      first word; a failure is said in one sentence, without a doubled full stop. ----
edit(r"""function lkBest(list){for(var i=0;i<LK_PREFER.length;i++){var f=list.filter(function(m){return m.lineup===LK_PREFER[i];})[0];if(f)return f.name;}""",
     r"""function lkBest(list){var adv=typeof lkBestAdvised==="function"?lkBestAdvised(list):"";if(adv)return adv;for(var i=0;i<LK_PREFER.length;i++){var f=list.filter(function(m){return m.lineup===LK_PREFER[i];})[0];if(f)return f.name;}""",
     "R205 the default pick follows the lender's advice")
edit(r"""info[m.name]={lineup:m.lineup||"",file:m.file||"",size:m.size||0};});
      var keep=state.cloud&&state.cloud.provider==="ingenium"&&info[state.cloud.model]?state.cloud.model:lkBest(list);""",
     r"""info[m.name]=(typeof lkInfoOf==="function"?lkInfoOf(m):{lineup:m.lineup||"",file:m.file||"",size:m.size||0});});
      var keep=state.cloud&&state.cloud.provider==="ingenium"&&info[state.cloud.model]?state.cloud.model:lkBest(list);""",
     "R205 Connect keeps each lent model's window and longest reply")
edit(r"""info[m.name]={lineup:m.lineup||"",file:m.file||"",size:m.size||0};});
  var keep=state.cloud&&state.cloud.provider==="ingenium"&&state.cloud.via===x.id&&info[state.cloud.model]?""",
     r"""info[m.name]=(typeof lkInfoOf==="function"?lkInfoOf(m):{lineup:m.lineup||"",file:m.file||"",size:m.size||0});});
  var keep=state.cloud&&state.cloud.provider==="ingenium"&&state.cloud.via===x.id&&info[state.cloud.model]?""",
     "R205 Use its models keeps each lent model's window and longest reply")
edit(r"""state.cloud.info={};list.forEach(function(m){state.cloud.info[m.name]={lineup:m.lineup||"",file:m.file||"",size:m.size||0};});""",
     r"""state.cloud.info={};list.forEach(function(m){state.cloud.info[m.name]=(typeof lkInfoOf==="function"?lkInfoOf(m):{lineup:m.lineup||"",file:m.file||"",size:m.size||0});});""",
     "R205 a model list read on the first chat keeps each window")
edit(r"""return netResult(r.status,o.onChunk?"":(r.body||""),r.contentType);""",
     r"""return netResult(r.status,(o.onChunk&&r.status<400)?"":(r.body||""),r.contentType);""",
     "R205 the Fire and iPhone keep a refusal's reason when the reply was to stream")
edit(r"""  var feedA=lineFeeder(function(line){if(line.indexOf("data:")!==0)return;var t=line.slice(5).trim();if(!t||t==="[DONE]")return;var d;try{d=JSON.parse(t);}catch(_){return;}
    if(d.error){err=d.error.message||"the connection reported an error";return;}
    var dl=d.choices&&d.choices[0]&&d.choices[0].delta;if(!dl)return;""",
     r"""  var lkSeen={done:false,fin:""};   /* R205: whether the stream ended with [DONE] or a finish_reason */
  var feedA=lineFeeder(function(line){if(line.indexOf("data:")!==0)return;var t=line.slice(5).trim();if(!t)return;if(t==="[DONE]"){lkSeen.done=true;return;}var d;try{d=JSON.parse(t);}catch(_){return;}
    if(d.ingenium){try{lkStatus(d.ingenium);}catch(_){}return;}
    if(d.error){err=(c.provider==="ingenium"&&typeof lkInband==="function")?lkInband(d.error):(d.error.message||"the connection reported an error");return;}
    var lkc=d.choices&&d.choices[0];if(lkc&&lkc.finish_reason)lkSeen.fin=lkc.finish_reason;
    var dl=lkc&&lkc.delta;if(!dl)return;""",
     "R205 the chat reads a lender's status lines, an error inside the stream, and how the stream ended")
edit(r"""  return netFetch(ob+"/chat/completions",{method:"POST",abort:ab,headers:oh,body:JSON.stringify(ocb),onChunk:feedA}).then(function(r){
    if(!r.ok)return r.text().then(function(t){fail(r,t);});
    if(err)throw new Error(err);return got;});}""",
     r"""  return netFetch(ob+"/chat/completions",{method:"POST",abort:ab,headers:oh,body:JSON.stringify(ocb),onChunk:feedA,timeout:c.provider==="ingenium"?600:undefined}).then(function(r){
    if(!r.ok)return r.text().then(function(t){fail(r,t);});
    if(err)throw new Error(err);
    if(c.provider==="ingenium"&&typeof lkTail==="function"&&!(ab&&ab.aborted)){var lkT=lkTail(lkSeen,got);if(lkT){got+=lkT;onToken(lkT);}}
    return got;});}""",
     "R205 a lender is given ten minutes for its first word, and a reply that ended early or at its limit says so")
edit(r"""bot.text=(bot.text?bot.text+"\n\n":"")+"(The connection failed: "+(err&&err.message?err.message:"unknown")+"."+how+")";""",
     r"""var lkE=(state.cloud&&state.cloud.provider==="ingenium"&&typeof lkChatError==="function")?lkChatError(err):null;
      bot.text=(bot.text?bot.text+"\n\n":"")+(lkE&&lkE.whole?"("+lkE.whole+")":"(The connection failed: "+String(lkE?lkE.text:(err&&err.message?err.message:"unknown")).replace(/[.\s]+$/,"")+"."+how+")");""",
     "R205 a failure is said in one sentence, a too-long conversation in plain words")

edit(r"""    ocb.chat_template_kwargs={enable_thinking:!!think};}""",
     r"""    ocb.chat_template_kwargs={enable_thinking:!!think};ocb.ingenium_status=true;}   /* R205: a lender then says how it is doing: waiting, loading, reading */""",
     "R205 a lender is asked to say how it is doing while it makes the first word")

# ---- R206 (Ingenium 6.9.4, 3 November 2026): the switches in the chat's + menu (Research, Web search, Thinking, Scholarly sources
#      first), in Chat and in Code. The owner's words (3 November 2026): "its really hard for the turn the "Research" and the "Web
#      Search" toggles to enable them, they are so hard to select no matter how hard I click". Each switch was a <label> holding a
#      checkbox, inside the row's button: a click on the switch itself reached the button once, then the label passed a second click
#      to its checkbox, which reached the button again, so the setting turned on and straight back off. Only a click on the words
#      worked. The switch is now a plain picture of a switch (a span), so a click anywhere on the row turns it over exactly once; the
#      row says it is a switch and whether it is on (menuitemcheckbox, aria-checked), carries its key (data-k), and keeps the focus
#      after the menu is painted again, so the keyboard can go on from it (rig/t_694_plus_switches.js). ----
edit(r"""function pmItem(menu,icon,label,sub,fn,extra){var b=el("button","pm-item");b.type="button";b.setAttribute("role","menuitem");""",
     r"""function pmItem(menu,icon,label,sub,fn,extra){var b=el("button","pm-item");b.type="button";
  var pmSw=/\beswitch\b/.test(extra||"");b.setAttribute("role",pmSw?"menuitemcheckbox":"menuitem");if(icon)b.setAttribute("data-k",icon);   /* R206 */
  if(pmSw)b.setAttribute("aria-checked",/<input[^>]*\schecked/.test(extra)?"true":"false");""",
     "R206 a row with a switch says it is one, and whether it is on")
edit(r"""  b.onclick=function(e){e.stopPropagation();fn(b);};menu.appendChild(b);return b;}
function pmSwitch(on){return '<label class="eswitch pm-on" aria-hidden="true"><input type="checkbox" tabindex="-1"'+(on?" checked":"")+'><span class="etrack"></span></label>';}""",
     r"""  b.onclick=function(e){e.stopPropagation();e.preventDefault();var k=pmSw&&b.getAttribute("data-k"),host=b.parentNode||menu;fn(b);
    /* R206: the menu is painted afresh after a switch turns; the focus goes back to the same row, so the keyboard can go on
       (host: the menu the row sits in when pressed; a row made apart and then placed, as Scholarly sources first is, was made
       in a holder of its own) */
    if(k&&!b.isConnected&&host&&!host.hidden){var pmRf=function(){var nb=host.querySelector('.pm-item[data-k="'+k+'"]');if(nb){try{nb.focus({preventScroll:true});}catch(_){}return true;}return false;};
      if(!pmRf())setTimeout(function(){if(!host.hidden)pmRf();},0);}};
  menu.appendChild(b);return b;}
function pmSwitch(on){return '<span class="eswitch pm-on" aria-hidden="true"><input type="checkbox" tabindex="-1" style="pointer-events:none"'+(on?" checked":"")+'><span class="etrack"></span></span>';}""",
     "R206 a click on a + menu switch turns it over once (a span, not a label inside a button)")

# ---- R207 (Ingenium 6.9.4, 3 November 2026): sources only when they belong to the reply (modules/r207.js has the rest). The owner's
#      words (3 November 2026): "The scholarly sources all nonsense and keep on showing up with every reply, I want that removed, I
#      only want real and accurate sources and only when they pertain to the reply do I want them cited and provided."
#      Scholarly sources first is off until it is switched on; a scholarly record is kept only when half of the question's words
#      are in its title and abstract, and one at least in its title. ----
edit(r"""function schOn(){var s=state.search||{};return s.scholar!==false;}""",
     r"""function schOn(){var s=state.search||{};return s.scholar===true;}   /* R207: off until it is switched on */""",
     "R207 Scholarly sources first is off until it is switched on")
edit(r"""x.rel=schRel(words,x.title+" "+x.abstract);if(x.rel<0.34&&words.length>=2)return;""",
     r"""x.rel=schRel(words,x.title+" "+x.abstract);if(words.length>=2&&(x.rel<0.5||schRel(words,x.title)===0))return;   /* R207 */""",
     "R207 a scholarly record is kept only when it is about the question")
# ---- R870 (Ingenium 8.70 and Phaistos 3.64, 22 December 2026): a web search that found nothing says why. The owner's words (22 December
#      2026): "Phaistos does not seem to work and go online when I have web search on in the chat pages. To be more specific, when I
#      request anything online it keeps on saying that the web search can't be reached and that no sources were found." Found: when
#      every source failed, the reason each one gave was read from the sorted copy of the web results, which never carries it, so the
#      note always said "no sources were found". The reason is now read from the search's own answer (modules/r452.js has the rest: the
#      app names itself honestly to Wikipedia and DuckDuckGo, and DuckDuckGo is asked the way its own form asks). ----
edit(r"""      if(!all.length)throw new Error([sc.partial,wb.partial].filter(Boolean).join("; ")||"no sources were found");""",
     r"""      if(!all.length)throw new Error([sc.partial,rs[1].partial].filter(Boolean).join("; ")||"no sources were found");   /* R870 */""",
     "R870 a web search that found nothing says why")
# 6.9.4: a document kept on a reply that is only Ingenium's own notice (one made before r1Notice in modules/r101.js) is not shown as a
# document card: her screenshot of 3 November 2026 showed "(This reply was cut off before it began: …)" as a Word and PDF document
# ---- 6.9.5 (3 November 2026): a connected model for Lector and the Career Studio (modules/r108.js has the choice and its words).
#      Her words: "I also want to be able to load and run a connected Cloud model from Claude or GPT and etc, inside of the Career
#      Studio and the Lector page and not just only have the local models as options". Lector's requests (lxAsk) already went to the
#      connection when a computer of hers lent its models; a connection she chooses for Lector (lxUsesCloud) goes the same way. ----
edit(r"""function lxAsk(run,msgs,maxTok,temp,onPiece){
  if(typeof supUsesLink==="function"&&supUsesLink()){var keep=state.thinking,ab=netAbortable(),out0="";_cloudAb=ab;state.thinking=false;LX.cloudAb=ab;""",
     r"""function lxAsk(run,msgs,maxTok,temp,onPiece){
  if((typeof supUsesLink==="function"&&supUsesLink())||(typeof lxUsesCloud==="function"&&lxUsesCloud())){var keep=state.thinking,ab=netAbortable(),out0="";_cloudAb=ab;state.thinking=false;LX.cloudAb=ab;""",
     "6.9.5 Lector reads and writes with the connected model she chose")
edit(r"""doc=docs[0]||(mm.doc&&!mm.live?mm.doc:null)""",
     r"""doc=docs[0]||(mm.doc&&!mm.live&&!(typeof r1Notice==="function"&&r1Notice(mm.text))?mm.doc:null)""",
     "6.9.4 a notice is never shown as a document card")

# ---- 6.11 (4 November 2026): effort, Auto and Ultracode (modules/r215.js, IngEffort). Her words (3 November 2026): "I want the 'Auto'
#      function to be added and for the effort level and Token level to be better regulated", and "I want to be able to select low to
#      Max effort and Ultracode inside of the chats". Effort now means the same on every kind of model: how much it thinks, how long it may
#      write and how many steps it may take; it no longer changes how a model on this device chooses its words (its sampling stays at the
#      maker's settings at every level). Claude is sent the level chosen (before, Thinking off held it at Medium); OpenAI's, OpenRouter's
#      and Gemini's reasoning models are told the effort where their services take it; Ollama thinks at Medium and above; and Enter while a
#      reply is being written queues the message instead of stopping the reply (the stop key still stops it). These edits come after
#      R195's and R205's, which changed the same requests, so they are written against the text those left. ----
edit(r"""var EFF={1:"low",2:"medium",3:"high",4:"xhigh",5:"max"},eff=EFF[(+$("ctlEffort").value)||3]||"high";if(noXhigh&&eff==="xhigh")eff="high";""",
     r"""var EFF={1:"low",2:"medium",3:"high",4:"xhigh",5:"max"},eff=(window.IngEffort&&IngEffort.claudeKey())||EFF[(+$("ctlEffort").value)||3]||"high";if(noXhigh&&eff==="xhigh")eff="high";""",
     "6.11 Claude takes the effort chosen (Ultracode: max)")
edit(r"""if(effOK)body.output_config={effort:withThink?eff:(eff==="low"?"low":"medium")};""",
     r"""if(effOK)body.output_config={effort:eff};""",
     "6.11 Claude's effort is the level chosen, Thinking on or off")
edit(r"""  if(c.provider==="openrouter"){oh["X-Title"]="Ingenium";}
  /* R74: a model lent by another Ingenium answers with its makers' settings, and Thinking is passed on */""",
     r"""  if(c.provider==="openrouter"){oh["X-Title"]="Ingenium";}
  try{if(window.IngEffort)IngEffort.openaiBody(ocb,c.provider,model);}catch(_){}
  /* R74: a model lent by another Ingenium answers with its makers' settings, and Thinking is passed on */""",
     "6.11 OpenAI's, OpenRouter's and Gemini's reasoning models are told the effort")
edit(r"""  return netFetch(ob+"/chat/completions",{method:"POST",abort:ab,headers:oh,body:JSON.stringify(ocb),onChunk:feedA,timeout:c.provider==="ingenium"?600:undefined}).then(function(r){
    if(!r.ok)return r.text().then(function(t){fail(r,t);});""",
     r"""  var sendA=function(){return netFetch(ob+"/chat/completions",{method:"POST",abort:ab,headers:oh,body:JSON.stringify(ocb),onChunk:feedA,timeout:c.provider==="ingenium"?600:undefined}).then(function(r){
    if(!r.ok)return r.text().then(function(t){if((ocb.reasoning_effort||ocb.reasoning)&&!got&&/reason/i.test(t)){delete ocb.reasoning_effort;delete ocb.reasoning;try{IngEffort.refused(c.provider,model);}catch(_){}return sendA();}fail(r,t);});""",
     "6.11 a service that refuses the effort is asked again without it")
edit(r"""    if(c.provider==="ingenium"&&typeof lkTail==="function"&&!(ab&&ab.aborted)){var lkT=lkTail(lkSeen,got);if(lkT){got+=lkT;onToken(lkT);}}
    return got;});}
function cxFetch(""",
     r"""    if(c.provider==="ingenium"&&typeof lkTail==="function"&&!(ab&&ab.aborted)){var lkT=lkTail(lkSeen,got);if(lkT){got+=lkT;onToken(lkT);}}
    return got;});};
  return sendA();}
function cxFetch(""",
     "6.11 the request above, sent through sendA")
edit(r"""if(withThink)body.think=true;""",
     r"""if(withThink)body.think=window.IngEffort?IngEffort.ollamaThink(model):true;""",
     "6.11 Ollama's gpt-oss is told the effort")
edit(r"""    return sendO(think).catch(function(e){if(think&&/think/i.test(String(e.message))&&!got)return sendO(false);throw e;});}""",
     r"""    return sendO(think&&!(window.IngEffort&&IngEffort.levelNow()<=1)).catch(function(e){if(think&&/think/i.test(String(e.message))&&!got)return sendO(false);throw e;});}""",
     "6.11 at Low effort Ollama answers without thinking")
edit(r"""EFFORT_TEMP={1:1.3,2:1.15,3:1,4:0.7,5:0.45};""",
     r"""EFFORT_TEMP={1:1,2:1,3:1,4:1,5:1};""",
     "6.11 effort leaves the maker's sampling as it is")
edit(r"""  var p=Object.assign({},ms||EFFORT_MAP[eff]||EFFORT_MAP[3],base||{});""",
     r"""  var p=Object.assign({},ms||EFFORT_MAP[3],base||{});""",
     "6.11 a model Ingenium does not know keeps one sampling at every effort")
edit(r"""            <div class="effort-note">Higher effort means longer, more thorough replies, but they take more time to produce.</div>""",
     r"""            <div class="effort-note">Effort sets how much the model thinks, how long it may write, and how many steps it may take on a task. Higher effort is more thorough and slower.</div>""",
     "6.11 what effort does, said truly")
edit(r"""$("chatInput").addEventListener("keydown",function(e){if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();if(Engine.status==="busy")chatStop();else sendChat();}});""",
     r"""$("chatInput").addEventListener("keydown",function(e){if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();if(Engine.status==="busy"){try{if(window.IngR215)IngR215.queueFromInput();}catch(_){}}else sendChat();}});""",
     "6.11 Enter while a reply is written queues the message")

# ---- 6.11: the Code and Chat pages ask for a name, and before deleting, in Ingenium's own dialog (ingPrompt and ingAsk), not the
#      browser's grey one. Her picture of 4 November 2026 showed the Mac app's grey "Name this conversation" box over the Code page. ----
edit(r"""   ["Rename",function(){var t=prompt("Name this conversation",chatTitle(c));if(t&&t.trim()){c.title=t.trim().slice(0,120);saveState();ccPaintSide();ccPaintHead();try{paintChatSwitch();}catch(e){}}}],""",
     r"""   ["Rename",function(){Promise.resolve(window.ingPrompt?ingPrompt({title:"Name this conversation",value:chatTitle(c),yes:"Rename"}):prompt("Name this conversation",chatTitle(c))).then(function(t){if(t&&t.trim()){c.title=t.trim().slice(0,120);saveState();ccPaintSide();ccPaintHead();try{paintChatSwitch();}catch(e){}}});}],""",
     "6.11 rename a conversation in Ingenium's own dialog")
edit(r"""   ["Delete",function(){if(!confirm("Delete \""+chatTitle(c)+"\"? This cannot be undone."))return;state.chats=state.chats.filter(function(x){return x!==c;});
     if(state.activeChat===c.id){state.activeChat=null;ccEnter(CC.mode||"chat");}else{saveState();ccPaintSide();}}]].forEach(""",
     r"""   ["Delete",function(){Promise.resolve(window.ingAsk?ingAsk({title:"Delete \u201c"+chatTitle(c)+"\u201d?",text:"This cannot be undone.",yes:"Delete it",danger:true}):confirm("Delete \""+chatTitle(c)+"\"? This cannot be undone.")).then(function(ok){if(!ok)return;state.chats=state.chats.filter(function(x){return x!==c;});
     if(state.activeChat===c.id){state.activeChat=null;ccEnter(CC.mode||"chat");}else{saveState();ccPaintSide();}});}]].forEach(""",
     "6.11 delete a conversation after Ingenium's own question")
edit(r"""t.onclick=function(){var c=curChat();var v=prompt("Name this conversation",chatTitle(c));if(v&&v.trim()){c.title=v.trim().slice(0,120);saveState();ccPaintHead();ccPaintSide();}};""",
     r"""t.onclick=function(){var c=curChat();Promise.resolve(window.ingPrompt?ingPrompt({title:"Name this conversation",value:chatTitle(c),yes:"Rename"}):prompt("Name this conversation",chatTitle(c))).then(function(v){if(v&&v.trim()){c.title=v.trim().slice(0,120);saveState();ccPaintHead();ccPaintSide();}});};""",
     "6.11 rename from the title in Ingenium's own dialog")
edit(r"""if(a==="new"){var nm=prompt("Name your new app","My new app");if(!nm)return;closeModal();ccMakeProject(nm.trim().slice(0,80),[{name:"index.html",text:CC_BLANK.replace(/My new app/g,esc(nm.trim().slice(0,80)))}],"index.html").then(ccNewSession);}""",
     r"""if(a==="new"){closeModal();Promise.resolve(window.ingPrompt?ingPrompt({title:"Name your new app",value:"My new app",yes:"Make it"}):prompt("Name your new app","My new app")).then(function(nm){if(!nm||!nm.trim())return;ccMakeProject(nm.trim().slice(0,80),[{name:"index.html",text:CC_BLANK.replace(/My new app/g,esc(nm.trim().slice(0,80)))}],"index.html").then(ccNewSession);});}""",
     "6.11 a new app is named in Ingenium's own dialog")

# ---- 6.11.1: the last of the browser's grey boxes in the page itself, asked in Ingenium's own dialog (modules/r216.js) ----
edit(r"""      if(!confirm("Restore the desk from "+(new Date(x.when||0)).toLocaleString()+" ("+x.chats+" conversations)? Your current desk is kept as a copy first."))return;
      b.disabled=true;b.textContent="Restoring…";""",
     r"""      ingConfirm("Restore the desk from "+(new Date(x.when||0)).toLocaleString()+" ("+x.chats+" conversations)? Your current desk is kept as a copy first.",function(){
      b.disabled=true;b.textContent="Restoring…";""",
     "6.11.1 restoring an earlier desk asks in Ingenium's own dialog")
edit(r"""        Promise.resolve().then(function(){return a.save_state(raw);}).then(function(){window.name="desk-adopted";location.reload();});});};});},""",
     r"""        Promise.resolve().then(function(){return a.save_state(raw);}).then(function(){window.name="desk-adopted";location.reload();});});},{yes:"Restore it",danger:false});};});},""",
     "6.11.1 the restore's end, inside its question")
# ---- R850 (Ingenium 8.50, 14 December 2026): a sealed desk among the earlier desks is told as one. It used to show as "0 conversations,
#      0 messages" with no titles (its body is sealed), so a desk sealed under an earlier sign-in could not be recognised there. The
#      computer app now reads its clear header (its counts, and the sign-in it is sealed with: ingenium_app.py, _desk_sealed_head), and
#      restoring one says that the sign-in opens it. ----
edit("""      return '<div class="desk-item"><div><b>'+esc(when)+'</b> <span class="small muted">'+esc(kind)+'</span><br>""",
     """      if(x.sealed){var lmd=new Date(+x.lockMade||0);kind+=", sealed with the sign-in "+(x.lockUser?"of "+x.lockUser+" ":"")+"set up on "+(isNaN(lmd)||!x.lockMade?"an earlier day":lmd.toLocaleDateString(undefined,{day:"numeric",month:"long",year:"numeric"}))+": that sign-in\u2019s password, its ten words or its recovery key file open it";}\n"""
     """      return '<div class="desk-item"><div><b>'+esc(when)+'</b> <span class="small muted">'+esc(kind)+'</span><br>""",
     "R850 a sealed earlier desk is told as one, with its sign-in")
edit(r"""      ingConfirm("Restore the desk from "+(new Date(x.when||0)).toLocaleString()+" ("+x.chats+" conversations)? Your current desk is kept as a copy first.",function(){""",
     r"""      ingConfirm((x.sealed?"Restore the sealed desk from ":"Restore the desk from ")+(new Date(x.when||0)).toLocaleString()+" ("+x.chats+" conversations)?"+(x.sealed?" Ingenium starts again at its sign-in: that sign-in’s password, its ten words or its recovery key file open it.":"")+" Your current desk is kept as a copy first.",function(){""",
     "R850 restoring a sealed earlier desk says the sign-in opens it")

# ---- 6.11.2: one rule for keeping her place in a conversation. While a reply is written, the newest words are followed when she is
#      within 80 points of the end; a full redraw used 240, so between the two the view could be pulled down by one and left by the
#      other, back and forth (her report of 4 November 2026: "the chat inside of the panel keeps on glitching back and forth"). ----
edit(r"""    try{if(c&&c===CP.lastChat&&me===CP.lastMe&&far>240)sc.scrollTop=top;CP.lastChat=c;CP.lastMe=me;if(CP.place)CP.place();}catch(e){}""",
     r"""    try{if(c&&c===CP.lastChat&&me===CP.lastMe&&far>=80)sc.scrollTop=top;CP.lastChat=c;CP.lastMe=me;if(CP.place)CP.place();}catch(e){}""",
     "6.11.2 one threshold for keeping her place")

# ---- 6.12 (4 November 2026): Blend with her connected models (modules/r218.js). A request from Blend names its own connection and its
#      own settings on the request itself (ab.conn, ab.maxTok, ab.think, ab.effort), so a blend can ask Claude, GPT and Ollama at the
#      same time without switching the chat's model, and a chat reply sent meanwhile goes on with the chat's own connection. A request
#      without them is unchanged. The model's own limits that Ingenium learned for the chat's model are not applied to another model. ----
edit('function cloudChat(messages,onToken,onThink,ab){\n  var c=state.cloud||{}; var base=',
     'function cloudChat(messages,onToken,onThink,ab){\n  var c=(ab&&ab.conn)||state.cloud||{}; var base=',
     "6.12 a request may name its own connection")
edit('var model=c.model||"", key=c.key||"", maxTok=(+$("ctlTokens").value)||1024, think=thinkOn();',
     'var model=c.model||"", key=c.key||"", maxTok=(ab&&+ab.maxTok)||(+$("ctlTokens").value)||1024, think=(ab&&typeof ab.think==="boolean")?ab.think:thinkOn();',
     "6.12 a request may name its own reply room and thinking")
edit('eff=(window.IngEffort&&IngEffort.claudeKey())||EFF[(+$("ctlEffort").value)||3]||"high";',
     'eff=(ab&&ab.effort&&EFF[ab.effort])||(window.IngEffort&&IngEffort.claudeKey())||EFF[(+$("ctlEffort").value)||3]||"high";',
     "6.12 a request may name its own effort (Claude)")
edit('max_tokens:(typeof ingReplyCap==="function"?ingReplyCap(maxTok,modern):(modern?Math.max(maxTok,32000):Math.max(maxTok,4096))),messages:msgs,stream:true}',
     'max_tokens:(ab&&ab.conn?(modern?Math.max(maxTok,16000):Math.max(maxTok,4096)):(typeof ingReplyCap==="function"?ingReplyCap(maxTok,modern):(modern?Math.max(maxTok,32000):Math.max(maxTok,4096)))),messages:msgs,stream:true}',
     "6.12 a request on its own connection is not given the chat model's limits (Claude)")
edit('options:{num_predict:replyTokens(),num_ctx:typeof ingCloudWindow==="function"?ingCloudWindow():32768}};if(withThink)body.think=window.IngEffort?IngEffort.ollamaThink(model):true;',
     'options:{num_predict:(ab&&+ab.maxTok)||replyTokens(),num_ctx:(ab&&ab.conn)?16384:(typeof ingCloudWindow==="function"?ingCloudWindow():32768)}};if(withThink)body.think=window.IngEffort?IngEffort.ollamaThink(model,ab&&ab.effort):true;',
     "6.12 a request may name its own reply room and effort (Ollama)")
edit('return sendO(think&&!(window.IngEffort&&IngEffort.levelNow()<=1))',
     'return sendO(think&&!((ab&&ab.effort)?ab.effort<=1:(window.IngEffort&&IngEffort.levelNow()<=1)))',
     "6.12 Low effort on its own request answers without thinking (Ollama)")
edit('var ocb={model:model,messages:msgs,stream:true},cap=replyTokens();',
     'var ocb={model:model,messages:msgs,stream:true},cap=(ab&&+ab.maxTok)||replyTokens();',
     "6.12 a request may name its own reply room (OpenAI form)")
edit('if(!cxLocal(c.provider,ob))cap=typeof ingRemoteCap==="function"?ingRemoteCap(cap):Math.max(cap,16000);',
     'if(!cxLocal(c.provider,ob)&&!(ab&&ab.conn))cap=typeof ingRemoteCap==="function"?ingRemoteCap(cap):Math.max(cap,16000);',
     "6.12 a request on its own connection is not given the chat model's limits (OpenAI form)")
edit('try{if(window.IngEffort)IngEffort.openaiBody(ocb,c.provider,model);}catch(_){}',
     'try{if(window.IngEffort)IngEffort.openaiBody(ocb,c.provider,model,ab&&ab.effort);}catch(_){}',
     "6.12 a request may name its own effort (OpenAI form)")
edit('{page:"blend",sel:"#blendPick",t:"Blend",b:"Ask several models at once, weigh them, and save the mix as a house of your own."}',
     '{page:"blend",sel:"#blendPick",t:"Blend",b:"Ask several models, on this device and connected, choose how hard they work, see how the answer was reached, and save the mix as a house of your own."}',
     "6.12 the tour's Blend step says what Blend does now")

# ---- 6.14 (4 November 2026): connectors (modules/r220.js) speak MCP over HTTP, where a server that keeps a session names it in a
#      response header (Mcp-Session-Id) and wants it back. netFetch gave its callers the status, the words and the content type only;
#      it now gives the response's headers too: the browser's own when the page asks directly, and through the computer app's relay
#      the two it passes back (X-Upstream-..., desktop/app_mcp_614.py). Every caller that did not read them is unchanged. ----
edit('      return netReadBody(r,o.onChunk,ab).then(function(t){return netResult(st,t,ct);});});',
     '      return netReadBody(r,o.onChunk,ab).then(function(t){var x=netResult(st,t,ct);x.headers={get:function(n){return r.headers.get("X-Upstream-"+n);}};return x;});});',
     "6.14 a response's headers through the relay")
edit('return fetch(url,init).then(function(r){var ct=r.headers.get("Content-Type")||"";return netReadBody(r,o.onChunk,ab).then(function(t){return netResult(r.status,t,ct);});},',
     'return fetch(url,init).then(function(r){var ct=r.headers.get("Content-Type")||"";return netReadBody(r,o.onChunk,ab).then(function(t){var x=netResult(r.status,t,ct);x.headers=r.headers;return x;});},',
     "6.14 a response's headers when the page asks directly")

# ---- 6.17 (4 November 2026): effort wherever a model is chosen (modules/r225.js). Her words (3 November 2026): "I want to be able to
#      select low to Max effort and Ultracode inside of the chats and everywhere a model can be selected to run a task or do work inside
#      of Ingenium." Lector, the Career Studio and Folders ask through lxAsk, which r126 (the recipe) and r148 (the guard against writing
#      that repeats itself) wrap; the effort is put on the request here, at the bottom, so every wrapper keeps working: through a
#      connection, its level, its thinking and its room; on this device, its thinking and its thinking room. With r225 absent, nothing
#      changes. ----
edit(r"""{var keep=state.thinking,ab=netAbortable(),out0="";_cloudAb=ab;state.thinking=false;LX.cloudAb=ab;""",
     r"""{var keep=state.thinking,ab=netAbortable(),out0="";_cloudAb=ab;state.thinking=false;LX.cloudAb=ab;try{if(window.IngWriteEffort)IngWriteEffort.onCloud(ab,msgs);}catch(_e){}""",
     "6.17 Lector's request through a connection carries its effort")
edit(r"""var out="",params=Object.assign({},modelSampling(m,3,false)||EFFORT_MAP[3],{max_tokens:maxTok,temperature:temp,thinking:false});""",
     r"""var out="",params=Object.assign({},modelSampling(m,3,false)||EFFORT_MAP[3],{max_tokens:maxTok,temperature:temp,thinking:false});try{if(window.IngWriteEffort)IngWriteEffort.onLocal(params,m,msgs);}catch(_e){}""",
     "6.17 Lector's request on this device carries its effort")


# ---- 6.21 (5 November 2026): Copy from the right-click panel reaches other apps. Her words: "I think there is a bug on right click
#      copy/paste panel because I kept on trying to copy this prompt that I typed in Ingenium's sticky notes to Claude's chat text box
#      and no matter what I tried it would not work properly, I had to use the keyboard's shortcuts". The panel (ing-editmenu) read the
#      selection again when Copy was pressed, and a press on a key of the panel can take the selection out of a note first; and its
#      copy went through the app's bridge after the press had ended, where a web view may refuse the browser's own way back. Now the
#      words selected are kept as the panel opens, a press on the panel never moves the selection, and Copy (and Cut, and Copy the
#      whole field) first copies inside the press itself, the way Command+C and Ctrl+C do, which every system clipboard takes; the
#      bridge and the browser's clipboard stay as the second and third ways. ----
edit("""  var savedRange=null;
  function doPaste(){""",
     """  var savedRange=null, savedText='', openSelText='';
  function liveSel(){ try{ return String(window.getSelection()||''); }catch(e){ return ''; } }
  function keepSel(){ try{ if(!target||target.tagName==='TEXTAREA'||target.tagName==='INPUT'||selectionText(target)||!savedRange) return; target.focus(); var sl=window.getSelection(); sl.removeAllRanges(); sl.addRange(savedRange); }catch(e){} }
  function nativeCopy(txt){
    var ok=false, ae=document.activeElement, sl=null, rg=null, ss=null, se=null;
    try{ sl=window.getSelection(); if(sl&&sl.rangeCount) rg=sl.getRangeAt(0).cloneRange(); }catch(e){}
    try{ if(ae&&(ae.tagName==='TEXTAREA'||ae.tagName==='INPUT')&&typeof ae.selectionStart==='number'){ ss=ae.selectionStart; se=ae.selectionEnd; } }catch(e){}
    var ta=document.createElement('textarea'); ta.value=txt; ta.setAttribute('readonly',''); ta.setAttribute('aria-hidden','true'); ta.tabIndex=-1;
    ta.style.cssText='position:fixed;left:-9999px;top:0;width:2px;height:2px;opacity:0;pointer-events:none';
    try{ document.body.appendChild(ta); ta.focus(); ta.select(); try{ ta.setSelectionRange(0,txt.length); }catch(e){} ok=document.execCommand('copy'); }catch(e){ ok=false; }
    try{ ta.remove(); }catch(e){}
    try{ if(ae&&ae.focus&&ae!==document.body) ae.focus({preventScroll:true}); if(ss!=null){ ae.setSelectionRange(ss,se); } else if(rg&&sl){ sl.removeAllRanges(); sl.addRange(rg); } }catch(e){}
    return !!ok;
  }
  function doPaste(){""", "6.21 the panel keeps the words selected and copies inside the press")
edit("""  function copyText(txt, after){
    var w=clipFn('__ingClipWrite');
    if(w){""",
     """  function copyText(txt, after){
    var w=clipFn('__ingClipWrite');
    if(nativeCopy(txt)){ try{ window.__ingLastCopy={how:'press',n:txt.length}; }catch(e){} }
    else if(w){""", "6.21 Copy first inside the press, then through the app")
edit("""    close(); target=t; savedRange=null;
    try{ var sl=window.getSelection(); if(sl&&sl.rangeCount&&t&&t.contains&&t.contains(sl.anchorNode)) savedRange=sl.getRangeAt(0).cloneRange(); }catch(e){}""",
     """    close(); target=t; savedRange=null; savedText='';
    try{ var sl=window.getSelection(); if(sl&&sl.rangeCount&&t&&t.contains&&t.contains(sl.anchorNode)) savedRange=sl.getRangeAt(0).cloneRange(); }catch(e){}
    try{ savedText=selectionText(t); }catch(e){}""", "6.21 the words selected, kept as the panel opens")
edit("""{label:'Cut', hint:key('X'), act:function(){ var t=selectionText(target); if(t) copyText(t,'cut'); }, needSel:true},""",
     """{label:'Cut', hint:key('X'), act:function(){ keepSel(); var t=selectionText(target)||savedText; if(t) copyText(t,'cut'); }, needSel:true},""",
     "6.21 Cut takes the words kept")
edit("""{label:'Copy', hint:key('C'), act:function(){ var t=selectionText(target); if(t) copyText(t); }, needSel:true},""",
     """{label:'Copy', hint:key('C'), act:function(){ var t=selectionText(target)||savedText; if(t) copyText(t); }, needSel:true},""",
     "6.21 Copy takes the words kept")
edit("""var tx=''; try{ tx=String(window.getSelection()||''); }catch(e){} if(tx) copyText(tx);""",
     """var tx=liveSel()||openSelText; if(tx) copyText(tx);""", "6.21 Copy of a selection outside a field takes the words kept", 2)
edit("""  function openSel(x,y,t){
    close(); target=t;""", """  function openSel(x,y,t){
    close(); target=t; openSelText=liveSel();""", "6.21 the selection kept as the selection panel opens")
edit("""  function openMsg(x,y,t,mt){
    close(); target=t;""", """  function openMsg(x,y,t,mt){
    close(); target=t; openSelText=liveSel();""", "6.21 the selection kept as a message's panel opens")
edit("""    menu.querySelectorAll('button').forEach(function(b){
      b.style.cssText='display:flex;align-items:center;gap:10px;width:100%;box-sizing:border-box;'""",
     """    menu.querySelectorAll('button').forEach(function(b){
      b.onmousedown=function(ev){ ev.preventDefault(); };
      b.style.cssText='display:flex;align-items:center;gap:10px;width:100%;box-sizing:border-box;'""",
     "6.21 a press on the panel never moves the selection")

edit("""    function copyText(txt){var f=clipFn("__ingClipWrite");
      if(f){""", """    function copyText(txt){var f=clipFn("__ingClipWrite");
      try{var ta0=document.createElement("textarea");ta0.value=txt;ta0.setAttribute("readonly","");ta0.style.cssText="position:fixed;left:-9999px;top:0;opacity:0";document.body.appendChild(ta0);ta0.select();var ok0=document.execCommand("copy");ta0.remove();if(ok0)return;}catch(e){}
      if(f){""", "6.21 the touch panel's Copy whole note copies inside the press too")


# ---- 6.22 (5 November 2026): the model's reasoning reaches the Career Studio (modules/r188.js). Her words: "Instead of seeing a blank
#      canvas, I want to see the model's thinking on the Applications tab of the Career Studio. I want to be able to see the process and
#      the thought process and rationale of the models when it is reading the postings against my profile". lxAsk (the ask path Lector,
#      the Career Studio and Folders share) let a model's reasoning go, on this device and through a connection; it now hands it to
#      LX.onThink when someone has set one (the studio does, for each request, and clears it after). Nothing else changes. ----
edit("""Engine.setStatus("busy");LX.inFlight=true;
    return Engine.generate({messages:msgs,params:params,onToken:function(t){out+=t;if(onPiece)onPiece(out);},onThink:function(){}})""",
     """Engine.setStatus("busy");LX.inFlight=true;
    return Engine.generate({messages:msgs,params:params,onToken:function(t){out+=t;if(onPiece)onPiece(out);},onThink:function(t){try{if(t&&typeof LX.onThink==="function")LX.onThink(t);}catch(_e){}}})""",
     "6.22 lxAsk hands the reasoning on, on this device")
edit("""return cloudChat(msgs,function(t){out0+=t;if(onPiece)onPiece(out0);},function(){},ab);})""",
     """return cloudChat(msgs,function(t){out0+=t;if(onPiece)onPiece(out0);},function(t){try{if(t&&typeof LX.onThink==="function")LX.onThink(t);}catch(_e){}},ab);})""",
     "6.22 lxAsk hands the reasoning on, through a connection")


# ---- 6.24 (5 November 2026): Stop stops. Her words: "there is a bug on the "Stop" button inside of the Career Studio, I keep on pressing
#      it over and over again to stop a reading but it does not stop and I have had to close and force quit the app". The engines answer a
#      stop by handing back the words so far, as if the reply had ended, so the layers around lxAsk (Ultra's check, the guard against
#      repetition) asked again with the same request. A request marked stopped (the studio's Stop marks its own) is refused at once, so
#      no layer can ask again for it; every other request (Lector, Folders) is untouched. ----
edit("""function lxAsk(run,msgs,maxTok,temp,onPiece){
""", """function lxAsk(run,msgs,maxTok,temp,onPiece){if(run&&run.__stopped)return Promise.reject(new Error("stopped"));
""", "6.24 lxAsk refuses a request marked stopped")

# ---- 6.25 (5 November 2026): Ingenium in its own words. Her words: "There is a lot of mention of Claude on the Plan and session panel
#      of the Coding chat, please remove them unless it is referring to a function that connects to Claude. I want for Ingenium's pages
#      and chatrooms to have their own identities". Two of the comparisons were in the 3.12 base: the Projects card and the card of
#      Ingenium's own instructions. The others are in modules r219, r220, r222 and r223. Names stay where Ingenium really connects to
#      a service or reads its files (a Claude connection, a Claude export, GitHub, Ollama). ----
edit(r"""every conversation in it shares, the way Claude\'s projects do. They stay on this device.""",
     r"""every conversation in it shares. They stay on this device.""",
     "6.25 the Projects card in Ingenium's own words")
edit("""Every model in Ingenium starts each chat with Ingenium's own instructions and its ten rules, the way Claude has its own. Below them come yours""",
     """Every model in Ingenium starts each chat with Ingenium's own instructions and its ten rules. Below them come yours""",
     "6.25 Ingenium's own instructions in its own words")

# ---- 6.27 (5 November 2026): what each edition carries, asked in one place (build/editions.py says it; modules/r231.js and the
#      cards of Settings ask it). Her words: "The Ingenium edition that will be made available to the public and participants and even
#      friends and family will only have the Home, Chat, Code, Folders, Focus, Models, Blend, Build, No apps, and the Guide and Settings
#      page without the Author Studio and its functions. The Lector, Career and Fabrica page as well as the Author Studio and the rename
#      Ingenium and Author key function are only reserved for my master edition and the "Full" edition with some limitations".
#      7.49 made "desk" the master's alone; 7.74 (24 November 2026) gives it back to the full edition, at her answer "Back in the Full
#      edition" (build/editions.py, carries_desk). ----
edit('var ING_EDITION="master";\n',
     'var ING_EDITION="master";\nvar ING_HAS=function(p){var e=ING_EDITION;if(p==="author"||p==="rename"||p==="ownerkey")return e==="master";'
     'if(p==="fabrica"||p==="desk"||p==="lector"||p==="career")return e==="master"||e==="full";return true;};\n',
     "6.27 what each edition carries (7.74: the five apps of the Desk in the master and full editions again)")

# ---- R331 (Ingenium 7.44, 19 November 2026): local profiles (boot/profiles_boot.js, modules/r331.js, desktop/app_profiles_744.py). Her
#      words, on the live preview she approved ("I approve of the preview ... Just add it to the damn app and let's move on. Put the drop down
#      menu of version 3 of the preview"): a profile key beside the seal, the owner deciding for each profile whether it needs a password,
#      each person's things kept apart, the models shared. 1. The boot script is the first script of the page, before anything reads a
#      store: in another person's profile every store the page names is that profile's own. 2. In another person's profile the master
#      copy is the full edition, as she defined it for another person (her partner's gift): Lector, Vocatio and Fabrica, but not the Author
#      Studio, her owner key, her rules, her terms or her built-in apps. ----
_PBOOT = open(os.path.join(HERE, "boot", "profiles_boot.js"), encoding="utf-8").read().strip()
if "</script" in _PBOOT.lower() or "<!--" in _PBOOT:
    sys.exit("boot/profiles_boot.js: it must not hold </script or <!--")
edit('<head>\n<meta charset="utf-8">\n<script>(function(){try{var m=window.IngeniumNativeMsg',
     '<head>\n<meta charset="utf-8">\n<script id="ing-profiles-boot">' + _PBOOT + '</script>\n<script>(function(){try{var m=window.IngeniumNativeMsg',
     "R331 local profiles: each profile's stores its own, before any script reads one")
edit('var ING_EDITION="master";\nvar ING_HAS=',
     'var ING_EDITION="master";\nif(window.__ingGuest&&ING_EDITION==="master")ING_EDITION="full";  /* R331: another person\'s profile is the full edition */\nvar ING_HAS=',
     "R331 another person's profile in the master copy is the full edition")

# ---- 7.46 (19 November 2026): the chat's + menu, One of your apps, names her apps only in her own profile of the master edition. Her
#      words: "none of my apps (Ingenium included) should be coming up on there unless I upload them on there ... the same for the chat
#      pages". With nothing kept yet, another person's profile (the full edition, R331) says how to add one; editions.py takes the
#      master's words out of the other editions' page altogether ----
edit('n?(n+" kept on this device"):"Carpe Diem, the Forge, Inkwell, Ingenium"',
     'n?(n+" kept on this device"):(ING_EDITION==="master"?"Carpe Diem, the Forge, Inkwell, Ingenium":"None kept yet: add yours in Lector")',
     "7.46 the + menu's One of your apps names her apps in her own profile only")

# ---- 6.32 (6 November 2026): the app library sealed with the lock. Her words: "I want you to encrypt Ingenium and everything inside
#      of it." With the lock on (modules/r197.js), a page kept in the library's store (IndexedDB ingenium_apps) is sealed as bytes
#      before it is written (while the page is locked, the write waits for the sign-in), and opened as it is read; a plain page and a
#      sealed one are both read, so a library kept before the lock (or before 6.32) reads as it did until the lock seals it. The copy
#      on a computer app's disk already went through the lock. ----
edit("""function libPut(id,u8,text){/* a view into the whole zip would store the whole zip: keep only its own bytes */""",
     """function libSeal(id,u8){try{if(window.IngLock&&typeof IngLock.sealFor==="function")return IngLock.sealFor("ingenium_apps","b",id,u8);}catch(e){}return Promise.resolve(u8);}
function libOpen(v){try{if(v&&window.IngLock&&typeof IngLock.isRecEnv==="function"&&IngLock.isRecEnv(v))return IngLock.openRec("ingenium_apps","b",v);}catch(e){}return Promise.resolve(v);}
function libPut(id,u8,text){/* a view into the whole zip would store the whole zip: keep only its own bytes */""",
     "6.32 the app library seals and opens through the lock")
edit("""  var p1=libTx("readwrite",function(s){return s.put(u8,id);}).then(function(){return true;},function(){return false;});""",
     """  var p1=libSeal(id,u8).then(function(v){return libTx("readwrite",function(s){return s.put(v,id);});}).then(function(){return true;},function(){return false;});""",
     "6.32 a page put in the library is sealed first")
edit("""  return libTx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(function(b){
    if(b){return new TextDecoder().decode(b instanceof Uint8Array?b:new Uint8Array(b));}""",
     """  return libTx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(libOpen).then(function(b){
    if(b){return new TextDecoder().decode(b instanceof Uint8Array?b:new Uint8Array(b));}""",
     "6.32 a page read from the library is opened")
edit("""var u8=new TextEncoder().encode(r.text);libTx("readwrite",function(s){return s.put(u8,id);}).catch(function(){});return r.text;}""",
     """var u8=new TextEncoder().encode(r.text);libSeal(id,u8).then(function(v){return libTx("readwrite",function(s){return s.put(v,id);});}).catch(function(){});return r.text;}""",
     "6.32 a page brought back from the disk copy is sealed as it is kept")

# ---- 8.39 (7 December 2026): the heat of a version's first opening. Her words (7 December 2026): "As soon as I opened Ingenium, it
#      started lagging and freezing inside of the app even when I am typing and my macbook's fan is just on full blast ... fix it at the
#      root". Each app Ingenium carries was written twice as it was kept: into the page's store, and its whole text through the computer
#      app's bridge to the disk (Phaistos alone 62 MB; some 170 MB for each new version). And a copy missing from the page's store was
#      read back whole through the bridge, only to learn that it was there. An app the page carries needs no second copy, since the page
#      can always keep it again; so a text given as a function (modules/r120.js gives one for the apps the page carries and for its own
#      copy) is made, and written to the disk, only when the page's store would not keep it, and the same app again is checked by its
#      count in the store, never by reading it back. A text given as it is (an app she adds) is written to both, as before. ----
edit("""  var a=libShell(),p2=a?Promise.resolve().then(function(){return a.big_put(id,text);}).then(function(r){return !!(r&&r.ok!==false);},function(){return false;}):Promise.resolve(false);""",
     """  var a=libShell();if(typeof text==="function"){var lazy=text;return p1.then(function(ok){if(ok)return true;
    return (a?Promise.resolve().then(function(){return a.big_put(id,lazy());}).then(function(r){return !!(r&&r.ok!==false);},function(){return false;}):Promise.resolve(false))
      .then(function(ok2){if(!ok2)throw new Error("this device would not keep it (its storage is full or switched off)");return true;});});}
  var p2=a?Promise.resolve().then(function(){return a.big_put(id,text);}).then(function(r){return !!(r&&r.ok!==false);},function(){return false;}):Promise.resolve(false);""",
     "8.39 an app the page carries goes through the bridge to the disk only when the page's store would not keep it")
edit("""  if(cur&&cur.sha256===meta.sha256)return libText(key).then(""",
     """  if(cur&&cur.sha256===meta.sha256&&typeof text==="function")return libTx("readonly",function(s){return s.count(cur.ref);})
    .then(function(n){return n>0?"same":libPut(cur.ref,u8,text).then(function(){return "kept";});},function(){return libPut(cur.ref,u8,text).then(function(){return "kept";});});
  if(cur&&cur.sha256===meta.sha256)return libText(key).then(""",
     "8.39 the same app again, when the page carries it, is checked by its count in the store, never read back through the bridge")

# ---- 8.78 (24 December 2026): an app over 96 MB is kept in parts. A browser built on Chromium refuses to store one value over
#      133,169,152 bytes ("The serialized keys and/or value are too large", measured with Chromium 158: 100 MB kept, 130 MB refused),
#      and Phaistos's page is some 147 MB. Where no computer app's bridge takes it to the disk (the Android and Fire tablet apps), the
#      library could not keep it at all. Such a page is now kept as parts of 16 MB, under its own name and "#part-001" on, each sealed
#      with the lock as any page is (16 MB sealed is 16 MB: the lock adds no base64), and then a short record under its own name saying
#      how many parts make it. That record is written last and taken away first, so a page the store counts (8.39 above) is a page
#      whole in the store. A page of 96 MB or less is kept as one record, as before, and both kinds are read. The modules that read the
#      store directly read through libBytes (r187, r253, r352), and the storage card and backups know the parts (r142, r143). ----
edit("""function libPut(id,u8,text){/* a view into the whole zip would store the whole zip: keep only its own bytes */""",
     """var LIB_ONE=100663296,LIB_PART=16777216,LIB_MARK="\\u0000ing-parts\\u0000";
function libPartKey(id,i){return id+"#part-"+("00"+(i+1)).slice(-3);}
function libPartsRange(id){return IDBKeyRange.bound(id+"#part-",id+"#part-\\uffff");}
function libPartsText(t){return typeof t==="string"&&t.charCodeAt(0)===0&&t.slice(0,LIB_MARK.length)===LIB_MARK;}
/* the record that stands for a page kept in parts: {v,n,size,part}, or null for any other record */
function libPartsInfo(b){var u=b instanceof Uint8Array?b:(b instanceof ArrayBuffer?new Uint8Array(b):null);if(!u||u.length<=LIB_MARK.length||u.length>4096||u[0]!==0)return null;
  try{var t=new TextDecoder().decode(u);if(!libPartsText(t))return null;var o=JSON.parse(t.slice(LIB_MARK.length));return o&&o.n>0&&o.size>0?o:null;}catch(e){return null;}}
/* keeps a page's bytes in the store: one record, or its parts and then the record that names them */
function libStore(id,u8){
  if(u8.byteLength<=LIB_ONE)return libSeal(id,u8).then(function(v){return libTx("readwrite",function(s){try{s.delete(libPartsRange(id));}catch(e){}return s.put(v,id);});});
  var n=Math.ceil(u8.byteLength/LIB_PART),i=0,mark=new TextEncoder().encode(LIB_MARK+JSON.stringify({v:1,n:n,size:u8.byteLength,part:LIB_PART}));
  function next(){if(i>=n)return Promise.resolve();var k=libPartKey(id,i),part=u8.slice(i*LIB_PART,Math.min(u8.byteLength,(i+1)*LIB_PART));i++;
    return libSeal(k,part).then(function(v){return libTx("readwrite",function(s){return s.put(v,k);});}).then(next);}
  return libTx("readwrite",function(s){s.delete(id);try{s.delete(libPartsRange(id));}catch(e){}}).then(next)
    .then(function(){return libSeal(id,mark);}).then(function(v){return libTx("readwrite",function(s){return s.put(v,id);});});}
/* a page's bytes from the store, opened, its parts joined; null when it is not there whole */
function libBytes(id){return libTx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(libOpen).then(function(b){
  if(!b)return null;var u=b instanceof Uint8Array?b:new Uint8Array(b),o=libPartsInfo(u);if(!o)return u;
  var out;try{out=new Uint8Array(o.size);}catch(e){return null;}var at=0,i=0;
  function next(){if(i>=o.n)return at===o.size?out:null;var k=libPartKey(id,i++);
    return libTx("readonly",function(s){return s.get(k);}).catch(function(){return null;}).then(libOpen).then(function(p){
      var q=p instanceof Uint8Array?p:(p instanceof ArrayBuffer?new Uint8Array(p):null);if(!q||at+q.length>o.size)return null;out.set(q,at);at+=q.length;return next();});}
  return next();});}
function libPut(id,u8,text){/* a view into the whole zip would store the whole zip: keep only its own bytes */""",
     "8.78 a page over 96 MB is kept in parts: the helpers")
edit("""  var p1=libSeal(id,u8).then(function(v){return libTx("readwrite",function(s){return s.put(v,id);});}).then(function(){return true;},function(){return false;});""",
     """  var p1=libStore(id,u8).then(function(){return true;},function(){return false;});""",
     "8.78 a page put in the library is kept in parts when it is over 96 MB")
edit("""function libDel(id){if(!id)return;libTx("readwrite",function(s){return s.delete(id);}).catch(function(){});""",
     """function libDel(id){if(!id)return;libTx("readwrite",function(s){try{s.delete(libPartsRange(id));}catch(e){}return s.delete(id);}).catch(function(){});""",
     "8.78 a page taken out of the library goes with its parts")
edit("""  return libTx("readonly",function(s){return s.get(id);}).catch(function(){return null;}).then(libOpen).then(function(b){
    if(b){return new TextDecoder().decode(b instanceof Uint8Array?b:new Uint8Array(b));}""",
     """  return libBytes(id).then(function(b){
    if(b){return new TextDecoder().decode(b);}""",
     "8.78 a page read from the library joins its parts")
edit("""      var u8=new TextEncoder().encode(r.text);libSeal(id,u8).then(function(v){return libTx("readwrite",function(s){return s.put(v,id);});}).catch(function(){});return r.text;}""",
     """      if(libPartsText(r.text))return null;var u8=new TextEncoder().encode(r.text);libStore(id,u8).catch(function(){});return r.text;}""",
     "8.78 a page brought back from the disk copy is kept in parts when it is over 96 MB")

# ---- 6.33 (6 November 2026): Reset everything leaves nothing of the earlier desk behind. Found by rig/t_700d_lock_backup.js, which
#      failed once in a full sweep: a seal of the desk still on its way when Reset was pressed was written after the reset had removed
#      the desk, and the lock record came back from the sealed desk's head, so the fresh copy opened to the sign-in. rig/t_633_reset.js
#      makes that moment certain and found two more: the recovery shelf (three earlier moments of the desk, R50) stayed in the store,
#      and on the computer apps the page brought the earlier desk back from the desk on disk (R96 adopts it when the view starts with
#      none). Now the reset says it is under way before it removes anything (window.__ingResetting; the page's saves and the lock's
#      writers stop: modules/r197.js), takes the recovery shelf with it, and empties the desk on disk through the bridge's own writer
#      (not the lock's, which would seal it) before the page starts again. The computer keeps the earlier desk among its earlier
#      desks (desk-backups, the day's first and one about to shrink), where it can still be chosen. ----
edit('box.querySelector("#rGo").onclick=function(){\n'
     '    try{if(HAS_LS){localStorage.removeItem(KEY);localStorage.removeItem("ingenium_lock");OLDKEYS.forEach(function(k){localStorage.removeItem(k);});}else delete memStore[KEY];}catch(e){}\n',
     'box.querySelector("#rGo").onclick=function(){\n'
     '    window.__ingResetting=true;try{var q0=saveState._q;if(q0&&q0.timer){clearTimeout(q0.timer);q0.timer=null;}}catch(e){}\n'
     '    try{if(HAS_LS){localStorage.removeItem(KEY);localStorage.removeItem("ingenium_lock");OLDKEYS.forEach(function(k){localStorage.removeItem(k);});SNAPRING.forEach(function(k){localStorage.removeItem(k);});}else delete memStore[KEY];}catch(e){}\n'
     '    var disk=Promise.resolve();try{var sa=(typeof shellApi==="function")?shellApi():null,s0=sa&&((sa.__r197raw&&sa.__r197raw.save_state)||sa.save_state);if(typeof s0==="function")disk=Promise.resolve(s0.call(sa,"{}")).catch(function(){});}catch(e){}\n',
     "6.33 Reset everything: under way first, the recovery shelf and the desk on disk too")
edit('Promise.race([Promise.all([gone("ingenium_files"),gone("the_foundry_files")]),new Promise(function(res){setTimeout(res,5000);})]).then(function(){location.reload();});',
     'Promise.race([Promise.all([gone("ingenium_files"),gone("the_foundry_files"),disk]),new Promise(function(res){setTimeout(res,5000);})]).then(function(){location.reload();});',
     "6.33 Reset everything waits for the desk on disk as well")
edit('function saveState(){if(window.__ingLocked)return;',
     'function saveState(){if(window.__ingLocked||window.__ingResetting)return;',
     "6.33 nothing is saved once a reset is under way")
edit('function flushShellSave(){var q=saveState._q;if(!q||!q.timer)return;',
     'function flushShellSave(){if(window.__ingResetting)return;var q=saveState._q;if(!q||!q.timer)return;',
     "6.33 the window closing during a reset writes nothing to disk")

# ---- 6.38 (6 November 2026): Reset everything clears every store Ingenium keeps, as she answered (6 November 2026), asked whether it
#      should: "For the second question, the answer is yes." Until now it cleared the desk, the lock record, the recovery shelf, the
#      engine and file links (ingenium_files) and an older store, and left the long texts, the app library, Fabrica's repositories,
#      packages, issues and pages, the conversations brought in, the signing keys and the desk's overflow copy, sealed under a key
#      that was gone when the lock was on. Now those stores go too (each connection the page holds is closed first by modules/r181.js,
#      so nothing blocks the deletion), with every one of Ingenium's own small preferences in this browser's store (the keys that
#      begin "ing." "ing:" or "ingenium"; a carried app's own keys stay), the folder search's index in the private file system
#      (.ingenium-rag), and on a computer app the long texts kept on its disk (each one the desk names, then the app's own sweep).
#      Kept, as before and as the dialog says: on a computer app the models on its disk and its earlier desks (desk-backups); the
#      documents a carried app keeps in its own frame. ----
edit('<h3>Reset everything?</h3><p class="small muted">This clears your models list, notes, reminders, settings, engine bundle, file links, the Build page and the instruments from this device. It cannot be undone.</p>',
     '<h3>Reset everything?</h3><p class="small muted">This clears everything Ingenium keeps on this device: your chats, notes, reminders and settings, your models list, the engine and file links this page keeps, the long texts, the app library, Fabrica\\\'s apps, packages, issues and pages, the conversations you brought in, the signing keys and your Author Studio changes. On a computer app, the models on its disk and its earlier desks (desk-backups) stay. It cannot be undone.</p>',
     "6.38 Reset everything says what it clears")
edit('Promise.race([Promise.all([gone("ingenium_files"),gone("the_foundry_files"),disk]),',
     'var dkIds=[];try{var dj=JSON.stringify(state);dkIds=(dj.match(/big_[a-z0-9]{7,40}/g)||[]).filter(function(x,i,a){return a.indexOf(x)===i;});}catch(e){}\n'
     '    try{if(HAS_LS){for(var li=localStorage.length-1;li>=0;li--){var lk=localStorage.key(li);if(lk&&/^(ing[.:]|ingenium)/.test(lk))localStorage.removeItem(lk);}}}catch(e){}\n'
     '    var diskBig=Promise.resolve();try{var sb=(typeof shellApi==="function")?shellApi():null;if(sb&&typeof sb.big_del==="function")diskBig=Promise.all(dkIds.map(function(id){return Promise.resolve(sb.big_del(id)).catch(function(){});})).then(function(){if(typeof sb.big_gc==="function")return Promise.resolve(sb.big_gc([])).catch(function(){});});}catch(e){}\n'
     '    var opfs=Promise.resolve();try{if(navigator.storage&&navigator.storage.getDirectory)opfs=navigator.storage.getDirectory().then(function(root){return root.removeEntry(".ingenium-rag",{recursive:true});}).catch(function(){});}catch(e){}\n'
     '    Promise.race([Promise.all(["ingenium_files","the_foundry_files","ingenium_big","ingenium_apps","ingenium_repos","fabrica_made","ingenium_claude","ingenium_keys","ingenium_hub","ingenium_desk"].map(gone).concat([disk,diskBig,opfs])),',
     "6.38 Reset everything clears every store")
# ---- 6.39 (6 November 2026): the signing keys' copies on a computer app's disk (modules/r136.js names them big_sgn<id>, listed in
#      big_sgnindex, since the app keeps only big_ names) go with Reset everything too, or a key it cleared would come back from the
#      disk the next time it is asked for. Their names are read from the disk's own index, not from the keys' store being deleted. ----
edit('    var diskBig=Promise.resolve();try{var sb=(typeof shellApi==="function")?shellApi():null;if(sb&&typeof sb.big_del==="function")diskBig=Promise.all(dkIds.map(function(id){return Promise.resolve(sb.big_del(id)).catch(function(){});})).then(function(){',
     '    var sgnIds=Promise.resolve([]);try{if(window.IngApk&&IngApk.keys&&typeof IngApk.keys.diskIds==="function")sgnIds=Promise.resolve(IngApk.keys.diskIds()).catch(function(){return ["big_sgndevice","big_sgnindex"];});}catch(e){}\n'
     '    var diskBig=Promise.resolve();try{var sb=(typeof shellApi==="function")?shellApi():null;if(sb&&typeof sb.big_del==="function")diskBig=sgnIds.then(function(sg){return Promise.all(dkIds.concat(sg||[]).map(function(id){return Promise.resolve(sb.big_del(id)).catch(function(){});}));}).then(function(){',
     "6.39 Reset everything deletes the signing keys' disk copies")

# ---- 6.44 (6 November 2026): a request on its own connection (Blend) asks Claude for no more than that model gives (modules/r195.js
#      ingOutFor: its list's figure, else Anthropic's published limit for its family). Her words: "Ingenium keeps on failling when I try
#      to use Claude's Opus model in the chat ... because of max token limits." ----
edit('max_tokens:(ab&&ab.conn?(modern?Math.max(maxTok,16000):Math.max(maxTok,4096)):',
     'max_tokens:(ab&&ab.conn?(typeof ingOutFor==="function"?ingOutFor(model,modern?Math.max(maxTok,16000):Math.max(maxTok,4096)):(modern?Math.max(maxTok,16000):Math.max(maxTok,4096))):',
     "6.44 Blend asks Claude within the model's own ceiling")

edit('else if(withThink){body.max_tokens=Math.max(maxTok,8192);body.thinking={type:"enabled",budget_tokens:Math.max(1024,Math.min(4096,body.max_tokens-1024))};}',
     'else if(withThink){body.max_tokens=Math.max(body.max_tokens,8192);if(typeof ingOutFor==="function")body.max_tokens=ingOutFor(model,body.max_tokens);if(body.max_tokens>=2048)body.thinking={type:"enabled",budget_tokens:Math.max(1024,Math.min(4096,body.max_tokens-1024))};}',
     "6.44 an older Claude model's thinking keeps within its ceiling and a refusal's figure")

# ---- 6.45 (6 November 2026): presses made light. Her words: "Everything is moving slower inside of the app and my mouse's cursor is
#      just delayed on the screen of the app, it feels off". Measured with Chrome's profiler on a computer a quarter as fast, eight
#      presses between pages: the page's scroll to the top forced a whole layout in the middle of every press (0.5 s in all), and a
#      visit to Chat or Code drew every message of the conversation again and saved the desk (0.4 s for 120 messages). Now the scroll
#      waits for the next frame, and happens only when the page is not at its top; a visit draws the messages again only when the
#      conversation shown changed since it was drawn (its mode, its name, its count, its last four messages), and saves the desk only
#      when the conversation chosen changed. Every other caller draws the chat as before. ----
edit('  window.scrollTo({top:0,behavior:state.motion==="minimal"?"auto":"smooth"});}\nwindow.go=go;',
     '  requestAnimationFrame(function(){if((window.scrollY||document.documentElement.scrollTop||0)>0)window.scrollTo({top:0,behavior:state.motion==="minimal"?"auto":"smooth"});});}\nwindow.go=go;',
     "6.45 the page's scroll to the top at the next frame, only when it is not there")

edit('function renderChat(){var sc=$("chatScroll");try{detectChatPreview();}catch(e){}sc.innerHTML="";',
     'var RC_SIG="",RC_KEEP=false;\n'
     'function rcSig(){try{var c=curChat(),m=curMsgs(),n=m.length;return (document.body.getAttribute("data-chatmode")||"")+"|"+(c&&c.id||"")+"|"+(c&&c.title||"")+"|"+n+"|"+JSON.stringify(m.slice(Math.max(0,n-4)));}catch(e){return "x"+Math.random();}}\n'
     'function renderChat(){var sc=$("chatScroll");try{detectChatPreview();}catch(e){}\n'
     '  /* 6.45: a visit to Chat or Code (ccEnter) keeps the messages drawn when nothing in them changed; the rest is painted as always */\n'
     '  var keep=RC_KEEP;RC_KEEP=false;if(keep&&RC_SIG&&sc.childNodes.length&&rcSig()===RC_SIG){try{paintChips();}catch(e){}paintChatSwitch();return;}\n'
     '  sc.innerHTML="";',
     "6.45 the chat's messages kept when a visit finds them unchanged")

edit('  sc.scrollTop=sc.scrollHeight;paintChatSwitch();}\nfunction trimChat(){',
     '  sc.scrollTop=sc.scrollHeight;paintChatSwitch();RC_SIG=rcSig();}\nfunction trimChat(){',
     "6.45 the chat remembers what it drew")

edit('  try{renderChat();}catch(e){}ccPaintSide();ccPaintHead();\n  document.querySelectorAll(".nav-btn").forEach(function(b){b.classList.toggle("active",b.getAttribute("data-page")===mode);});\n  saveState();}',
     '  RC_KEEP=true;try{renderChat();}catch(e){}RC_KEEP=false;ccPaintSide();ccPaintHead();\n  document.querySelectorAll(".nav-btn").forEach(function(b){b.classList.toggle("active",b.getAttribute("data-page")===mode);});\n  if(CC.__saved!==mode+"|"+c.id){CC.__saved=mode+"|"+c.id;saveState();}}',
     "6.45 a visit to Chat or Code draws and saves only what changed")

# ---- 6.45 (6 November 2026): no Name card in Settings. Her words: "since I can rename Ingenium inside of the Author Studio, I don't
#      think there is a need to keep that function on the Settings page of the page, please remove it." The Author Studio's Names
#      room (modules/r236.js, master edition) names the app through its own field; the other editions never could (editions.py,
#      _fixed_name, which now has nothing of the card left to take out). ----
edit('      <div class="card"><h2 class="sec">Name</h2>\n        <label class="field"><span>What this app is called</span><input type="text" id="setAppName" placeholder="Ingenium"></label>\n        <div class="small muted" style="margin-top:6px">Shows in the top bar and on the Home page.</div>\n      </div>\n',
     '', "6.45 Settings: no Name card (the Author Studio names the app)")
edit('$("setAppName").addEventListener("input",function(){state.appName=$("setAppName").value;applyBrand();saveState();});', '',
     "6.45 nothing listens for the Name card")
edit('T("appname",function(){$("setAppName").value=state.appName;});', '', "6.45 no Name card to fill in")

# ---- 6.46 (7 November 2026; her words of 6 November): a model on this device thinks briefly and answers (modules/r241.js), and sources come when she asks.
#      Her words: "The models inside of the chats of Ingenium spend more time debating the prompts and saying "Wait" and rechecking
#      everytime and it takes ages for them to stop "Thinking" and reply"; "I also don't want sources and citations provided to me with
#      every reply inside of the app, I only want them provided when I ask for them." ----
edit('generate:function(job){if(!this.adapter)return Promise.reject(new Error("NO_ADAPTER"));return this.adapter.generate(job);},',
     'generate:function(job){if(!this.adapter)return Promise.reject(new Error("NO_ADAPTER"));return typeof ingThinkBudget==="function"?ingThinkBudget(this.adapter,job):this.adapter.generate(job);},',
     "6.46 a reply that thinks is watched for its length and its circles")
edit('+"\\n\\nWrite a careful answer from these sources. Cite them by number, like [1], after each claim they support. Where the sources disagree or say nothing, say so plainly. Do not invent anything the sources do not say.";',
     '+"\\n\\nWrite a careful answer from these sources. "+(typeof ingCiteRule==="function"?ingCiteRule(rec,0):"Cite them by number, like [1], after each claim they support.")+" Where the sources disagree or say nothing, say so plainly. Do not invent anything the sources do not say.";',
     "6.46 the web's sources cited only when she asks")
edit('" from these sources. Cite them by number after each claim they support, like [1] or [2, 4]. Prefer the peer-reviewed sources;',
     '" from these sources. "+(typeof ingCiteRule==="function"?ingCiteRule(rec,1):"Cite them by number after each claim they support, like [1] or [2, 4].")+" Prefer the peer-reviewed sources;',
     "6.46 the scholarly sources cited only when she asks")
edit('think:{careful:"When a question needs it, work it through step by step and check your work before you answer.",',
     'think:{careful:"When a question needs it, think it through once, decide, and answer. Do not go back over what is already settled.",',
     "6.46 careful thinking: once, decided")
edit('magister:"Take the time a hard question needs: reason it through, check your work, then give a complete answer.",',
     'magister:"Take the time a hard question needs: reason it through once, decide, then give a complete answer.",',
     "6.46 Magister: reason once, decide")

# ---- 6.46: a request on its own connection (Blend) to a service of OpenAI's form asks for no more than the model's figure, when Ingenium
#      knows it (its list, or a refusal), as Claude's does since 6.44 ----
edit('if(!cxLocal(c.provider,ob)&&!(ab&&ab.conn))cap=typeof ingRemoteCap==="function"?ingRemoteCap(cap):Math.max(cap,16000);',
     'if(!cxLocal(c.provider,ob)&&!(ab&&ab.conn))cap=typeof ingRemoteCap==="function"?ingRemoteCap(cap):Math.max(cap,16000);else if(ab&&ab.conn&&typeof ingOutFor==="function")cap=ingOutFor(c.model,cap);',
     "6.46 Blend asks every service within the model's own figure")

edit('num_ctx:(ab&&ab.conn)?16384:(typeof ingCloudWindow==="function"?ingCloudWindow():32768)}};',
     'num_ctx:typeof ingOllamaCtx==="function"?ingOllamaCtx(msgs,ab&&ab.conn):((ab&&ab.conn)?16384:(typeof ingCloudWindow==="function"?ingCloudWindow():32768))}};',
     "6.46 Ollama is given the memory each request needs, up to its model's own window (modules/r206.js)")

# ---- 6.80 (11 November 2026): the app's own self-test has 19 minutes, not 14. On GitHub's Android emulator the built-in model's
#      first reading of the chat's opening has taken 449 s and 468 s (runs 43023671359 and 43056507079), and the whole test 641 s
#      of the 840 s it had; a slow machine should not fail a good build. emulator_selftest.sh waits 20 minutes with it. ----
edit('function late(){return Date.now()-t0>840000;}', 'function late(){return Date.now()-t0>1140000;}',
     "6.80 the self-test's time on a slow test machine")

# ---- 6.46 (7 November 2026), its second part: who answers, at hand (modules/r244.js). Her words (6 November 2026): "Switching between providers and
#      connections in Ingenium is really tedious and the whole setting is hidden and not very visible or accessible to new users." The
#      tour's step on the top bar says what the model key does now. ----
edit('These show the engine, the part that runs models, and the model in use. A green dot means ready. Tap either one to open the Models page.',
     'These show the engine, the part that runs models, and who answers. A green dot means ready. The engine opens the Models page; the second key lets you choose who answers, a model on this device or a service you connected, from any page.',
     "6.46 the tour's top bar: the key that chooses who answers")

# ---- 6.51 (7 November 2026), its second part: an empty chat shows the greeting and, when nothing answers yet, Connect a service and
#      Get a model (modules/r244.js), and no ready-made ideas. Her words (7 November 2026): "Please remove the 4 prompt buttons from the
#      Chat's page ... please only keep the "Connect a service" and "Get a model" on there, it looks too crowded and cluttered at the
#      moment." (Code's four ideas for an open app are not on the Chat page, and stay.) ----
edit('  var ex2=el("div","cc-ideas");["Write a cover letter from my CV","Turn these notes into a report","Make a study timer app","Summarise a long document"].forEach(function(t){var k=el("button","cc-idea",t);k.type="button";k.onclick=function(){var ci=$("chatInput");ci.value=t;try{ci.dispatchEvent(new Event("input",{bubbles:true}));}catch(_){}ci.focus();};ex2.appendChild(k);});\n  w.appendChild(ex2);return w;}',
     '  return w;}',
     "6.51 the empty chat without its four ready-made ideas")

# ---- 6.55 (7 November 2026): Lakay, her store's app, among her apps. Her words (7 November 2026): "I also want you to build into the
#      app and add it to my other apps inside of Ingenium and its pages my latest app "Lakay". ... I want its latest build embedded into
#      Ingenium just like my other apps so that I can continue working on it and developing it further." The app library knows it by
#      name (Lakay), knows its page (its lakay-build line, or its title) and reads its build number as its version; the master edition
#      carries its latest page (apps/builtin, below) and modules/r120.js keeps it on first start, as Carpe Diem, The Forge and Inkwell ----
edit('var LIB_KEYS=["cd","forge","inkwell","ingenium"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium"};',
     'var LIB_KEYS=["cd","forge","inkwell","ingenium","lakay"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium",lakay:"Lakay"};',
     "6.55 Lakay in the app library's list")
edit('function libDetect(text){var head=String(text||"").slice(0,400000);\n',
     'function libDetect(text){var head=String(text||"").slice(0,400000);\n'
     '  if(/<meta name="lakay-build"/i.test(head.slice(0,40000))||/<title>\\s*Lakay\\b/i.test(head.slice(0,40000)))return "lakay";\n',
     "6.55 a Lakay page known as Lakay")
edit('function libVersionOf(key,text){var s=String(text||""),m;\n',
     'function libVersionOf(key,text){var s=String(text||""),m;\n'
     '  if(key==="lakay"&&(m=/<meta name="lakay-build" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n',
     "6.55 Lakay's build number as its version")

# ---- 7.65 (21 November 2026): Clavis, her search engine, among her apps, as Lakay is (6.55). Her words (21 November 2026): "I have a new
#      app named Clavis. I have given you access to its repositories on GitHub. Please add it to Ingenium as one of my apps into all of
#      its pages, Fabrica, Adamas, the chat pages, Lector, and Vocatio and most of all the Ingenia page and anywhere else. I want the app
#      to be built into my master edition of Ingenium like the other apps." The app library knows it by name (Clavis) and knows its page
#      (its title, Clavis, with its copyright line, CLAVIS | Copyright, in its first lines); its page names no build number of its own,
#      so the copy Ingenium carries is named by its pass (104 at 7.65) from builtin.json. The master edition carries its latest page
#      (apps/builtin/clavis.html.gz, from apps/clavis_bring.py) and modules/r120.js keeps it on first start; no other edition carries or
#      names it (editions.py, _no_clavis) ----
edit('var LIB_KEYS=["cd","forge","inkwell","ingenium","lakay"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium",lakay:"Lakay"};',
     'var LIB_KEYS=["cd","forge","inkwell","ingenium","lakay","clavis"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium",lakay:"Lakay",clavis:"Clavis"};',
     "7.65 Clavis in the app library's list")
edit('  if(/<meta name="lakay-build"/i.test(head.slice(0,40000))||/<title>\\s*Lakay\\b/i.test(head.slice(0,40000)))return "lakay";\n',
     '  if(/<meta name="lakay-build"/i.test(head.slice(0,40000))||/<title>\\s*Lakay\\b/i.test(head.slice(0,40000)))return "lakay";\n'
     '  if(/<title>\\s*Clavis\\b/i.test(head.slice(0,40000))&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n',
     "7.65 a Clavis page known as Clavis")
# 7.66 (22 November 2026): Clavis names its build number in its page since build 105 (<meta name="version">, from its app.json's pass),
# where Fabrica reads an app's number (modules/r111.js); the app library reads it there too, as Lakay's from its lakay-build line. Her
# words: "I want you to add the build number to Clavis so that there are no issues with Fabrica's tests."
edit('  if(key==="lakay"&&(m=/<meta name="lakay-build" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n',
     '  if(key==="lakay"&&(m=/<meta name="lakay-build" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n'
     '  if(key==="clavis"&&(m=/<meta name="version" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n',
     "7.66 Clavis's build number as its version")
# 7.65: the app library's later reading of a page (the base page's second libDetect, which replaces the first) knew neither Lakay nor
# Clavis, so a newer page of either, added by hand, was kept as some other app; now it is known by name, as her other apps are
edit('libDetect=function(text){var s=String(text||""),head=s.slice(0,600000),t=((/<title>([^<]{0,200})<\\/title>/i.exec(head)||[])[1]||"").trim();\n',
     'libDetect=function(text){var s=String(text||""),head=s.slice(0,600000),t=((/<title>([^<]{0,200})<\\/title>/i.exec(head)||[])[1]||"").trim();\n'
     '  if(/<meta name="lakay-build"/i.test(head.slice(0,40000))||/^Lakay\\b/i.test(t))return "lakay";\n'
     '  if(/^Clavis\\b/i.test(t)&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n',
     "7.65 the library's later reading knows Lakay and Clavis")

# ---- 8.36 (6 December 2026): Phaistos and Nexus among her apps, in the master edition, as Lakay (6.55) and Clavis (7.65) are. Her words
#      (6 December 2026): "The apps still have not been updated inside of Ingenium even though I have made this request numerous times and
#      Phaistos and Nexus are still missing from the apps list inside of the app". The cause, traced: the app library lists only the apps
#      LIB_KEYS names (libApps and the Your apps card in the base page, libKeys in modules/r240.js), and neither app was named there, so
#      no copy of either could ever be listed, kept by hand or carried. Now the library names both, knows their pages (Phaistos by its
#      phaistos-build line, Nexus by its title and its version line; neither test can match its own words in this page, which name no
#      number in their quotes) and reads their versions there. The master edition carries their latest pages (apps/builtin, from
#      apps/update_builtin.py) and modules/r120.js keeps them on first start; no other edition carries or names them as her apps
#      (editions.py, _no_phaistos_nexus) ----
edit('var LIB_KEYS=["cd","forge","inkwell","ingenium","lakay","clavis"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium",lakay:"Lakay",clavis:"Clavis"};',
     'var LIB_KEYS=["cd","forge","inkwell","ingenium","lakay","clavis","phaistos","nexus"],LIB_NAMES={cd:"Carpe Diem",forge:"The Forge",inkwell:"Inkwell",ingenium:"Ingenium",lakay:"Lakay",clavis:"Clavis",phaistos:"Phaistos",nexus:"Nexus"};',
     "8.36 Phaistos and Nexus in the app library's list")
edit('  if(/<title>\\s*Clavis\\b/i.test(head.slice(0,40000))&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n',
     '  if(/<title>\\s*Clavis\\b/i.test(head.slice(0,40000))&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n'
     '  if(/<meta name="phaistos-build" content="[\\d.]+"/i.test(head))return "phaistos";\n'
     '  if(/<title>\\s*Nexus\\s*<\\/title>/i.test(head.slice(0,40000))&&/<meta name="version" content="[\\d.]+"/i.test(head.slice(0,40000)))return "nexus";\n',
     "8.36 Phaistos and Nexus pages known by name")
edit('  if(key==="clavis"&&(m=/<meta name="version" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n',
     '  if(key==="clavis"&&(m=/<meta name="version" content="(\\d+)"/.exec(s.slice(0,40000))))return m[1];\n'
     '  if(key==="phaistos"&&(m=/<meta name="phaistos-build" content="([\\d.]+)"/.exec(s.slice(0,400000))))return m[1];\n'
     '  if(key==="nexus"&&(m=/<meta name="version" content="([\\d.]+)"/.exec(s.slice(0,40000))))return m[1];\n',
     "8.36 Phaistos's and Nexus's versions read from their pages")
edit('  if(/^Clavis\\b/i.test(t)&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n',
     '  if(/^Clavis\\b/i.test(t)&&/CLAVIS\\s*\\|\\s*Copyright/.test(head.slice(0,4000)))return "clavis";\n'
     '  if(/<meta name="phaistos-build" content="[\\d.]+"/i.test(head)||/^Phaistos$/i.test(t))return "phaistos";\n'
     '  if(/^Nexus$/i.test(t)&&/<meta name="version" content="[\\d.]+"/i.test(head.slice(0,40000)))return "nexus";\n',
     "8.36 the library's later reading knows Phaistos and Nexus")
# ---- 8.51 (14 December 2026): Nexus is now called Lares, at her word: "I want you to rename the Nexus app to "Lares" instead and
#      remove the rename options from the display panel. Lares needs to replace the Nexus app name everywhere." Every place that shows
#      the app's name reads it from LIB_NAMES (the app library, Lector, Fabrica, Home and Ingenia's folders), so the name changes there
#      once. Its key stays nexus, the key her app library, Ingenia's folders and the logos keep it under, so that her kept copies and
#      folders stay where they are. A page of the app is known by its new title and by its old one, so a copy kept from before Lares
#      0.11 is still known as hers. The other editions take these lines back with the 8.36 ones (editions.py, _no_phaistos_nexus) ----
edit('phaistos:"Phaistos",nexus:"Nexus"};', 'phaistos:"Phaistos",nexus:"Lares"};', "8.51 Nexus is now called Lares in the app library's list")
edit('  if(/<title>\\s*Nexus\\s*<\\/title>/i.test(head.slice(0,40000))&&',
     '  if(/<title>\\s*(?:Lares|Nexus)\\s*<\\/title>/i.test(head.slice(0,40000))&&', "8.51 a Lares page known by its new title and its old one")
edit('  if(/^Nexus$/i.test(t)&&', '  if(/^(?:Lares|Nexus)$/i.test(t)&&', "8.51 the library's later reading knows Lares by either title")
# 7.65: the chat's Your apps card counted four apps; with Lakay (6.55) and Clavis it is six in the master edition, and in another edition only
# what the person adds, so it counts none
edit("<b>Your apps</b><span>The latest builds of your four apps, carried in this copy of Ingenium.</span>",
     "<b>Your apps</b><span>The latest builds of your apps, kept in your app library.</span>", "7.65 the chat's Your apps card counts no apps")

# ---- 6.55 (7 November 2026): the empty Chat and Code pages greet her by name, as Home does. Her words (7 November 2026): "I want the
#      Chat pages inside of Ingenium to be aware of who I am and actually greet me like the Home page does". Home finds her name in her
#      profile, else in the author's name Lector writes under (modules/r147.js, hello), and uses its first word; the chat looked in the
#      profile alone, so it said "Good evening" to her. Now both look in both. Code's empty page opens with the same greeting, and asks
#      what to build beneath it. ----
edit('  var nm="";try{nm=(personaGet().name||"").trim();}catch(e){}\n  if(CC.mode==="code"){var pr=ccProj();',
     '  var nm="";try{nm=(personaGet().name||"").trim();}catch(e){}\n'
     '  if(!nm){try{nm=(typeof lxhAuthor==="function"?lxhAuthor():"")||"";}catch(e){}}nm=String(nm||"").trim().split(/\\s+/)[0]||"";\n'
     '  if(CC.mode==="code"){var pr=ccProj();',
     "6.55 the chat finds her name as Home does")
edit('w.appendChild(el("h2",null,"What shall we build?"));\n      w.appendChild(el("p",null,"Open one of your apps, or start a new one. It runs on the right while you and the model work on it."));',
     'w.appendChild(el("h2",null,part+(nm?", "+nm:"")));\n      w.appendChild(el("p",null,"What shall we build? Open one of your apps, or start a new one. It runs on the right while you and the model work on it."));',
     "6.55 Code's empty page greets her by name")
# ---- 6.71 (10 November 2026): on a phone the side buttons (the bell, the theme, the timer, the note, park and quiet) start laid
#      down so they do not cover the page (modules/r211.js, 6.10.2). Measured on an iPhone's width: when the guided tour closed,
#      they stood up again over Home, Blend and Folders, because tourDemoClear empties tourSaved before tourEnd reads whether
#      they had been laid down. tourEnd now reads it first. ----
edit('function tourEnd(){tourSoftClose();tourDemoClear();var ov=$("ingTour");if(ov)ov.remove();\n  if(tourSaved.rail){document.body.classList.add("rail-collapsed");}',
     'function tourEnd(){tourSoftClose();var railWas=tourSaved.rail;tourDemoClear();var ov=$("ingTour");if(ov)ov.remove();\n  if(railWas){document.body.classList.add("rail-collapsed");}',
     "6.71 the tour lays the side buttons down again")
# ---- 6.74 (11 November 2026): "logo", not "seal", wherever Ingenium speaks of an app's logo. Her words: "Please change "seal" to
#      "logo" because not every app will have an seal themed logo", and her choice of "Logo everywhere", Ingenium's own included.
#      "Seal" stays where it means locking a backup or signing an app. The modules' sentences are changed in place. ----
edit('title="The seal opens the introduction"', 'title="The logo opens the introduction"', "6.74 the top bar's logo is called a logo")
edit('t:"✦ The seal",b:"The seal at the top left opens the introduction again: the door you came in through."',
     't:"✦ The logo",b:"The logo at the top left opens the introduction again: the door you came in through."', "6.74 the Guide's card on the logo")
edit('"The top bar":"The seal, what is running, the look, and About."', '"The top bar":"The logo, what is running, the look, and About."',
     "6.74 the Guide names the logo in the top bar")

# ---- 7.69 (22 November 2026): the paper swatches by night keep the day's raised look and its motion. Her words: "I don't want the
#      colour swatches to be flat on dark mode, I want them to have the same 3d popped out look and animation on dark mode that they do on
#      light mode". The night dress (tintDots) wrote each swatch's night paper and a flat rim inline, as important, which no style could
#      raise and no pointer could lift; it now writes the paper under a light falling on it from above, and leaves the shadows (the raised
#      look, its lift and press, modules/r359.js) to the page's styles. ----
edit("""          els[i].style.setProperty('background', n.p, 'important');
          els[i].style.setProperty('box-shadow', 'inset 0 0 0 1px rgba(255,246,228,0.30)', 'important');""",
     """          els[i].style.setProperty('background', 'radial-gradient(circle at 34% 28%,rgba(255,255,255,.34) 0%,rgba(255,255,255,.10) 38%,rgba(255,255,255,0) 58%,rgba(0,0,0,.22) 100%),' + n.p, 'important');
          els[i].style.removeProperty('box-shadow');""",
     "7.69 the paper swatches by night raised, as by day")

# ---- 7.75 (24 November 2026): the computer app's engine says how far it has read, and Lector and Vocatio show it (modules/r188.js).
#      Her words: "I spent that time looking at a blank screen ... being told that the model was reading the profile and posting, but
#      nothing else except for the time was actually being updated". The engine (llama.cpp's server) reports its progress through a
#      long prompt when asked (return_progress, which the lending code, desktop/app_lend_693.py, has asked for since 6.93): each report
#      (total, cache, processed) is handed to the job's onRead, and lxAsk hands it to LX.onRead, as it hands the reasoning to LX.onThink. ----
edit('stream:true,stream_options:{include_usage:true},',
     'stream:true,stream_options:{include_usage:true},return_progress:true,',
     "7.75 the computer app's engine reports how far it has read")
edit('var c=ch.choices&&ch.choices[0],dl=c&&c.delta;',
     'var pp=ch.prompt_progress||(ch.choices&&ch.choices[0]&&ch.choices[0].prompt_progress);if(pp&&job.onRead){try{job.onRead({total:+pp.total||0,cache:+pp.cache||0,done:+pp.processed||0});}catch(_){}}\n      var c=ch.choices&&ch.choices[0],dl=c&&c.delta;',
     "7.75 each report of how far it has read goes to the job's onRead")
edit('onThink:function(t){try{if(t&&typeof LX.onThink==="function")LX.onThink(t);}catch(_e){}}})',
     'onThink:function(t){try{if(t&&typeof LX.onThink==="function")LX.onThink(t);}catch(_e){}},onRead:function(p){try{if(typeof LX.onRead==="function")LX.onRead(p);}catch(_e){}}})',
     "7.75 lxAsk hands on how far the engine has read")

# ---- 8.20 (30 November 2026): the Quiet screen's side key is a dove, as Phaistos's is. Her words: "I really like the bird emoji for the Quiet
#      Screen room from Phaistos and I want you to replace the leaf emoji from all of the apps buttons starting with Ingenium and Clavis" ----
edit('<button class="rail-btn" id="fabQuiet" title="Quiet screen" aria-label="Quiet screen"><span>\U0001F33F</span></button>',
     '<button class="rail-btn" id="fabQuiet" title="Quiet screen" aria-label="Quiet screen"><span>\U0001F54A\uFE0F</span></button>',
     "8.20 the Quiet screen's key is a dove")
# ---- 8.20 (30 November 2026): Copy the whole field, Copy whole note and Select all, at the root. Her words: "The "Copy the whole field"
#      function on the right click copy/paste panels does not work. I tried to use it on the sticky notes to copy what I had typed to paste
#      it into this chat's textbox and nothing appeared. I want that fixed as well please. The "Select all" function also seems to not work.
#      There might be a bug in the panels, please investigate and fix all of these issues at the root so that this does not happen again."
#      Found: both panels copied first inside the press (the browser's own copy) and went through the app only when that copy said no. In
#      the Mac app's web view the browser's copy can say yes and still keep the words from the system's clipboard, so nothing reached the
#      other app. Now every copy also goes through the app itself wherever there is an app (the Mac's, Windows's, the tablet's and the
#      iPhone's own clipboard), and says "Copied". A press on a panel's key never moves the selection, and Select all is laid again once the
#      panel has gone, where a web view moves the selection as it closes. ----
edit("""  function copyText(txt, after){
    var w=clipFn('__ingClipWrite');
    if(nativeCopy(txt)){ try{ window.__ingLastCopy={how:'press',n:txt.length}; }catch(e){} }
    else if(w){ try{ w(txt).then(function(){},function(){ legacyCopy(txt); }); }catch(e){ legacyCopy(txt); } }
    else if(navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(function(){},function(){ legacyCopy(txt); }); }
    else { legacyCopy(txt); }""",
     """  function copyText(txt, after){
    var w=clipFn('__ingClipWrite'), nat=nativeCopy(txt);
    if(nat){ try{ window.__ingLastCopy={how:'press',n:txt.length}; }catch(e){} }
    if(w){ try{ w(txt).then(function(){ try{ window.__ingLastCopy={how:'app',n:txt.length}; }catch(e){} },function(){ if(!nat) legacyCopy(txt); }); }catch(e){ if(!nat) legacyCopy(txt); } }
    else if(!nat&&navigator.clipboard&&navigator.clipboard.writeText){ navigator.clipboard.writeText(txt).then(function(){},function(){ legacyCopy(txt); }); }
    else if(!nat){ legacyCopy(txt); }
    try{ if(txt&&window.ingToast) window.ingToast(after==='cut'?'Cut':'Copied'); }catch(e){}""",
     "8.20 the panel copies through the app too, and says so")
edit("""  function selectAll(){
    if(!target) return;
    target.focus();
    if(target.tagName==='TEXTAREA'||target.tagName==='INPUT'){ target.setSelectionRange(0,(target.value||'').length); return; }
    try{ var r=document.createRange(); r.selectNodeContents(target);
      var sel=window.getSelection(); sel.removeAllRanges(); sel.addRange(r); }catch(e){}
  }""",
     """  function selectAll(){
    if(!target) return;
    var t0=target;
    function lay(){
      try{ t0.focus({preventScroll:true}); }catch(e){ try{ t0.focus(); }catch(e2){} }
      if(t0.tagName==='TEXTAREA'||t0.tagName==='INPUT'){ try{ t0.setSelectionRange(0,(t0.value||'').length); }catch(e){} return; }
      try{ var r=document.createRange(); r.selectNodeContents(t0); var sel=window.getSelection(); sel.removeAllRanges(); sel.addRange(r); }catch(e){}
      try{ if(!String(window.getSelection()||'').length) document.execCommand('selectAll',false,null); }catch(e){}
    }
    lay(); setTimeout(lay,0); setTimeout(lay,80);
  }""", "8.20 Select all is laid again once the panel has gone")
edit("""      b.onclick=function(){ if(b.getAttribute('aria-disabled')==='true') return; try{ it.act(); }catch(e){} if(!it.keepOpen) close(); };""",
     """      b.onmousedown=function(ev){ ev.preventDefault(); };
      b.onclick=function(){ if(b.getAttribute('aria-disabled')==='true') return; try{ it.act(); }catch(e){} if(!it.keepOpen) close(); };""",
     "8.20 a press on the panel's keys never moves the selection")
edit("""function copyText(txt){var f=clipFn("__ingClipWrite");
      try{var ta0=document.createElement("textarea");ta0.value=txt;ta0.setAttribute("readonly","");ta0.style.cssText="position:fixed;left:-9999px;top:0;opacity:0";document.body.appendChild(ta0);ta0.select();var ok0=document.execCommand("copy");ta0.remove();if(ok0)return;}catch(e){}
      if(f){try{f(txt).catch(function(){legacyCopy(txt);});return;}catch(e){}}""",
     """function copyText(txt){var f=clipFn("__ingClipWrite"),ok0=false;
      try{var ta0=document.createElement("textarea");ta0.value=txt;ta0.setAttribute("readonly","");ta0.style.cssText="position:fixed;left:-9999px;top:0;opacity:0";document.body.appendChild(ta0);ta0.select();ok0=document.execCommand("copy");ta0.remove();}catch(e){}
      try{if(txt&&window.ingToast)window.ingToast("Copied");}catch(e){}
      if(f){try{f(txt).catch(function(){if(!ok0)legacyCopy(txt);});return;}catch(e){}}
      if(ok0)return;""",
     "8.20 the edit panel copies through the app too, and says so")
edit("""function selectAll(ed){
      try{if(ed&&(ed.tagName==="INPUT"||ed.tagName==="TEXTAREA")){ed.focus();ed.select();return;}
        if(ed){ed.focus();var r=document.createRange();r.selectNodeContents(ed);var s=window.getSelection();s.removeAllRanges();s.addRange(r);}}catch(e){}}""",
     """function selectAll(ed){
      function lay(){try{if(ed&&(ed.tagName==="INPUT"||ed.tagName==="TEXTAREA")){ed.focus();ed.select();return;}
        if(ed){ed.focus();var r=document.createRange();r.selectNodeContents(ed);var s=window.getSelection();s.removeAllRanges();s.addRange(r);
          if(!String(s||"").length)document.execCommand("selectAll",false,null);}}catch(e){}}
      lay();setTimeout(lay,0);setTimeout(lay,80);}""",
     "8.20 the edit panel's Select all is laid again once the panel has gone")

# ---- 8.20 (30 November 2026): Schedae's papers, as many as Inkwell's and Carpe Diem's. Her words: "I want the Wisteria shade and the
#      Aubergine or dark plum from Clavis to also be added to Phaistos' and Ingenium's sticky notes colour shades as well. I want their colour
#      shade list to be as expanded as Inkwell's sticky notes colours are expanded to reflect my all of my other apps' colour shades". Four
#      papers join Ingenium's six: Wisteria (Aubergine by night, Clavis's), Hydrangea (Twilight), Orchid (Mulberry) and Heather (Dusk),
#      each its own night face; the swatches stand six to a row, as Carpe Diem's do. ----
edit('{id:"sage", name:"Sage", night:"Moss", bg:"linear-gradient(180deg, #e6efe2, #d3e3cc)"}];',
     '{id:"sage", name:"Sage", night:"Moss", bg:"linear-gradient(180deg, #e6efe2, #d3e3cc)"},\n'
     '  {id:"wisteria", name:"Wisteria", night:"Aubergine", bg:"linear-gradient(180deg, #ebe2f5, #dccdef)"},\n'
     '  {id:"hydrangea", name:"Hydrangea", night:"Twilight", bg:"linear-gradient(180deg, #e3e5f8, #d2d5f1)"},\n'
     '  {id:"orchid", name:"Orchid", night:"Mulberry", bg:"linear-gradient(180deg, #f5e2f0, #eacfe4)"},\n'
     '  {id:"heather", name:"Heather", night:"Dusk", bg:"linear-gradient(180deg, #ece8ee, #ddd7e1)"}];',
     "8.20 four more papers")
edit('var STICKY_FLAT={violet:"#efe7fb",ivory:"#fbf7ee",gold:"#f7eccb",sky:"#e4ebf8",rose:"#f8e4ec",sage:"#e6efe2"};',
     'var STICKY_FLAT={violet:"#efe7fb",ivory:"#fbf7ee",gold:"#f7eccb",sky:"#e4ebf8",rose:"#f8e4ec",sage:"#e6efe2",wisteria:"#ebe2f5",hydrangea:"#e3e5f8",orchid:"#f5e2f0",heather:"#ece8ee"};',
     "8.20 the four papers' flat faces")
edit('var VALID_NOTE_IDS={ivory:1,gold:1,sky:1,rose:1,sage:1,violet:1};',
     'var VALID_NOTE_IDS={ivory:1,gold:1,sky:1,rose:1,sage:1,violet:1,wisteria:1,hydrangea:1,orchid:1,heather:1};',
     "8.20 a note keeps its new paper when the app opens again")
edit('body[data-theme="night"] [data-sn-col="violet"],body[data-theme="night"] [data-paper-dot="violet"]{background:#2e2442 !important}',
     'body[data-theme="night"] [data-sn-col="violet"],body[data-theme="night"] [data-paper-dot="violet"]{background:#2e2442 !important}'
     ' body[data-theme="night"] [data-sn-col="wisteria"],body[data-theme="night"] [data-paper-dot="wisteria"]{background:#34203b !important}'
     ' body[data-theme="night"] [data-sn-col="hydrangea"],body[data-theme="night"] [data-paper-dot="hydrangea"]{background:#222845 !important}'
     ' body[data-theme="night"] [data-sn-col="orchid"],body[data-theme="night"] [data-paper-dot="orchid"]{background:#3b1e37 !important}'
     ' body[data-theme="night"] [data-sn-col="heather"],body[data-theme="night"] [data-paper-dot="heather"]{background:#2c2830 !important}'
     ' .col-row{display:grid !important;grid-template-columns:repeat(6,max-content);gap:8px 7px !important}',
     "8.20 the four papers by night, and the swatches six to a row")
edit("""    '230,239,226': { p:'#213328', e:'#15221a', n:'Moss' }
  };""", """    '230,239,226': { p:'#213328', e:'#15221a', n:'Moss' },
    '235,226,245': { p:'#34203b', e:'#221527', n:'Aubergine' },
    '227,229,248': { p:'#222845', e:'#151a2e', n:'Twilight' },
    '245,226,240': { p:'#3b1e37', e:'#271324', n:'Mulberry' },
    '236,232,238': { p:'#2c2830', e:'#1c1920', n:'Dusk' }
  };""", "8.20 the four papers' night faces when the night comes")

# ---- 8.56 (17 December 2026): four new papers, White, Light grey, Dark grey and Black. Her words of 14 December: "I want you to add a
#      white, light grey, dark grey, and black colour shades to the sticky notes colour shades on all of my apps's Schedae panel. I have
#      made this request many times and I really want to see it done. I want those colour shades shown on both Day and Night mode inside
#      of my apps." On the preview she first chose B (each paper keeps its day shade by night). On 17 December she asked instead: "please
#      only show the dark colour shades of the sticky notes on Night mode and keep the light ones on Day mode." So by day the four keep
#      their own shades, and by night each turns to its own dark twin, as every other paper already does (the preview's choice A): White
#      becomes Moonstone, Light grey becomes Pewter and Dark grey becomes Graphite, and Black stays a true black. By day White and Light
#      grey carry dark writing and Dark grey and Black light writing; by night all four carry light writing (modules/r448.js). A dark
#      paper by day keeps a faint lit edge in place of the bright one a light paper has (warm on Dark grey, neutral on Black). The night
#      map marks the four (k:1), so their twins go only on a note or a paper dot, never on another white or grey gradient. ----
edit('  {id:"heather", name:"Heather", night:"Dusk", bg:"linear-gradient(180deg, #ece8ee, #ddd7e1)"}];',
     '  {id:"heather", name:"Heather", night:"Dusk", bg:"linear-gradient(180deg, #ece8ee, #ddd7e1)"},\n'
     '  {id:"white", name:"White", night:"Moonstone", bg:"linear-gradient(180deg, #ffffff, #fafafa)"},\n'
     '  {id:"lightgrey", name:"Light grey", night:"Pewter", bg:"linear-gradient(180deg, #e3e5e8, #d4d7dc)"},\n'
     '  {id:"darkgrey", name:"Dark grey", night:"Graphite", bg:"linear-gradient(180deg, #4b4f56, #3e4249)"},\n'
     '  {id:"black", name:"Black", night:"Black", bg:"linear-gradient(180deg, #0d0d0d, #000000)"}];',
     "8.56 four new papers: White, Light grey, Dark grey and Black")
edit('wisteria:"#ebe2f5",hydrangea:"#e3e5f8",orchid:"#f5e2f0",heather:"#ece8ee"};',
     'wisteria:"#ebe2f5",hydrangea:"#e3e5f8",orchid:"#f5e2f0",heather:"#ece8ee",white:"#ffffff",lightgrey:"#e3e5e8",darkgrey:"#4b4f56",black:"#0d0d0d"};',
     "8.56 the four new papers' flat faces")
edit('wisteria:1,hydrangea:1,orchid:1,heather:1};',
     'wisteria:1,hydrangea:1,orchid:1,heather:1,white:1,lightgrey:1,darkgrey:1,black:1};',
     "8.56 a note keeps its new paper when the app opens again")
edit(' body[data-theme="night"] [data-sn-col="heather"],body[data-theme="night"] [data-paper-dot="heather"]{background:#2c2830 !important}',
     ' body[data-theme="night"] [data-sn-col="heather"],body[data-theme="night"] [data-paper-dot="heather"]{background:#2c2830 !important}'
     ' body[data-theme="night"] [data-sn-col="white"],body[data-theme="night"] [data-paper-dot="white"]{background:#464646 !important}'
     ' body[data-theme="night"] [data-sn-col="lightgrey"],body[data-theme="night"] [data-paper-dot="lightgrey"]{background:#34373d !important}'
     ' body[data-theme="night"] [data-sn-col="darkgrey"],body[data-theme="night"] [data-paper-dot="darkgrey"]{background:#27292e !important}'
     ' body[data-theme="night"] [data-sn-col="black"],body[data-theme="night"] [data-paper-dot="black"]{background:#0d0d0d !important}',
     "8.56 the four new papers' dots by night in their dark twins")
edit("""    '236,232,238': { p:'#2c2830', e:'#1c1920', n:'Dusk' }
  };""", """    '236,232,238': { p:'#2c2830', e:'#1c1920', n:'Dusk' },
    '255,255,255': { p:'#464646', e:'#2d2d2d', n:'Moonstone', k:1, l:1 },
    '227,229,232': { p:'#34373d', e:'#212327', n:'Pewter', k:1 },
    '75,79,86': { p:'#27292e', e:'#18191c', n:'Graphite', k:1 },
    '13,13,13': { p:'#0d0d0d', e:'#000000', n:'Black', k:1, l:1, g:'radial-gradient(circle at 34% 28%,rgba(255,255,255,.12) 0%,rgba(255,255,255,.04) 38%,rgba(255,255,255,0) 58%,rgba(0,0,0,.3) 100%)' }
  };""", "8.56 the four new papers by night: each its own dark twin, Black a true black")
edit("""          var n = nightOf(st, true);
          if (!n) continue;""",
     """          var n = nightOf(st, true);
          if (!n) continue;
          if (n.k && !(els[i].hasAttribute('data-sn-col') || els[i].hasAttribute('data-paper-dot'))) continue;""",
     "8.56 the new papers' night twins go on paper dots only, never on another white or grey gradient in a menu or panel")
edit("""    return 'inset 0 2px 0 rgba(255,255,255,0.72), ' +
           'inset 2px 0 0 rgba(255,255,255,0.42), ' +""",
     """    var lm = /(\\d+),(\\d+),(\\d+)/.exec(darken(face, 1) || ''),
        dk = lm && (0.2126 * lm[1] + 0.7152 * lm[2] + 0.0722 * lm[3]) < 128,
        nb = darken(face, 1) === 'rgb(13,13,13)';
    return (nb ? 'inset 0 2px 0 rgba(255,255,255,0.12), inset 2px 0 0 rgba(255,255,255,0.06), '
          : dk ? 'inset 0 2px 0 rgba(255,246,228,0.16), inset 2px 0 0 rgba(255,246,228,0.08), '
               : 'inset 0 2px 0 rgba(255,255,255,0.72), inset 2px 0 0 rgba(255,255,255,0.42), ') +""",
     "8.56 a dark paper by day keeps a faint lit edge (neutral on Black)")
# 8.56, the same day: White truly white and Black truly black, with no tint. Her words (17 December 2026): "The white sticky notes do not
#      look white at all.", "Neither does the black sticky notes." and "These colours do not look right, the white and black colours look
#      tinted and off. I want them fixed on all of the apps please." White's face was pure white, but its edges were a mid grey (the face
#      taken down by a third), its head a blue-grey and its dot shaded grey; Black was a charcoal (#202124) with warm lit edges. Now White's
#      edges are a pale grey, Black is a true black (#0d0d0d) whose dot keeps only a faint light, and Moonstone (White by night) and Black
#      take a neutral lit edge by night. (Their writing, heads and dots are set in modules/r448.js.)
edit("""    var w2 = darken(face, 0.66);""",
     """    var w2 = darken(face, 1) === 'rgb(255,255,255)' ? 'rgb(224,224,224)' : darken(face, 0.66);""",
     "8.56 White's edges a pale grey, so the paper reads as white")
edit("""          els[i].style.setProperty('background', 'radial-gradient(circle at 34% 28%,rgba(255,255,255,.34) 0%,rgba(255,255,255,.10) 38%,rgba(255,255,255,0) 58%,rgba(0,0,0,.22) 100%),' + n.p, 'important');""",
     """          els[i].style.setProperty('background', (n.g || 'radial-gradient(circle at 34% 28%,rgba(255,255,255,.34) 0%,rgba(255,255,255,.10) 38%,rgba(255,255,255,0) 58%,rgba(0,0,0,.22) 100%)') + ',' + n.p, 'important');""",
     "8.56 Black's dot by night keeps its own faint light")
edit("""        'inset 0 2px 0 ' + LIT_TOP + ', inset 2px 0 0 ' + LIT_SIDE + ', ' +""",
     """        'inset 0 2px 0 ' + (night.l ? 'rgba(255,255,255,0.10)' : LIT_TOP) + ', inset 2px 0 0 ' + (night.l ? 'rgba(255,255,255,0.05)' : LIT_SIDE) + ', ' +""",
     "8.56 Moonstone and Black by night take a neutral lit edge")

# 8.86 (24 December 2026): the sticky notes' two sweeps no longer search the page at rest, at the owner's words of 3 December 2026 (source/README.md)
#      ("I think that Phaistos or Ingenium might be overheating my devices again, please find the issue and fix it at the root so that
#      it doesn't happen again"). Measured on 24 December with the browser's own profiler, 20 seconds at rest on 8.84's built page: the
#      tick of ing-note-dress (p13) and the sweep of ing-note-edges (p14) each searched the whole page for its notes every 0.7 seconds,
#      some 16 to 19 ms of every 20 seconds each, at rest too. Every note is made by makeStickyCard and put in #notesLayer, and nothing
#      else makes one, so each now watches that layer alone, as the night papers' script p15 already does, and reads only what comes
#      into it; with no layer the old timer stays. modules/r370.js watches the same layer (8.86).
edit("""  function boot() { tick(); setInterval(tick, 700); }
""",
     """  /* 8.86: the sweep runs when something comes into the notes layer, not every 0.7 seconds. Every note is made by
     makeStickyCard, dressed by the hook above as it is made, and put in #notesLayer, so one watch on that layer (as the
     night papers' script p15 keeps) catches a note that came any other way, at rest too, and the page is no longer
     searched every 0.7 seconds for nothing. The hook is tried again only until it holds; with no layer the old timer stays. */
  function dressAdded(muts) {
    for (var i = 0; i < muts.length; i++) {
      var added = muts[i].addedNodes;
      for (var j = 0; j < added.length; j++) {
        var n = added[j];
        if (!n || n.nodeType !== 1) continue;
        if (n.classList && n.classList.contains('sticky-note')) dress(n);
        else if (n.querySelectorAll) {
          var q = n.querySelectorAll('.sticky-note');
          for (var k = 0; k < q.length; k++) dress(q[k]);
        }
      }
    }
  }

  function boot() {
    tick();
    var layer = document.getElementById('notesLayer');
    if (!layer || !window.MutationObserver) { setInterval(tick, 700); return; }
    if (!window.__ingDressHooked) {
      var hk = setInterval(function () { hookCards(); if (window.__ingDressHooked) clearInterval(hk); }, 700);
    }
    try { new MutationObserver(dressAdded).observe(layer, { childList: true, subtree: true }); }
    catch (e) { setInterval(tick, 700); }
  }
""",
     "8.86 the notes' dress watches the notes layer, not a timer")
edit("""  sweep();
  setInterval(sweep, 700);
})();

;try{window.__ingParts["p14"]="running";}catch(_){}""",
     """  sweep();
  /* 8.86: a new note's edges are fitted when it comes into the notes layer, not by a search of the page every 0.7 seconds:
     every note is put in #notesLayer (makeStickyCard), so one watch on that layer catches each one, at rest too, and
     outfit() still passes over a note already fitted. With no layer the old timer stays. */
  (function () {
    var layer = document.getElementById('notesLayer');
    function fit(muts) {
      for (var i = 0; i < muts.length; i++) {
        var added = muts[i].addedNodes;
        for (var j = 0; j < added.length; j++) {
          var n = added[j];
          if (!n || n.nodeType !== 1) continue;
          if (n.classList && n.classList.contains('sticky-note')) outfit(n);
          else if (n.querySelectorAll) {
            var q = n.querySelectorAll('.sticky-note');
            for (var k = 0; k < q.length; k++) outfit(q[k]);
          }
        }
      }
    }
    if (!layer || !window.MutationObserver) { setInterval(sweep, 700); return; }
    try { new MutationObserver(fit).observe(layer, { childList: true, subtree: true }); }
    catch (e) { setInterval(sweep, 700); }
  })();
})();

;try{window.__ingParts["p14"]="running";}catch(_){}""",
     "8.86 the notes' edges watch the notes layer, not a timer")

# ---- 8.88 (heat, at its root): IngGate (boot/gate.js, the page's first script) takes every repeating timer under a minute off its
#      own clock while Ingenium rests or is hidden, and runs them all once every 30 seconds. These of the base page keep their own clock
#      at rest (IngGate.every, a setInterval kept): Clepsydra, which counts its seconds by ticks; the clock in the top bar and on Focus;
#      training and the line-up's jobs as they go; a chat that waits for an answer; the guided tour's typing. And the presence log,
#      which looked every second so as to write once a minute, is now set once a minute, at the minute (one wake in place of sixty) ----
_KEEP = '(window.IngGate?IngGate.every:setInterval)('
for _old, _why in (
        ('mer)clearInterval(pomo.timer);pomo.timer=setInterval(pomoTick', 'Clepsydra (it counts its seconds by ticks)'),
        ('  setInterval(function(){supClock();', 'the clock in the top bar and on Focus'),
        ('      stop();poll=setInterval(tick,1000)', 'training, as it goes'),
        ('  trainWatchT=setInterval(function(){Promise.resolve(a.train_status())', 'training, its end'),
        ('    var w=setInterval(function(){var ms=curMsgs(),m=ms[ms.length-1];', 'a chat that waits for an answer'),
        ('    var tick=setInterval(function(){if(!lineupJobs[key]', "the line-up's jobs"),
        ('    var iv=setInterval(function(){if(k>=TOUR_Q.length)', "the guided tour's typing"),
        ('    var iv2=setInterval(function(){\n      if(i<th.length)', "the guided tour's thinking"),
        ('    var iv3=setInterval(function(){if(k2<TOUR_STEPS_TEXT.length)', "the guided tour's steps"),
        ):
    edit(_old, _old.replace('setInterval(', _KEEP, 1), '8.88 kept at rest: ' + _why)
edit('  __presTick=setInterval(function(){try{if(Date.now()%60000<1100){presenceAccrue();saveState();}}catch(e){}},1000);',
     '  (function presMin(){__presTick=setTimeout(function(){try{presenceAccrue();saveState();}catch(e){}presMin();},60050-Date.now()%60000);})();',
     '8.88 the presence log once a minute, at the minute')

# ---- 8.89 (heat, at its root, the rest of it): Clepsydra running at rest still woke the page about 14 times a second (8.88's release
#      checks, t_888_rest_wakes: 431 wakes in 30 seconds), because its tick wrote its time, its phase, its key and the clock in the top
#      bar afresh each second, whole elements and classes included, and five watchers of new elements answered each write with a timer
#      of their own. Now only what has changed is written, and the seconds go into their own text, which those watchers do not watch;
#      the door's watch at the start and the apps' look in Settings (r187) wait at rest, as 8.88's other looks do ----
edit('function pomoRender(){\n  var t=document.getElementById("pomo-time");if(t)t.textContent=pomoFmt(pomo.remaining);\n'
     '  var ph=document.getElementById("pomo-phase");if(ph)ph.textContent=pomoPhaseLabel();\n',
     '/* 8.89: Clepsydra writes only what has changed, and its seconds into their own text, so that the page\'s watchers of new\n'
     '   elements do not wake each second while the clock runs at rest */\n'
     'function ingTxt(e,s){if(!e)return;s=String(s);if(e.__ingT===s&&e.firstChild)return;e.__ingT=s;e.textContent=s;}\n'
     'function ingNum(e,s){if(!e)return;s=String(s);var c=e.firstChild;if(c&&c.nodeType===3&&!c.nextSibling){if(c.data!==s)c.data=s;}else if(e.textContent!==s)e.textContent=s;}\n'
     'function ingAttr(e,k,v){if(!e)return;v=String(v);if(e.getAttribute(k)!==v)e.setAttribute(k,v);}\n'
     'function pomoRender(){\n  var t=document.getElementById("pomo-time");ingNum(t,pomoFmt(pomo.remaining));\n'
     '  var ph=document.getElementById("pomo-phase");ingTxt(ph,pomoPhaseLabel());\n',
     '8.89 Clepsydra: its time and phase written only when changed')
edit('    fg.setAttribute("stroke-dashoffset",C*(1-pomo.remaining/total));\n'
     '    fg.style.stroke=(pomo.phase==="focus")?"var(--accent)":"var(--gold-line)";}',
     '    ingAttr(fg,"stroke-dashoffset",C*(1-pomo.remaining/total));\n'
     '    var sk=(pomo.phase==="focus")?"var(--accent)":"var(--gold-line)";if(fg.__ingS!==sk){fg.__ingS=sk;fg.style.stroke=sk;}}',
     '8.89 Clepsydra: its ring written only when changed')
edit('  var tg=document.getElementById("pomo-toggle");if(tg)tg.textContent=pomo.running?"Pause":"Start";\n'
     '  var dd=document.getElementById("pomo-dots");if(dd)dd.innerHTML=pomoDotsHTML();\n'
     '  var td=document.getElementById("pomo-today");if(td)td.textContent=pomoTodayText();}',
     '  var tg=document.getElementById("pomo-toggle");ingTxt(tg,pomo.running?"Pause":"Start");\n'
     '  var dd=document.getElementById("pomo-dots");if(dd){var dh=pomoDotsHTML();if(dd.__ingH!==dh){dd.__ingH=dh;dd.innerHTML=dh;}}\n'
     '  var td=document.getElementById("pomo-today");ingTxt(td,pomoTodayText());}',
     '8.89 Clepsydra: its key, its sets and its day written only when changed')
edit('function pomoPill(){\n  try{supClock();}catch(e){}\n  var fab=$("fabTimer");if(!fab)return;\n  fab.title=pomo.running?("Clepsydra: "+pomoFmt(pomo.remaining)+" left. Tap to still the water."):"Clepsydra: the focus clock";\n  fab.setAttribute("aria-label",fab.title);\n  fab.classList.remove("pomo-idle","pomo-live","pomo-dot");\n  var mode=pomo.running?(state.clep.fabLive?"live":"dot"):"idle";\n  fab.classList.add("pomo-"+mode);\n  var clock=\'<span class="glyph-only" style="font-size:36px;line-height:1;display:inline-block">⏳</span>\';\n  if(mode==="live"){\n    fab.innerHTML=clock+\'<svg class="horo-ring" width="46" height="46" viewBox="0 0 46 46"><circle class="track" cx="23" cy="23" r="20" fill="none" stroke-width="3"></circle><circle class="prog" id="horo-arc" cx="23" cy="23" r="20" fill="none" stroke-width="3" stroke-linecap="round" transform="rotate(-90 23 23)" stroke-dasharray="125.66" stroke-dashoffset="0"></circle></svg><span class="horo-num" id="horo-num"></span>\';\n    var total=pomoPhaseLen(pomo.phase)||1,arc=document.getElementById("horo-arc"),num=document.getElementById("horo-num");\n    if(arc)arc.setAttribute("stroke-dashoffset",125.66*(1-pomo.remaining/total));\n    if(num)num.textContent=pomoFmt(pomo.remaining);\n  }else if(mode==="dot"){\n    fab.innerHTML=clock+\'<span class="horo-dot"></span>\';\n  }else{\n    fab.innerHTML=clock;\n  }}\n',
     'function pomoPill(){\n  try{supClock();}catch(e){}\n  var fab=$("fabTimer");if(!fab)return;\n  var tt=pomo.running?("Clepsydra: "+pomoFmt(pomo.remaining)+" left. Tap to still the water."):"Clepsydra: the focus clock";\n  if(fab.title!==tt)fab.title=tt;\n  var al=pomo.running?("Clepsydra: "+Math.ceil(pomo.remaining/60)+" min left. Tap to still the water."):"Clepsydra: the focus clock";\n  if(fab.__ingAl!==al){fab.__ingAl=al;fab.setAttribute("aria-label",al);}\n  var mode=pomo.running?(state.clep.fabLive?"live":"dot"):"idle";\n  if(fab.__ingMode!==mode||!fab.firstChild||!fab.classList.contains("pomo-"+mode)){fab.__ingMode=mode;\n    fab.classList.remove("pomo-idle","pomo-live","pomo-dot");\n    fab.classList.add("pomo-"+mode);\n    var clock=\'<span class="glyph-only" style="font-size:36px;line-height:1;display:inline-block">⏳</span>\';\n    if(mode==="live")fab.innerHTML=clock+\'<svg class="horo-ring" width="46" height="46" viewBox="0 0 46 46"><circle class="track" cx="23" cy="23" r="20" fill="none" stroke-width="3"></circle><circle class="prog" id="horo-arc" cx="23" cy="23" r="20" fill="none" stroke-width="3" stroke-linecap="round" transform="rotate(-90 23 23)" stroke-dasharray="125.66" stroke-dashoffset="0"></circle></svg><span class="horo-num" id="horo-num"></span>\';\n    else if(mode==="dot")fab.innerHTML=clock+\'<span class="horo-dot"></span>\';\n    else fab.innerHTML=clock;}\n  if(mode==="live"){var total=pomoPhaseLen(pomo.phase)||1;\n    ingAttr(document.getElementById("horo-arc"),"stroke-dashoffset",125.66*(1-pomo.remaining/total));\n    ingNum(document.getElementById("horo-num"),pomoFmt(pomo.remaining));}}\n',
     '8.89 Clepsydra: its side key made again only when its kind changes; its arc and seconds in place')
# (the base page's words: names.py makes Focus Vesta later, and its phrase '". Tap to open Focus."' stays whole here)
edit('  t.textContent=s;p.title="The time"+(pomo&&pomo.running?", and your focus timer":"")+". Tap to open Focus.";}',
     '  if(t.__ingT!==s||!t.firstChild){t.__ingT=s;t.textContent=s;}var tl="The time"+(pomo&&pomo.running?", and your focus timer":"")+". Tap to open Focus.";if(p.__ingL!==tl){p.__ingL=tl;p.title=tl;}}',
     '8.89 the clock in the top bar written only when changed')
edit('      if(Date.now()-t0>60000){H.classList.remove("ing-doorwait");return;}setTimeout(chk,250);}',
     '      if(Date.now()-t0>60000){H.classList.remove("ing-doorwait");return;}(window.IngGate?IngGate.later:setTimeout)(chk,250);}',
     '8.89 the door\'s watch at the start waits at rest')

# ---- 8.90 (speed, 26 December 2026): a new page starts at its top at once. Since 6.45 the page went back to its top with a smooth scroll
#      when it had been scrolled down, a third of a second during which the new page was painted again at every frame; the owner's words
#      (25 December 2026): "the apps are still lagging and take a while to go to a new page or paint a page". Notes and the parked
#      thoughts still glide into view (they are not a change of page). ----
edit('  requestAnimationFrame(function(){if((window.scrollY||document.documentElement.scrollTop||0)>0)window.scrollTo({top:0,behavior:state.motion==="minimal"?"auto":"smooth"});});}\nwindow.go=go;',
     '  requestAnimationFrame(function(){if((window.scrollY||document.documentElement.scrollTop||0)>0)window.scrollTo({top:0,behavior:"auto"});});}\nwindow.go=go;',
     "8.90 a new page starts at its top at once")
# ---- 8.90 (speed): a desk too large for the browser's small store (about 5 MB) is no longer offered to it at every save. Each save turned
#      the whole desk into text and offered it to the small store twice; both refused, at 8 to 9 ms each with an eight-megabyte desk
#      (measured in Chromium), and the desk then went to the larger store, as it still does. Once refused, a desk as large or larger is
#      sent straight to the larger store (and to the app's copy on disk), and the small store is asked again once a minute, or as soon
#      as a smaller desk is saved. A refused write left the old copy in the small store; so does a write not offered. ----
edit('  var lsOk=true;\n  if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);}\n    catch(e1){try{SNAPRING.forEach(function(k){localStorage.removeItem(k);});localStorage.setItem(KEY,raw);}catch(e2){lsOk=false;ingStoreFull();}}}\n  else memStore[KEY]=raw;',
     '  var lsOk=true;\n  if(HAS_LS&&raw.length>=saveState._full&&Date.now()-saveState._fullAt<60000)lsOk=false;\n  else if(HAS_LS){try{localStorage.setItem(KEY,raw);ingNoteSnapshot(raw);saveState._full=Infinity;}\n    catch(e1){try{SNAPRING.forEach(function(k){localStorage.removeItem(k);});localStorage.setItem(KEY,raw);saveState._full=Infinity;}\n      catch(e2){lsOk=false;saveState._full=Math.min(saveState._full||Infinity,raw.length);saveState._fullAt=Date.now();ingStoreFull();}}}\n  else memStore[KEY]=raw;',
     "8.90 a desk the small store refused is not offered to it at every save")

for old, new, label, times in EDITS:
    n = out.count(old)
    if n != times:
        sys.exit("edit %r: found %d times, not %d" % (label, n, times))
    out = out.replace(old, new)

# ---- R104: the icons are the layered seal standing still (drawn by icon/gen_icons.py) ----
PI = json.load(open(os.path.join(HERE, "..", "icon", "new", "out", "page_icons.json")))
# 6.7: the Home Screen icon (an iPhone or iPad adds the page with it) stands on white, as the owner asked, not on the black an
# iPhone puts behind a clear corner (build/icons, the same seals composited on white)
for _v in ("day", "night"):
    PI["tab"][_v][1] = "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "icons", "apple_touch_%s.png" % _v), "rb").read()).decode()
_fav = re.compile(r'var I=\{"day": \[.*?\]\}\[dark\?"night":"day"\];', re.S)
if len(_fav.findall(out)) != 1:
    sys.exit("edit tab icons: not found once")
out = _fav.sub(lambda m: 'var I=' + json.dumps(PI["tab"]) + '[dark?"night":"day"];', out)

# ---- R107: the master seal's picture (the approved crest, by day, for documents printed on white) ----
_ms = json.load(open(os.path.join(HERE, "master_seal.json")))
_sd = re.compile(r'(<script type="application/json" id="ing-seals-data">)(.*?)(</script>)', re.S)
_m = _sd.search(out)
if not _m:
    sys.exit("seal data: not found")
_seals = json.loads(_m.group(2))
_seals["master"] = _ms["day"]
# 9.19: and by Night, where the Offline Project is one of her apps (the master edition, not the lean copy The Forge carries): its logo
# on every page that shows her apps follows the light (modules/r277.js, modules/r480.js)
if editions.carries_apps(ED) and os.environ.get("ING_LEAN") != "1":
    _seals["masterN"] = _ms["night"]
# 6.55: Lakay's seal (its Spiral laid flat, apps/lakay_mark.py), where Lakay is carried: the master edition, not the lean copy The Forge carries
_LAKAY_MARK = None
if editions.carries_apps(ED) and os.environ.get("ING_LEAN") != "1" and os.path.exists(os.path.join(HERE, "apps", "builtin", "lakay_mark.json")):
    _LAKAY_MARK = json.load(open(os.path.join(HERE, "apps", "builtin", "lakay_mark.json")))
    _seals["lakay"] = _LAKAY_MARK["seal"]["day"]
    _seals["lakayN"] = _LAKAY_MARK["seal"]["night"]  # 6.83: Lakay's Spiral by night too, wherever it is shown (modules/r277.js)
# 7.65: Clavis's seal (its gold key on its ivory face, laid flat at 256 pixels by day and by night, apps/clavis_bring.py), where
# Clavis is carried: the master edition, not the lean copy The Forge carries
_CLAVIS_MARK = None
if editions.carries_apps(ED) and os.environ.get("ING_LEAN") != "1" and os.path.exists(os.path.join(HERE, "apps", "builtin", "clavis_mark.json")):
    _CLAVIS_MARK = json.load(open(os.path.join(HERE, "apps", "builtin", "clavis_mark.json")))
    _seals["clavis"] = _CLAVIS_MARK["seal"]["day"]
    _seals["clavisN"] = _CLAVIS_MARK["seal"]["night"]
# 8.36: Phaistos's golden Phi (the logo its own page wears) and Nexus's gold knot round its sapphire (Nexus-Mac's art/logo, by day and
# by night), each laid flat at 256 pixels, where they are carried: the master edition, not the lean copy The Forge carries
_MORE_MARKS = {}
for _mk in ("phaistos", "nexus"):
    _mp = os.path.join(HERE, "apps", "builtin", _mk + "_mark.json")
    if editions.carries_apps(ED) and os.environ.get("ING_LEAN") != "1" and os.path.exists(_mp):
        _MORE_MARKS[_mk] = json.load(open(_mp))
        _seals[_mk] = _MORE_MARKS[_mk]["seal"]["day"]
        _seals[_mk + "N"] = _MORE_MARKS[_mk]["seal"]["night"]
out = out[:_m.start(2)] + json.dumps(_seals) + out[_m.end(2):]

MARK = '<script>/* R95: every part has now wrapped'
assert out.count(MARK) == 1
# ---- R118 (17 October 2026): the full Tabula and Abacus, her own single-page apps (the same files Carpe Diem carries),
#      ride inside the page as base64 text and open in a frame on their pages ----
import base64 as _b64
_apps = ""
# 6.27: only the editions with the five apps carry them (the master and full editions; editions.carries_desk)
for _name in (("tabula", "abacus", "slides", "scriba", "fontes") if editions.carries_desk(ED) else ()):  # R123: Imago (slides), Scriba and Fontes too
    _html = open(os.path.join(HERE, "apps", _name + ".html"), encoding="utf-8").read()
    if _name == "tabula":  # R124 to 6.8.1, and 8.42: every fix Tabula has had, in order, in one list (apps/tabula_chain.py):
        # R124 every part of a document kept; R127 a thesis of 100,000 words; R128 paragraphs that run on across pages; R129 the
        # raised pages; R130 footnotes at each page's foot; R132 the larger store; 6.8.1 no "Header" and "Footer" words in its
        # files, and a ribbon that works at the first press; 8.42 the Comments and the Header and Footer by night, raised comment
        # cards, no empty Header or Footer on a file opened from the device, the bar of Write, Documents, Daily and Conversations
        # folding away, and no grey strip at the top. Her words (8 December 2026): "I want the Tabula fixes to be applied to all
        # of my apps and editions that carry Tabula across the board, not just limited to Ingenium's Tabula." Clavis takes its
        # Desk's Tabula from the same list (its tools/tabula_from_ingenium.py), so a fix made once reaches every Tabula.
        import importlib.util as _ilu
        _tc = _ilu.spec_from_file_location("tabula_chain", os.path.join(HERE, "apps", "tabula_chain.py"))
        _tcm = _ilu.module_from_spec(_tc); _tc.loader.exec_module(_tcm)
        _html = _tcm.patch_all(_html)
    if _name == "slides":  # 6.8.1: Imago's size list sets the size chosen, on selected words and on those typed next (apps/imago_ribbon_patch.py)
        import importlib.util as _ilu
        _ir = _ilu.spec_from_file_location("imago_ribbon_patch", os.path.join(HERE, "apps", "imago_ribbon_patch.py"))
        _irm = _ilu.module_from_spec(_ir); _ir.loader.exec_module(_irm)
        _html = _irm.patch(_html)
    if _name == "abacus":  # 6.8.1: its ribbon on every cell selected, its decimals one place at a time, kept at once (apps/abacus_ribbon_patch.py)
        import importlib.util as _ilu
        _ar = _ilu.spec_from_file_location("abacus_ribbon_patch", os.path.join(HERE, "apps", "abacus_ribbon_patch.py"))
        _arm = _ilu.module_from_spec(_ar); _ar.loader.exec_module(_arm)
        _html = _arm.patch(_html)
    # 6.8.1: the seal studio, the watermark and the Word files take the house they are carried in: Ingenium's seal, name and
    # colour in the master edition only; in every other edition no seal, and "Your own" (apps/house_patch.py)
    if _name in ("tabula", "abacus", "slides"):
        import importlib.util as _ilu
        _hp = _ilu.spec_from_file_location("house_patch", os.path.join(HERE, "apps", "house_patch.py"))
        _hpm = _ilu.module_from_spec(_hp); _hp.loader.exec_module(_hpm)
        _house = {"name": "Ingenium", "word": "INGENIUM" if ED == "master" else "", "accent": "#4E2C8A", "tag": "",
                  "png": ("data:image/png;base64," + _seals["ingenium"]["b64"]) if ED == "master" else None}
        _html = _hpm.patch(_name, _html, _house)
    # 6.8.1: in an edition other than the owner's, the app stores under its own name, so it never reads her signatures,
    # marks, letterheads or documents kept by her own copy at the same address (storage_shim.py)
    if ED != "master":
        import storage_shim as _ss
        _hi = _html.find("<head>")  # before every script of the app: several come before its character set line
        if _hi < 0 or _hi > 4000:
            sys.exit(_name + ": its <head> was not found near its start")
        _html = _html[:_hi + 6] + _ss.shim(ED) + _html[_hi + 6:]
    # 6.7 (security audit): what each app takes in from a file, a stored or restored document or another window goes
    # through the strict sanitiser the frame carries (apps/safe_import_patch.py)
    import importlib.util as _ilu
    _sip = _ilu.spec_from_file_location("safe_import_patch", os.path.join(HERE, "apps", "safe_import_patch.py"))
    _sipm = _ilu.module_from_spec(_sip); _sip.loader.exec_module(_sipm)
    _html = _sipm.patch(_name, _html)
    # 9.12 (31 December 2026): the rooms brought up to standard (apps/rooms_std.py and apps/tabfix.py, Ingenium's own copies of Carpe Diem
    # 1122's fixes). Her words (30 December 2026): "There is white chunk or light grey almost white section area that flashes at the bottom
    # of Tabula's page when I am typing on the paper inside of the page ... I want the same done for Abacus, Imago, Scriba and Fontes."
    # Tabula's real pages height is held at once (no pale band at the foot of the page while typing); by Night Tabula's status bar,
    # Imago's ribbon, tabs, boxes and dividers, Abacus's formula examples and sheet tab; faint Day labels; a room in its own window keeps
    # Night. Ingenium's Scriba and Fontes passed every check and are not changed.
    if _name in ("tabula", "abacus", "slides"):
        import importlib.util as _ilu
        if os.path.join(HERE, "apps") not in sys.path:
            sys.path.insert(0, os.path.join(HERE, "apps"))
        _rs = _ilu.spec_from_file_location("rooms_std", os.path.join(HERE, "apps", "rooms_std.py"))
        _rsm = _ilu.module_from_spec(_rs); _rs.loader.exec_module(_rsm)
        _html, _rnotes = _rsm.PATCH["imago" if _name == "slides" else _name](_html)
        if len(_rnotes) != {"tabula": 4, "abacus": 2, "slides": 2}[_name]:
            sys.exit(_name + ": the rooms' standard was not applied whole: " + "; ".join(_rnotes))
    _apps += '<script type="text/plain" id="ing-app-' + _name + '">' + _b64.b64encode(_html.encode("utf-8")).decode("ascii") + '</script>\n'
# ---- R120 (17 October 2026): The Forge and Inkwell, carried inside the page (apps/builtin, from apps/update_builtin.py);
#      each is checked here against its own size and fingerprint before it rides along ----
import gzip as _gz, hashlib as _hl
_bi = json.load(open(os.path.join(HERE, "apps", "builtin", "builtin.json")))
# R124: ING_LEAN=1 builds the lean copy that The Forge carries: the same page without the apps Ingenium carries (a page
# cannot hold a full copy of an app that holds a full copy of it back)
if os.environ.get("ING_LEAN") == "1" or not editions.carries_apps(ED):  # 6.2: only the master edition carries the owner's apps
    _bi = {}
# 6.82 (11 November 2026): an app that carries a copy of itself rides without that copy's text, which the page puts back, letter
# for letter, when the app is wanted (self_copy.py, self_copy.js, modules/r275.js). Carpe Diem's (cd-self-src-data) was 18.9 MB
# of its 43.1 MB at 6.81, when the page had 0.85 MB left under 100 MiB. Proved here with the page's own code first; otherwise the
# app rides whole, as before.
_SELF_COPY = {"cd": "cd-self-src-data"}
_self_carried = False
for _k in [k for k in ("forge", "inkwell", "cd", "lakay", "clavis") if k in _bi]:  # R122: Carpe Diem rides along too; 6.55: and Lakay; 7.65: and Clavis
    _z = open(os.path.join(HERE, "apps", "builtin", _k + ".html.gz"), "rb").read()
    _raw = _gz.decompress(_z)
    if len(_raw) != _bi[_k]["size"] or _hl.sha256(_raw).hexdigest() != _bi[_k]["sha256"]:
        sys.exit("built-in " + _k + ": its size or fingerprint does not match builtin.json")
    _attrs = ""
    if _k in _SELF_COPY and os.environ.get("ING_SELF_WHOLE") != "1":
        import self_copy as _sc
        _cdx, _meta = _sc.compact(_raw, _SELF_COPY[_k])
        if _cdx is None:
            print("NOTE: built-in %s rides whole: %s" % (_k, _meta))
        else:
            _whole = len(_b64.b64encode(_z))
            _z = _gz.compress(_cdx, compresslevel=9, mtime=0)
            _attrs = ' data-self="%s"' % _sc.attr(_meta)
            _self_carried = True
            print("built-in %s rides without its copy of itself, proved with the page's own code: %d bytes in the page, not %d" % (_k, len(_b64.b64encode(_z)) + len(_attrs), _whole))
    _apps += '<script type="text/plain" id="ing-builtin-' + _k + '"' + _attrs + '>' + _b64.b64encode(_z).decode("ascii") + '</script>\n'
# ---- 8.34 (5 December 2026): an app of hers too large ever to ride inside the page (Phaistos's page alone is 70.5 MB), and any app added to
#      builtin.json from now on, is named here with nothing in it (data-carried-from): carried.py makes its file beside the page,
#      carried-ing-builtin-<key>.txt, from apps/builtin/<key>.html.gz when release.py writes the page into the repositories, as it
#      moves every other app of hers beside the page. Her words: "there should be no limits". Checked here as the others are. ----
import carried as _carried  # 8.77: an app's compressed page may be kept in parts (carried.library), Phaistos's from 3.70
for _k in [k for k in _bi if k not in ("forge", "inkwell", "cd", "lakay", "clavis")]:
    _zb = _carried.library(os.path.join(HERE, "apps", "builtin"), _k + ".html.gz")
    if _zb is None:
        sys.exit("built-in " + _k + ": builtin.json names it, and apps/builtin/" + _k + ".html.gz is not there, whole or in parts")
    _raw = _gz.decompress(_zb)
    _zb = None
    if len(_raw) != _bi[_k]["size"] or _hl.sha256(_raw).hexdigest() != _bi[_k]["sha256"]:
        sys.exit("built-in " + _k + ": its size or fingerprint does not match builtin.json")
    _raw = None
    _apps += '<script type="text/plain" id="ing-builtin-%s" data-carried-from="%s.html.gz"></script>\n' % (_k, _k)
    print("built-in %s is carried beside the page (carried.py)" % _k)
# ---- 8.54 (17 December 2026): the street of Babylon, live, opened from the Quiet Screen (modules/r447.js). Her words (14 December 2026):
#      "finally push the live interactive 3D rendition of Babylon and everything else from your latest previews into the app". Like Phaistos
#      it never rides inside the page: it is named here with nothing in it, and carried.py makes its file beside the page
#      (carried-ing-scene-babylon.txt) from apps/builtin/scene_babylon.html.gz; the page reads it only when the street is first opened, and
#      checks it then against the size and SHA-256 named here (apps/builtin/scene_babylon.json). Only where her apps ride (the master
#      edition), so the other editions and Phaistos carry neither the street nor its key.
#      8.60 (18 December 2026): the same block carries Babylon made anew as a whole city (Urbs, packed by tools/pack_urbs.py --mode app),
#      about 24 MB unpacked and 17 MB compressed, with its two stills for where 3D cannot be drawn.
#      9.17 (1 January 2027): in every edition, at her word of full parity across the editions (until 9.16 the master edition alone); the
#      lean copy The Forge carries still leaves it out. ----
if os.environ.get("ING_LEAN") != "1":
    _sm = json.load(open(os.path.join(HERE, "apps", "builtin", "scene_babylon.json")))
    _sp = os.path.join(HERE, "apps", "builtin", "scene_babylon.html.gz")
    if not os.path.exists(_sp):
        sys.exit("the street of Babylon: apps/builtin/scene_babylon.json names it, and apps/builtin/scene_babylon.html.gz is not there")
    _raw = _gz.decompress(open(_sp, "rb").read())
    if len(_raw) != _sm["size"] or _hl.sha256(_raw).hexdigest() != _sm["sha256"]:
        sys.exit("the street of Babylon: its size or fingerprint does not match apps/builtin/scene_babylon.json")
    _raw = None
    _apps += ('<script type="text/plain" id="ing-scene-babylon" data-size="%d" data-sha256="%s" data-carried-from="scene_babylon.html.gz"></script>\n'
              % (_sm["size"], _sm["sha256"]))
    print("Babylon, live (%s), is carried beside the page (carried.py), %.1f MB, for the Quiet Screen" % (_sm.get("title", "the street"), _sm["size"] / 1e6))
if _self_carried:  # the code that puts a copy back (pako's deflate and self_copy.js), read by modules/r275.js
    import self_copy as _sc
    _apps += '<script type="text/plain" id="ing-self-copy-src">' + _sc.source() + '</script>\n'
# ---- 8.24 (1 December 2026): Clavis, her search engine, in the full edition's browser at her word ("feel free to add Clavis to Ingenium's
#      full edition"): its page (apps/builtin, checked against builtin.json, carried with its size and fingerprint for modules/r430.js to
#      check again) and its astrolabe laid flat, by day and by night. The full edition's app library, Ingenia and every other page still
#      carry none of her apps (r120; editions.py, _no_clavis) ----
if ED == "full" and os.environ.get("ING_LEAN") != "1":
    _cbi = json.load(open(os.path.join(HERE, "apps", "builtin", "builtin.json")))["clavis"]
    _cz = open(os.path.join(HERE, "apps", "builtin", "clavis.html.gz"), "rb").read()
    _craw = _gz.decompress(_cz)
    if len(_craw) != _cbi["size"] or _hl.sha256(_craw).hexdigest() != _cbi["sha256"]:
        sys.exit("Clavis for the full edition's browser: its size or fingerprint does not match builtin.json")
    _cmk = json.load(open(os.path.join(HERE, "apps", "builtin", "clavis_mark.json")))["seal"]
    _apps += ('<script type="text/plain" id="wb-clavis-page" data-size="%d" data-sha256="%s" data-version="%s">' % (_cbi["size"], _cbi["sha256"], _cbi["version"])
              + _b64.b64encode(_cz).decode("ascii") + '</script>\n<script type="application/json" id="wb-clavis-seal">'
              + json.dumps({"day": "data:image/png;base64," + _cmk["day"]["b64"], "night": "data:image/png;base64," + _cmk["night"]["b64"]}) + '</script>\n')
    print("the full edition's browser carries Clavis %s (%d KB)" % (_cbi["version"], len(_cz) // 1024))
# ---- 6.77 (10 November 2026): the demonstrations the master edition carries (apps/demos, from apps/demos/make_demos.py), so The
#      Offline Project made in Fabrica holds demonstrations only (modules/r268.js, modules/r246.js). The owner's words: "I want the
#      Offline Project apps to only contain the apps demos and never the full version." Carpe Diem's Public sample rides along as
#      it stands; The Forge's demonstration as what differs from the lean Forge carried above; and Ingenium's own demo edition as
#      a recipe (demo_recipe.py), put into its slot by release.py, which builds the demo edition first (or here, for a test
#      build, from the page ING_DEMO_PAGE names). Each is checked against its size and fingerprint before it rides along. ----
_dm = None
if _bi:
    import demo_recipe as _dr
    _dd = os.path.join(HERE, "apps", "demos")
    _dm = json.load(open(os.path.join(_dd, "demos.json"), encoding="utf-8"))
    if "inkwell" in _bi:  # Inkwell has one edition: its own page, carried above (ing-builtin-inkwell), is its room's page
        _dm["inkwell"] = {k: _bi["inkwell"][k] for k in ("key", "title", "version", "date", "size", "sha256", "name") if k in _bi["inkwell"]}
        _dm["inkwell"]["edition"] = ""
    # Carpe Diem's Public sample, as what differs from the Carpe Diem carried above (apps/demos/make_cd_demo.py): carried whole it
    # took 7.6 MB, and the page came to more than GitHub keeps in one file (100 MiB). Put together here once, and checked.
    _z = open(os.path.join(_dd, "cd_demo.json.gz"), "rb").read()
    _raw = _gz.decompress(_z)
    if len(_raw) != _dm["cd"]["recipe"]["size"] or _hl.sha256(_raw).hexdigest() != _dm["cd"]["recipe"]["sha256"]:
        sys.exit("the Public sample of Carpe Diem: its recipe does not match apps/demos/demos.json")
    if "cd" not in _bi or _dm["cd"]["base"]["sha256"] != _bi["cd"]["sha256"]:
        sys.exit("the Public sample of Carpe Diem was made from another Carpe Diem than the one carried: run apps/demos/make_cd_demo.py again")
    _cdr = json.loads(_raw.decode("utf-8"))
    if _hl.sha256(_dr.patch(_gz.decompress(open(os.path.join(HERE, "apps", "builtin", "cd.html.gz"), "rb").read()), _cdr["ops"])).hexdigest() != _dm["cd"]["sha256"]:
        sys.exit("the Public sample of Carpe Diem did not come back whole from its recipe")
    _apps += '<script type="ingenium/recipe-gz" id="ing-demo-cd" data-bytes="%d">' % len(_raw) + _b64.b64encode(_z).decode("ascii") + '</script>\n'
    _z = open(os.path.join(_dd, "forge_demo.json.gz"), "rb").read()
    _raw = _gz.decompress(_z)
    if len(_raw) != _dm["forge"]["size"] or _hl.sha256(_raw).hexdigest() != _dm["forge"]["sha256"]:
        sys.exit("The Forge's demonstration: its size or fingerprint does not match apps/demos/demos.json")
    if _dm["forge"]["base"]["sha256"] != _bi["forge"]["sha256"]:
        sys.exit("The Forge's demonstration was made from another Forge than the one carried: run apps/demos/make_demos.py again")
    _apps += '<script type="ingenium/recipe-gz" id="ing-demo-forge" data-bytes="%d">' % len(_raw) + _b64.b64encode(_z).decode("ascii") + '</script>\n'
    _apps += _dr.slot() + "\n"
    # 8.11: and the Full and Gift editions' slots, filled by release.py with their recipes (modules/r268.js, modules/r420.js)
    _apps += _dr.slot(ident=_dr.SLOTS["full"]) + "\n" + _dr.slot(ident=_dr.SLOTS["gift"]) + "\n"
# ---- 6.48 (7 November 2026): what the master edition makes the Offline Project from (modules/r246.js): the hall, the devices'
#      pictures and the icons drawn from the master seal, written by source/offline_project/master_demo/make_op_data.py into
#      op_make.json. Only where her apps ride along (the master edition, not the lean copy The Forge carries). ----
if _bi:
    _op = open(os.path.join(HERE, "op_make.json"), encoding="utf-8").read().strip()
    json.loads(_op)  # it must read as it is written
    _apps += '<script type="application/json" id="op-make-data">' + _op.replace("</", "<\\/") + '</script>\n'
# ---- R136 (Ingenium 6.0, 20 October 2026): the shells Fabrica fills to make an APK and an IPA on the device (source/shells).
#      The Android shell is compiled by shells/android/build_dex.sh; the iPhone and iPad shell by GitHub's Macs
#      (.github/workflows/build-shells.yml), checked here against the fingerprint that build wrote beside it ----
_shells = os.path.normpath(os.path.join(HERE, "..", "shells", "out"))
_ios_rec = os.path.join(_shells, "ios-shell.json")
for _sid, _sf in (("ing-android-shell", "android-shell.dex"), ("ing-ios-shell", "ios-shell.zip")):
    _sp = os.path.join(_shells, _sf)
    if not os.path.isfile(_sp):
        print("no " + _sf + ": this page will make no " + ("APK" if "android" in _sid else "IPA"))
        continue
    _sb = open(_sp, "rb").read()
    if _sf == "ios-shell.zip" and os.path.isfile(_ios_rec):
        _rec = json.load(open(_ios_rec))["device"]
        if len(_sb) != _rec["bytes"] or _hl.sha256(_sb).hexdigest() != _rec["sha256"]:
            sys.exit("ios-shell.zip: its size or fingerprint does not match ios-shell.json")
    _apps += '<script type="ingenium/b64" id="' + _sid + '">' + _b64.b64encode(_sb).decode("ascii") + '</script>\n'
# ---- R170 (Ingenium 6.5, 24 October 2026): the Mac and Windows shells, so Fabrica makes an app for a Mac and for Windows on
#      the device too. Both are built by GitHub (.github/workflows/build-shells.yml), opened there as Fabrica fills them, and
#      checked here against the fingerprint that build wrote beside each ----
for _sid, _sf, _sj, _what in (("ing-mac-shell", "mac-shell.zip", "mac-shell.json", "Mac app"), ("ing-win-shell", "win-shell.exe", "win-shell.json", "Windows app")):
    _sp = os.path.join(_shells, _sf)
    if not os.path.isfile(_sp):
        print("no " + _sf + ": this page will make no " + _what)
        continue
    _sb = open(_sp, "rb").read()
    _rec = json.load(open(os.path.join(_shells, _sj)))
    if len(_sb) != _rec["bytes"] or _hl.sha256(_sb).hexdigest() != _rec["sha256"]:
        sys.exit(_sf + ": its size or fingerprint does not match " + _sj)
    _apps += '<script type="ingenium/b64" id="' + _sid + '">' + _b64.b64encode(_sb).decode("ascii") + '</script>\n'
# ---- R352 (Ingenium 7.62, 21 November 2026): each shell checks its page against its maker's signature at every start, with the
#      owner's public keys compiled in (shells/common/make_common.py writes them, with the line MARKER that names them). A release
#      carries only shells built with that check and with the keys of security/owner_keys.json: each must name MARKER ----
_common = json.load(open(os.path.join(HERE, "..", "shells", "common", "common.json"), encoding="utf-8"))
_marker = _common["marker"].encode("ascii")
_owner_kids = sorted(k["kid"] for k in json.load(open(os.path.join(HERE, "..", "security", "owner_keys.json"), encoding="utf-8"))["keys"])
if sorted(_common["kids"]) != _owner_kids:
    sys.exit("shells/common/common.json names other keys than security/owner_keys.json: run shells/common/make_common.py, then build the shells again")
def _shell_bytes(_f):
    import zipfile as _zf
    _p = os.path.join(_shells, _f)
    if not os.path.isfile(_p):
        return None
    if _f.endswith(".zip"):
        with _zf.ZipFile(_p) as _z:
            _exe = [n for n in _z.namelist() if n.endswith(".app/Shell") or n.endswith(".app/Contents/MacOS/Shell")]
            return b"".join(_z.read(n) for n in _exe) if _exe else b""
    return open(_p, "rb").read()
_unchecked = [_f for _f in ("android-shell.dex", "ios-shell.zip", "mac-shell.zip", "win-shell.exe") if (_shell_bytes(_f) is not None) and _marker not in _shell_bytes(_f)]
if _unchecked:
    _say = "these shells were not built with the check of their page and the owner's keys of now (" + ", ".join(_unchecked) + "): build them again (.github/workflows/build-shells.yml; the Android one with shells/android/build_dex.sh)"
    if os.environ.get("ING_RELEASE") == "1":
        sys.exit(_say)
    print("warning: " + _say)
# ---- R157 (Ingenium 6.2, 22 October 2026): Ingenium's eyes, the picture reader that needs no model that can see
#      (eyes/eyes.pack, made by eyes/make_eyes.py: TensorFlow.js, MobileNet v2 in eight bits, Tesseract and its English
#      data, all Apache-2.0), checked here against eyes.json. The lean copy the Forge carries leaves it out. ----
if os.environ.get("ING_LEAN") != "1":
    _em = json.load(open(os.path.join(HERE, "eyes", "eyes.json")))
    _eb = open(os.path.join(HERE, "eyes", "eyes.pack"), "rb").read()
    if len(_eb) != _em["pack"]["size"] or _hl.sha256(_eb).hexdigest() != _em["pack"]["sha256"]:
        sys.exit("eyes.pack: its size or fingerprint does not match eyes.json")
    _apps += '<script type="ingenium/b64" id="ing-eyes">' + _b64.b64encode(_eb).decode("ascii") + '</script>\n'
    # their authors' notices (eyes/NOTICE.txt) go with the pack, and Settings shows them
    _en = open(os.path.join(HERE, "eyes", "NOTICE.txt"), encoding="utf-8").read().replace("</", "<\\/")
    _apps += '<script type="text/plain" id="ing-eyes-notice">' + _en + '</script>\n'
out = out.replace(MARK, _apps + MARK, 1)
# ---- 6.2 (security): no signing key in any page. The kit store the page carries (the build files of the repositories, for
#      Fabrica's kits) once held the Android signing key and the note of its password; every file of that kind is taken out
#      here, whatever store the page was built with, and release.py never puts one in. A kit carries no key: GitHub signs
#      with the key kept in the repository's secrets (kits/guides/fire.md, section 7) ----
_KEYLIKE = re.compile(r"(^|/)signing/|\.(keystore|jks|p12|pfx|pem|key|mobileprovision)$|(^|/)(signing\.properties|SIGNING\.txt)$", re.I)
_kb = re.search(r'(<script id="ingenium-kit-bundle" type="ingenium/kit-bundle-gz" data-bytes=")(\d+)(">)([^<]*)(</script>)', out)
if _kb:
    _bundle = json.loads(_gz.decompress(_b64.b64decode(_kb.group(4))))
    _gone = [f["p"] for f in _bundle.get("files", []) if _KEYLIKE.search(f.get("p", ""))]
    if _gone:
        _bundle["files"] = [f for f in _bundle["files"] if not _KEYLIKE.search(f.get("p", ""))]
        _raw = json.dumps(_bundle, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        _new = _kb.group(1) + str(len(_raw)) + _kb.group(3) + _b64.b64encode(_gz.compress(_raw, compresslevel=9, mtime=0)).decode("ascii") + _kb.group(5)
        out = out[:_kb.start()] + _new + out[_kb.end():]
        print("the kit store: no signing key (%s left out)" % ", ".join(_gone))
mods = sorted(glob.glob(os.path.join(HERE, "modules", "*.js")))
mods = [m for m in mods if os.path.basename(m) not in editions.skip_modules(ED)]  # 6.2: what an edition leaves out
# R331 (7.44): in the master page, the modules the full edition leaves out (the owner's own: the Author Studio, Troubleshoot, her
# workshop and page, Lector's recipe, the Offline Project and its demonstrations, her build library, Ingenium's own rules) run in her
# own profile only. Each of their scripts is kept as text and run by the small script after it, in its place, unless another person's
# profile is open (boot/profiles_boot.js), so the page reads in the same order as before for her.
_OWNER_ONLY = (editions.skip_modules("full") - editions.skip_modules("master") - editions.GUEST_ONLY) if ED == "master" else set()  # 7.46: not the guest-only ones
_OWNER_RUN = ('<script>(function(){var s=document.currentScript,p=s&&s.previousElementSibling;'
              'if(window.__ingGuest||!p||p.type!=="text/ing-owner")return;var n=document.createElement("script");n.text=p.textContent;'
              's.parentNode.insertBefore(n,s);})();</script>')
def _owner_only(t):
    out, i = [], 0
    for m in re.finditer(r'<script>(.*?)</script>', t, re.S):
        out.append(t[i:m.start()]); out.append('<script type="text/ing-owner">' + m.group(1) + '</script>' + _OWNER_RUN); i = m.end()
    out.append(t[i:]); return "".join(out)
# 6.1 (21 October 2026): a release build (ING_RELEASE=1, set by release.py page) leaves out the modules held.json names:
# those still being finished, or not yet through their independent review. Every other build keeps them in.
if os.environ.get("ING_RELEASE") == "1" and os.path.exists(os.path.join(HERE, "held.json")):
    # 7.98: a name with or without its .js is held (7.97 listed "r403" and the build, looking for "r403.js", held nothing)
    _held = set((x if str(x).endswith(".js") else str(x) + ".js") for x in json.load(open(os.path.join(HERE, "held.json")))["modules"])
    mods = [m for m in mods if os.path.basename(m) not in _held]
    print("held out of this release:", ", ".join(sorted(_held)) or "nothing")
# ---- R121: the shared thought cloud (thoughts/thought_cloud.html, the same file the Forge and Carpe Diem carry) is
#      written in just before the Inbox module that uses it, and the shared support module (thoughts/support_core.html)
#      just before Ingenium's part of it (modules/r121.js) ----
def _modtext(m):
    t = open(m, encoding="utf-8").read().rstrip("\n")
    if os.path.basename(m) in _OWNER_ONLY:  # R331: the owner's own modules, run in her profile only
        t = _owner_only(t)
    if os.path.basename(m) == "r119.js":
        t = open(os.path.join(HERE, "thoughts", "thought_cloud.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r121.js":  # R121: the shared support module, before Ingenium's own part of it
        t = open(os.path.join(HERE, "thoughts", "support_core.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r160.js":  # R160: the shared import of chats (the Forge carries the same), before Ingenium's own part of it
        t = open(os.path.join(HERE, "thoughts", "chat_import_core.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r162.js":  # R162: the shared licence and permissions (the Forge carries the same), before Ingenium's own part of it
        t = open(os.path.join(HERE, "thoughts", "permit_core.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r154.js":  # R154: the shared quiet screen (the Forge carries the same), before Ingenium's own part of it
        t = open(os.path.join(HERE, "thoughts", "quiet_screen.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
        # 8.35: version 3.2 of the screen, with the cities rendered in 3D for its far shore (thoughts/quiet_v3: places.py and the
        # pictures in lands/): the list in the module's place for it, and each city's pictures after it, as a block of their own
        # 8.38: version 3.3 (each place's own sound; the whole scene answers a press)
        if t.count("/*ING_QUIET_PLACES*/") != 1 or "v:3,rev:3" not in t:
            sys.exit("modules/r154.js: the quiet screen of version 3.3, or the place for its cities, is not there once")
        sys.path.insert(0, os.path.join(HERE, "thoughts", "quiet_v3"))
        import places as _qp
        _lands = os.path.join(HERE, "thoughts", "quiet_v3", "lands")
        if len(_qp.ready(_lands)) < 7:
            sys.exit("thoughts/quiet_v3/lands: fewer than seven cities are there")
        # 8.37: the cities named and spoken of in the language chosen (English, French or Haitian Creole), and the screen's own words
        if t.count("/*ING_QUIET_WORDS*/{}") != 1:
            sys.exit("modules/r154.js: the place for the Quiet Screen's words is not there once")
        t = t.replace("/*ING_QUIET_WORDS*/{}", json.dumps(_qp.screen_words("ingenium"), ensure_ascii=False, separators=(",", ":")), 1)
        # 8.67: La Citadelle up close (the Quiet Screen 4.6's visit, her approval of 19 December 2026): its pictures (thoughts/quiet_v3/visit:
        # the two pictures she approved, by Day and by Night, and their motion map, made by v49/visit/make_visit.py) as a block ing-scene-ID,
        # which the master page carries beside it (carried.py), as it does the street of Babylon
        _visits = os.path.join(HERE, "thoughts", "quiet_v3", "visit")
        if _qp.visit_ready(_visits) != list(_qp.VISITS):
            sys.exit("thoughts/quiet_v3/visit: the pictures of a visit are missing (%s ready of %s)" % (_qp.visit_ready(_visits), list(_qp.VISITS)))
        t = (t.replace("/*ING_QUIET_PLACES*/", _qp.js("ing-quiet", "false", _lands, "(window.IngLang&&IngLang.lang())", "ing-scene"), 1) + "\n" + _qp.blocks("ing-quiet", _lands)
             + "\n" + _qp.visit_blocks("ing-scene", _visits))
    if "/*ING_INST_IMG*/" in t:  # 8.92 (27 December 2026): the instruments she approved, their pictures in layers (instruments/, made in ingenium_heads/)
        _ip = os.path.join(HERE, "instruments", "ing_inst_img.json")
        if not os.path.exists(_ip) or t.count("/*ING_INST_IMG*/") != 1:
            sys.exit(os.path.basename(m) + ": the instruments' pictures (instruments/ing_inst_img.json), or their one place, are not there")
        _ij = open(_ip, encoding="utf-8").read()
        if "</" in _ij:
            sys.exit("instruments/ing_inst_img.json: it holds a closing tag")
        # every edition carries them (9.17, her word of full parity across the editions; until 9.16 the master edition alone did, and the
        # other editions' heads kept their earlier instruments): beside the page in the repositories, carried.py, as the master's are
        t = t.replace("/*ING_INST_IMG*/", _ij, 1)
        # 9.18 (1 January 2027): and beside them the same instruments in silver (instruments/ing_inst_img_silver.json), for the key on each
        # head that turns every instrument from the one gold to silver and back (instruments/metal.py). Her words: "All of the instruments
        # need to match and have the same gold colour and be changeable from gold to silver on the 3D header card."
        _sp2 = os.path.join(HERE, "instruments", "ing_inst_img_silver.json")
        if not os.path.exists(_sp2) or t.count("/*ING_INST_IMG_SILVER*/") != 1:
            sys.exit(os.path.basename(m) + ": the instruments' pictures in silver (instruments/ing_inst_img_silver.json), or their one place, are not there")
        _sj = open(_sp2, encoding="utf-8").read()
        if "</" in _sj:
            sys.exit("instruments/ing_inst_img_silver.json: it holds a closing tag")
        t = t.replace("/*ING_INST_IMG_SILVER*/", _sj, 1)
        _ij = _sj = None
    if os.path.basename(m) == "r164.js":  # R164: the shared code editor (codeedit/, the Forge carries the same)
        t = open(os.path.join(HERE, "thoughts", "code_editor_core.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r163.js":  # R163: the shared opener of a window kept apart (the Forge carries the same)
        t = open(os.path.join(HERE, "thoughts", "open_apart.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r166.js":  # R166: Fabrica calm, its work in rooms (the Forge carries the same)
        t = open(os.path.join(HERE, "thoughts", "fabrica_rooms.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r167.js":  # R167: Fabrica part by part (the Forge carries the same)
        t = open(os.path.join(HERE, "thoughts", "fabrica_parts.html"), encoding="utf-8").read().rstrip("\n") + "\n" + t
    if os.path.basename(m) == "r356.js" and editions.has_fabrica(ED):  # R356 (7.67): the scrambler, after the module that runs it, where there is a Fabrica
        t = t + "\n" + _terser_block()
    if os.path.basename(m) == "r358.js":  # R358 (7.69): the stage kit, checked against stagekit/stage_kit.json, every edition
        if t.count('/*ING_STAGE_KIT*/""') != 1:
            sys.exit("modules/r358.js: its place for the stage kit is not there once")
        t = t.replace('/*ING_STAGE_KIT*/""', _stage_kit_js(), 1)
    if os.path.basename(m) == "r423.js":  # R423 (8.18): her own recording, Cambridge winter nights, checked against nature/nature.json
        if t.count('/*ING_CAMBRIDGE*/""') != 1:
            sys.exit("modules/r423.js: its place for the recording is not there once")
        if os.environ.get("ING_LEAN") != "1":  # the lean copy The Forge carries goes without it
            t = t.replace('/*ING_CAMBRIDGE*/""', _nature_rec_js("cambridge"), 1)
    if os.path.basename(m) == "r443.js":  # R443 (8.44): Opes's astrolabe in 3D, its pictures, and three.js r128 (MIT) before it, the page's one copy
        if t.count("/*ING_OPES_PICS*/{}/*END_OPES_PICS*/") != 1:
            sys.exit("modules/r443.js: its place for the astrolabe's pictures is not there once")
        t = t.replace("/*ING_OPES_PICS*/{}/*END_OPES_PICS*/", "/*ING_OPES_PICS*/" + _opes_pics_js() + "/*END_OPES_PICS*/", 1)
        t = _three_block() + "\n" + t
    if os.path.basename(m) == "r357.js":  # R357 (7.68): the public halves of her reading keys this build carries
        if t.count("/*ING_READING_KEYS*/[]") != 1:
            sys.exit("modules/r357.js: its place for the reading keys is not there once")
        t = t.replace("/*ING_READING_KEYS*/[]", _reading_keys_js(), 1)
    return t
# ---- R443 (Ingenium 8.44, 9 December 2026): Opes's astrolabe in 3D. three.js r128 (MIT licence, kept whole with its notice), the same
#      copy Phaistos has carried since its 3.8; the page carries it once, just before r443. Since 27 December 2026 (her rule that each app
#      stands on its own) Ingenium reads its own copy, vendor/three.min.js, and no longer Phaistos's folder, which moved to Phaistos's own
#      repository. The astrolabe's pictures: the globe's lands (opes/land.png, Natural Earth 1:110m land, public domain) and
#      Ingenium's seal by day and by night (its own icons, icons/apple_touch_*.png); Phaistos puts its Phi in place of the seal ----
def _three_block():
    three = open(os.path.join(HERE, "vendor", "three.min.js"), encoding="utf-8").read()
    if "SPDX-License-Identifier: MIT" not in three[:400] or 'const e="128"' not in three[:3000]:
        sys.exit("vendor/three.min.js: not three.js r128 with its licence notice")
    return '<script id="ing-three">' + three.replace("</script", "<\\/script") + "</script>"
def _opes_pics_js():
    import base64 as _b64
    out = {}
    for k, f in (("land", os.path.join(HERE, "opes", "land.png")), ("sealDay", os.path.join(HERE, "icons", "apple_touch_day.png")),
                 ("sealNight", os.path.join(HERE, "icons", "apple_touch_night.png"))):
        b = open(f, "rb").read()
        if len(b) < 2000 or b[:8] != b"\x89PNG\r\n\x1a\n":
            sys.exit("%s: missing, too small, or not a PNG picture" % f)
        out[k] = "data:image/png;base64," + _b64.b64encode(b).decode("ascii")
    return json.dumps(out, separators=(",", ":"))
# ---- R358 (Ingenium 7.69, 22 November 2026): the stage kit (stagekit/stage_kit.min.js: stagekit/kit.js with fake-indexeddb 6.2.8,
#      Apache-2.0, bundled by stagekit/make_kit.js), checked against stagekit/stage_kit.json and carried as a string in r358.js,
#      which puts it first in every page Ingenium runs in a sandboxed frame ----
def _stage_kit_js():
    _sj = json.load(open(os.path.join(HERE, "stagekit", "stage_kit.json"), encoding="utf-8"))
    _sb = open(os.path.join(HERE, "stagekit", _sj["file"]), "rb").read()
    if len(_sb) != _sj["bytes"] or _hl.sha256(_sb).hexdigest() != _sj["sha256"]:
        sys.exit("stagekit/" + _sj["file"] + ": its size or fingerprint does not match stage_kit.json")
    _st = _sb.decode("utf-8")
    if "</script" in _st.lower():
        sys.exit("stagekit/" + _sj["file"] + ": it holds \"</script\", which would end the page's script early")
    return json.dumps(_st).replace("</", "<\\/").replace("<!--", "<\\u0021--")
# ---- R423 (Ingenium 8.18, 29 November 2026): a nature sound she recorded herself (nature/<file>.mp3), checked against nature/nature.json
#      (its size and SHA-256) and carried as one base64 string in its module; the master edition alone (editions.py) ----
def _nature_rec_js(k):
    _nj = json.load(open(os.path.join(HERE, "nature", "nature.json"), encoding="utf-8"))[k]
    _nb = open(os.path.join(HERE, "nature", _nj["file"]), "rb").read()
    if len(_nb) != _nj["bytes"] or _hl.sha256(_nb).hexdigest() != _nj["sha256"]:
        sys.exit("nature/" + _nj["file"] + ": its size or fingerprint does not match nature.json")
    return '"' + _b64.b64encode(_nb).decode("ascii") + '"'
# ---- R357 (Ingenium 7.68, 22 November 2026): the public halves of her reading keys (security/reading_keys.json, as Settings, Security
#      saves them: "Save its public half"; or ING_READING_KEYS=<file>). As with her owner keys, a file that holds a private part, or a
#      key whose number is not its own fingerprint, stops the build: only public halves ever go into a page. No file: none carried ----
def _reading_keys_js():
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "security")))
    import permits as _pm
    p = os.environ.get("ING_READING_KEYS") or os.path.normpath(os.path.join(HERE, "..", "security", "reading_keys.json"))
    if not os.path.exists(p):
        return "[]"
    d = json.load(open(p, encoding="utf-8"))
    if d.get("kind") != "ingenium-reading-public-key":
        sys.exit(p + ": this is not the public half of a reading key (Settings, Security, Ingenium itself: Save its public half)")
    out = []
    for k in d.get("keys", []):
        j = k.get("jwk") or {}
        if "d" in j or j.get("kty") != "EC" or j.get("crv") != "P-256" or not j.get("x") or not j.get("y"):
            sys.exit(p + ": each reading key must be the public half of a P-256 key (and never its private part)")
        if k.get("rid") != _pm._kid(j):
            sys.exit(p + ": the reading key numbered %r is not that key's own fingerprint" % k.get("rid"))
        out.append({"rid": k["rid"], "jwk": {"kty": "EC", "crv": "P-256", "x": j["x"], "y": j["y"]}, "made": k.get("made", "")})
    return json.dumps(out, separators=(",", ":"))
# ---- R356 (Ingenium 7.67, 22 November 2026): Terser, the npm package's own browser bundle (terser/bundle.min.js, BSD-2-Clause),
#      checked against terser/terser.json and carried deflated in base64; a page without modules/r356.js carries none of it ----
def _terser_block():
    import zlib as _zl
    _tj = json.load(open(os.path.join(HERE, "terser", "terser.json"), encoding="utf-8"))
    _tb = open(os.path.join(HERE, "terser", _tj["file"]), "rb").read()
    if len(_tb) != _tj["bytes"] or _hl.sha256(_tb).hexdigest() != _tj["sha256"]:
        sys.exit("terser/" + _tj["file"] + ": its size or fingerprint does not match terser.json")
    return ('<script type="ingenium/b64" id="ing-terser" data-bytes="%d" data-version="%s">' % (len(_tb), _tj["version"])
            + _b64.b64encode(_zl.compress(_tb, 9)).decode("ascii") + '</script>')
# 6.2: a module's script ends only where it means to: "</script" written inside its code or a comment would end it early
for _m in mods:
    _t = open(_m, encoding="utf-8").read()
    _opens = len(re.findall(r"^<script\b", _t, flags=re.I | re.M))  # a module's scripts open at the start of a line
    if _t.lower().count("</script") != _opens:
        sys.exit(os.path.basename(_m) + ": \"</script\" stands inside its code (write <\\/script), or a script is not closed")
blob = "\n".join(_modtext(m) for m in mods) + "\n"
blob = blob.replace("/*R104_ICON*/null", json.dumps(PI["big"]))
if "/*R109_WIDTHS*/null" in blob:
    _w = json.load(open(os.path.join(HERE, "pdf_widths.json")))
    blob = blob.replace("/*R109_WIDTHS*/null", json.dumps({k: v[32:] for k, v in _w.items()}, separators=(",", ":")))
if "/*R108_FONTS*/null" in blob:
    blob = blob.replace("/*R108_FONTS*/null", open(os.path.join(HERE, "lx_fonts.json")).read())
if '"ing-docfonts"' in blob:  # 6.8.1: the typefaces a document is set in, shown, saved as PDF and as Word (docfont/docfont.py),
    # carried as a block of their own and read the first time they are wanted (r183.js, tail.py)
    import importlib.util as _ilu
    _df = _ilu.spec_from_file_location("docfont", os.path.join(HERE, "docfont", "docfont.py"))
    _dfm = _ilu.module_from_spec(_df); _df.loader.exec_module(_dfm)
    blob = ('<script type="application/json" id="ing-docfonts">' + json.dumps(_dfm.data(), separators=(",", ":")).replace("</", "<\\/")
            + "</script>\n" + blob)
# 6.8.5: the apps on Home as Carpe Diem's cut stones (jewels/make_jewels.py writes jewels.css from Carpe Diem's own stones)
if "/*R147_JEWELS*/" in blob:
    blob = blob.replace("/*R147_JEWELS*/", open(os.path.join(HERE, "jewels", "jewels.css"), encoding="utf-8").read().strip(), 1)
if "/*R118_CDPREP*/" in blob:
    blob = blob.replace("/*R118_CDPREP*/", open(os.path.join(HERE, "apps", "cd_prep.js"), encoding="utf-8").read().strip())
if "/*R118_DARK*/null" in blob:
    blob = blob.replace("/*R118_DARK*/null", open(os.path.join(HERE, "apps", "dark.json")).read().strip())
if "/*R123_INJECT*/null" in blob:  # R123: Carpe Diem's dress for the apps' frames (apps/harvest_cd_dress.js)
    _inj = json.dumps(json.load(open(os.path.join(HERE, "apps", "cd_inject.json"), encoding="utf-8")), separators=(",", ":"))
    blob = blob.replace("/*R123_INJECT*/null", _inj.replace("</", "<\\/").replace("<!--", "<\\u0021--"))
if "/*R345_RECORD*/null" in blob:  # 7.55 (R345): the record of Ingenium's security, profiles and design (source/docs/ingenium_record/*.md),
    # put into Ingenium's folder in her master copy; each file named by its first heading, in the order of its number
    _rec_dir = os.path.normpath(os.path.join(HERE, "..", "docs", "ingenium_record"))
    _rec = []
    for _fn in sorted(os.listdir(_rec_dir)):
        if not _fn.endswith(".md"):
            continue
        _txt = open(os.path.join(_rec_dir, _fn), encoding="utf-8").read()
        _h = _txt.split("\n", 1)[0].lstrip("#").strip()
        if not _h.startswith("Ingenium record "):
            sys.exit("docs/ingenium_record/" + _fn + ": its first line must be its title, \"# Ingenium record NN · …\"")
        _rec.append({"name": _h + ".md", "text": _txt})
    if len(_rec) < 11:
        sys.exit("docs/ingenium_record: %d files, not the eleven of the record" % len(_rec))
    _rj = json.dumps(_rec, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("/*R345_RECORD*/null", _rj.replace("</", "<\\/").replace("<!--", "<\\u0021--"))
if "/*R126_RECIPE*/null" in blob:  # R126: Lector's recipe (recipe/recipe.json, written by gen_recipe.py): her rules, the verified sources, her kinds of document
    _rx = json.dumps(json.load(open(os.path.join(HERE, "recipe", "recipe.json"), encoding="utf-8")), ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("/*R126_RECIPE*/null", _rx.replace("</", "<\\/").replace("<!--", "<\\u0021--"))
# ---- R162 (6.2): the licence, the owner's public keys, the owner's list of withdrawn permissions, and the permission a copy made
#      for one person is given with (security/permits.py, which the Forge's build uses too) ----
if '/*PERMIT_LICENCE*/""' in blob:
    sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "security")))
    import permits as _permits
    blob, _said = _permits.fill(blob, os.path.normpath(os.path.join(HERE, "..", "licence", "LICENCE_ingenium.txt")))
    print(_said)
if "/*R120_BUILTIN*/null" in blob:
    blob = blob.replace("/*R120_BUILTIN*/null", json.dumps(_bi))
if "/*R268_DEMOS*/null" in blob and _dm:  # 6.77: the demonstrations carried (modules/r268.js)
    blob = blob.replace("/*R268_DEMOS*/null", json.dumps(_dm))
if "/*R116_QUANTS*/null" in blob:
    blob = blob.replace("/*R116_QUANTS*/null", open(os.path.join(HERE, "lineup_quants.json")).read().strip())
if "/*R107_LAYERS*/null" in blob:
    _lay = json.load(open(os.path.join(HERE, "lx_layers.json")))
    if _LAKAY_MARK and "lakay" in _bi:  # 6.55: Lakay's Spiral in its seven layers, by day and by night, where Lakay is carried
        _lay.update(_LAKAY_MARK["layers"])
    if _CLAVIS_MARK and "clavis" in _bi:  # 7.65: Clavis's seal in its four layers (plate, rays, key, star), by day and by night
        _lay.update(_CLAVIS_MARK["layers"])
    for _mk, _mm in _MORE_MARKS.items():  # 8.36: Phaistos's Phi and Nexus's knot, each one face that Ingenia and Lector stand in 3D
        if _mk in _bi and "layers" in _mm:
            _lay.update(_mm["layers"])
    blob = blob.replace("/*R107_LAYERS*/null", json.dumps(_lay))
if "/*R107_MASTER*/null" in blob:
    blob = blob.replace("/*R107_MASTER*/null", json.dumps({"night": "data:image/png;base64," + _ms["night"]["b64"]}))  # by day the page uses ING_SEALS.master
blob = editions.assets(ED) + blob  # 6.2: without Lector's modules, the seals' layers and the faces they carried for others
out = out.replace(MARK, blob + MARK)
# 8.92 (27 December 2026): the Guide and Settings wear the heads kit's colours as its four pages do (IngStudios.kit.hero, r290 and the
# modules after it): each list of the kit's selectors that names all four pages is given the Guide and Settings too
if 'id="ing-scene-instruments"' in out:
    _KEY, _parts, _pos, _n = "#page-fabrica.sk-on", [], 0, 0
    _i = out.find(_KEY)
    while _i != -1:
        _a = max(out.rfind("}", 0, _i), out.rfind("{", 0, _i), out.rfind(">", 0, _i), out.rfind("*/", 0, _i) + 1); _b = out.find("{", _i); _sel = out[_a + 1:_b]
        if 0 < _b - _a < 6000 and all("#page-%s.sk-on" % _p in _sel for _p in ("career", "lector", "focus", "fabrica")):
            _ps = _sel.split(","); _add = [x.replace(_KEY, "#page-guide.sk-on") for x in _ps if _KEY in x] + [x.replace(_KEY, "#page-settings.sk-on") for x in _ps if _KEY in x]
            _parts.append(out[_pos:_a + 1]); _parts.append(",".join(_ps + _add)); _pos = _b; _n += 1
        _i = out.find(_KEY, _b if _b > _i else _i + 1)
    _parts.append(out[_pos:]); out = "".join(_parts)
    if _n < 4:
        sys.exit("the heads kit: fewer than four lists of its selectors name all four of its pages (%d)" % _n)
    print("the Guide and Settings wear the heads kit's colours (%d lists)" % _n)
out = editions.apply(out, ED)  # 6.2: the edition's own changes (editions.py)
out = editions.strip(out, ED)  # 6.3: every edition without the code's comments (6.2: and, without Lector, nothing of it left)
import names as _names  # 7.12: the pages' names on screen, Concordia and Adamas, in one place (names.py); What is new left as written
out = _names.rename(out, ED)
# ---- 8.36 (LINGUA, 5 December 2026): the app in the language the person chooses. Her words: "I want Ingenium and Phaistos to be translated
#      to French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and German. I want to add more languages down the line." Each language
#      is one file keyed by the English line (lang/<code>.json), written in with lang/lingua.js right after the loading page (lang_build.py);
#      modules/r434.js is where it is chosen. Written in after the names, so its lines meet the words as the page shows them ----
import lang_build as _lang_build
out, _langs = _lang_build.insert(out, ED)
print("languages offered: " + ", ".join(_langs))
if ED != "master":  # 6.8.1: and stores under its own name, first of all its scripts (storage_shim.py)
    import storage_shim as _ss
    _hi = out.lower().find('<meta charset="utf-8">')
    if _hi < 0 or _hi > 4000:
        sys.exit("the page's character set line was not found near its start")
    out = out[:_hi + 22] + _ss.shim(ED) + out[_hi + 22:]
# ---- 8.88 (heat, at its root): IngGate, one rest rule for every timer (boot/gate.js; its note says why and how). The very first
#      script of every edition, before the storage shim and the profiles' boot, so that it reaches every timer the page sets ----
_GATE = open(os.path.join(HERE, "boot", "gate.js"), encoding="utf-8").read().strip()
if "</script" in _GATE.lower() or "<!--" in _GATE:
    sys.exit("boot/gate.js: it must not hold </script or <!--")
_hi = out.lower().find('<meta charset="utf-8">')
if _hi < 0 or _hi > 4000:
    sys.exit("the page's character set line was not found near its start (IngGate)")
out = out[:_hi + 22] + '\n<script id="ing-gate">' + _GATE + '</script>' + out[_hi + 22:]
# ---- R151: where each of the page's scripts begins, in thousandths of the page, for the loading page's bar. The page is
#      walked as the browser reads it: a script ends at the first "</script" after it opens, so text inside a script that
#      only looks like a tag is not counted ----
def _script_map(text):
    marks, pos, low = [], 0, text.lower()
    while True:
        i = low.find("<script", pos)
        if i < 0:
            break
        marks.append(i)
        j = low.find("</script", i + 7)
        if j < 0:
            break
        pos = j + 8
    end = text.find('<script id="' + _tail.PRE)
    end = end if end > 0 else len(text)
    return [min(999, int(m * 1000 / end)) for m in marks]
# 6.8.1: what is carried for later goes to the end of the page, after its last part (tail.py); the bar measures the page
# up to there
import tail as _tail
out = _tail.tail(out)
_bm = "/*ING_BOOT_MAP*/[]"
if out.count(_bm) != 1:
    sys.exit("the loading page's map: its place was not found once")
out = out.replace(_bm, "/*ING_BOOT_MAP*/" + json.dumps(_script_map(out), separators=(",", ":")))
# 6.77: a test build carries the demo edition a page names (ING_DEMO_PAGE: a demo edition built before it); a release is given
# its own by release.py, after the kit store is in. The recipe copies from the page's own code, so it is made last, once the
# loading page's map is written into its script (as release.py makes it, on the finished page)
if _dm and os.environ.get("ING_DEMO_PAGE"):
    out, _rec = _dr.embed(_tail.untail(out), open(os.environ["ING_DEMO_PAGE"], encoding="utf-8").read())
    out = _tail.tail(out)
# 8.11: and the Full and Gift editions a test build is given (ING_FULL_PAGE, ING_GIFT_PAGE), the same way
for _ek, _ev in (("full", "ING_FULL_PAGE"), ("gift", "ING_GIFT_PAGE")):
    if _dm and os.environ.get(_ev):
        out, _rec = _dr.embed(_tail.untail(out), open(os.environ[_ev], encoding="utf-8").read(), _ek)
        out = _tail.tail(out)
dest =sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "ingenium.html")
open(dest, "w", encoding="utf-8").write(out)
print("built", dest, len(out), "bytes;", len(EDITS), "edits;", len(mods), "modules; the", ED, "edition")
