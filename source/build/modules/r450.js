<script>try{(window.__ingParts=window.__ingParts||{})["p450"]="started";}catch(_){}
/* ============ R450 · THE NEWEST LOCAL MODELS, AND THE NEWER ENGINE SOME OF THEM NEED (Ingenium 8.68, 22 December 2026) ============
   Her words (21 December 2026): "I also want you to add better, faster, stronger and even more powerful and efficient local models to
   Ingenium and Phaistos for all of my devices, the same for Inkwell. I want to have the best and latest across all of my apps." And:
   "Please build into the new engine that the LFM3 and MiniCPM5 15B models use into Ingenium, Phaistos and Inkwell".
   Read at their sources on 21 and 22 December 2026: each model's card and licence on Hugging Face, each file's name, size and SHA-256
   as its repository lists them, and each file's kind and parts read from its own first bytes. Then each file was opened by both
   engines on this machine (header-only copies, no weights read: they prove the file's layout, not the quality of its answers):
     LFM3 1.7B                  lfm3          only the newer engine (llama.cpp b13581) knows its kind; answered on b13581
     MiniCPM5 15B-A2.5B         minicpm5_moe  only the newer engine knows its kind; answered on b13581
     Qwen4 35B-A3B              qwen4exp      both engines list the kind, but the proven one (b11321) refuses the file ("unknown
                                              pre-tokenizer type: 'qwen4'", and tensors it does not know); b13581 opens it, eyes too
     Muse Glimmer 1.5 30B       muse-glimmer  both open its words (their code for this kind is the same design); only b13581 opens
                                              its picture reader ("unknown projector type: muse-glimmer-1.5" on b11321)
     Nemotron Labs Cascade 3    nemotron_h_moe  both open it
     Nemotron 3.5 Bolt E2B      gemma4        both open it
     DeepSeek V4.1 Flash 1214   deepseek41    only the newer engine knows its kind (the Oracle house: far larger than her computers)
   1. Each is a further choice, never a house's own pick, as R212 set: each maker measures its model against different rivals, so
      none can be ranked above today's picks on one scale. She can install one and choose it for a house ("Use for house").
   2. A model the proven engine cannot open is offered only where the computer app reports the newer engine, at llama.cpp b13581 or
      later (the build these were tested on), and her Engine room is not set to the proven engine only. Elsewhere (the phones and
      tablets, whose engine is b11321, and the page in a browser) it is not offered, except in the Oracle house, which says why.
      Muse Glimmer 1.5's picture reader is offered the same way; its words run on either engine.
   3. Each runs on its card's own settings. No new picture or panel is drawn here: the rows are the Models page's own, with their
      Day and Night looks. */
(function r450(){
"use strict";
if(typeof ING_LINEUP==="undefined"||!ING_LINEUP.models||!ING_LINEUP.devices)return;
var W=window,M=ING_LINEUP.models,DV=ING_LINEUP.devices,HF="https://huggingface.co/",APACHE="https://www.apache.org/licenses/LICENSE-2.0";
var MDW="https://openmdw.ai/license/1-1/",MDW_NAME="Other: NVIDIA's OpenMDW 1.1 (read it on its page)",TESTED="llama.cpp b13581",AT=13581;

/* ---------- 1. the models (sizes in their notes as their rows write them: GB of 1,073,741,824 bytes; the Oracle's, as the Oracle writes it) ---------- */
var Q4="ggml-org/Qwen4-35B-A3B-GGUF",Q4_PARTS=[["00001",10948032,"3541f3a49fa532033534566924d059f408365636fb0bb7e43743e3a1868e972c"],
  ["00002",27989660224,"5adee87dac6970b651dae0221d822f8ffbe99f3dbd49b9f654c750ae091a0634"],["00003",4897230240,"70d8ede707bb6c36bdd91c3d728b76378e61a991177cdcc7b65bee70dde5f5e7"]]
  .map(function(p){var f="Qwen4-35B-A3B-Q4_K_M-"+p[0]+"-of-00003.gguf";return {file:f,size:p[1],sha256:p[2],url:HF+Q4+"/resolve/main/"+f};});
var DS="unsloth/DeepSeek-V4.1-Flash-1214-GGUF",DS_PARTS=[["00001",5782365,"db57d7c49eae10aeb69c8b15ebfe103716b22e8bebe247de19456f3396f8c6e8"],
  ["00002",49120285760,"ca57e3c3ff9bb4181b349c55e8da6ccba8ee25fa8ae5366801a3c35d227a95c5"],["00003",48899707968,"dc2afbeda2a6ffc1fa8a214efd8517c7f0a709885e1ae9cd8357dc29183231ce"],
  ["00004",24358546240,"389ee98fcaa99d103585c9bd869b8fbf9469b968697466a9b74333a79948481c"],["00005",110595290592,"64315411878314acf0910127e2c8693ad854d37517953218bf9570ac8bff5371"]]
  .map(function(p){var f="DeepSeek-V4.1-Flash-1214-UD-IQ1_S-"+p[0]+"-of-00005.gguf";return {file:f,size:p[1],sha256:p[2],url:HF+DS+"/resolve/main/UD-IQ1_S/"+f};});
function sum(ps){return ps.reduce(function(a,p){return a+p.size;},0);}
var MUSE_EYES={repos:["ggml-org/Muse-Glimmer-1.5-30B-GGUF"],prefer:["mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf"]};
var NEW={
"lfm3-1.7b":{name:"LFM3 1.7B",maker:"Liquid AI",params:1.73,thinks:true,kind:"lfm3",newer:true,tested:TESTED,fresh:true,
  file:"LFM3-1.7B-Q4_K_M.gguf",size:1099627808,sha256:"3793e1e6e2266919d6e015287221b41100175a98eddaba92e111aed3b05c93c4",
  url:HF+"LiquidAI/LFM3-1.7B-GGUF/resolve/main/LFM3-1.7B-Q4_K_M.gguf",page:HF+"LiquidAI/LFM3-1.7B",
  licence:"Other: Liquid AI's LFM Open License v1.0 (read it on its page)",licenceUrl:HF+"LiquidAI/LFM3-1.7B/blob/main/LICENSE",
  why:"Liquid AI's LFM3 1.7B (October 2026): 1.73B parameters and a memory of 262,144 tokens. Its use is governed by Liquid AI's LFM Open License v1.0, which its page links to. It thinks before it answers; its card says that switching thinking off \"can be inconsistent\". Liquid AI made it for local agents, tool calling and structured answers, and does not recommend it for agentic coding or for reasoning in many steps, because it is small. Ingenium uses its card's settings for general use (temperature 0.1, top_k 50, a repetition penalty of 1.1). It needs the newer engine (llama.cpp b13581), so it is offered only on a computer whose copy carries it. 1.0 GB (Q4_K_M), needing about 1.8 GB of memory."},
"minicpm5-15b-a2.5b":{name:"MiniCPM5 15B-A2.5B",maker:"OpenBMB",params:15,active:2.5,thinks:true,kind:"minicpm5_moe",newer:true,tested:TESTED,fresh:true,
  file:"MiniCPM5-15B-A2.5B-Q4_K_M.gguf",size:9115883936,sha256:"658e7b698a9ad0a7bd061b9a676a48c5c6acc0cf8bb98e327d6b3c8b306cf523",
  url:HF+"openbmb/MiniCPM5-15B-A2.5B-GGUF/resolve/main/MiniCPM5-15B-A2.5B-Q4_K_M.gguf",page:HF+"openbmb/MiniCPM5-15B-A2.5B",licence:"Apache 2.0",licenceUrl:APACHE,
  why:"OpenBMB's MiniCPM5 15B-A2.5B (November 2026), under Apache 2.0: a mixture of experts with 15B parameters, of which 2.5B work on each word, so it writes faster than a dense model of its size, and a memory of 524,288 tokens. OpenBMB says it outperforms 30B-class mixture-of-experts models and 10B-class dense models; those are its maker's own measurements, made with thinking on. It can think first or answer at once (the Thinking key), and Ingenium uses its card's settings for general tasks: temperature 1.0, top_p 0.95 and min_p 0 when it thinks; temperature 0.7, top_p 0.8, top_k 20, min_p 0 and a presence penalty of 1.5 when it answers at once. It needs the newer engine (llama.cpp b13581). 8.5 GB (Q4_K_M), needing about 10.2 GB of memory: for a computer with 16 GB or more."},
"qwen4-35b-a3b":{name:"Qwen4 35B-A3B",maker:"Qwen (Alibaba)",params:35,active:3,thinks:true,kind:"qwen4exp",newer:true,both:true,tested:TESTED,fresh:true,
  file:Q4_PARTS[0].file,size:sum(Q4_PARTS),sha256:Q4_PARTS[0].sha256,url:Q4_PARTS[0].url,parts:Q4_PARTS,page:HF+"Qwen/Qwen4-35B-A3B",licence:"Apache 2.0",licenceUrl:APACHE,
  vision:{repos:[Q4],prefer:["mmproj-Qwen4-35B-A3B-Q8_0.gguf"]},
  why:"Qwen's Qwen4 35B-A3B (December 2026), under Apache 2.0: a mixture of experts with 35B parameters, of which 3B work on each word, besides a further 20B in a table of short word sequences, and a memory of 1,048,576 tokens. It reads pictures. It thinks first by default; the Thinking key switches that off, which its card says is the same as a reasoning effort of \"off\". Ingenium uses its card's settings: temperature 1.0, top_p 0.95, top_k 20 and min_p 0 when it thinks; temperature 0.7, top_p 0.8, top_k 20, min_p 0 and a presence penalty of 1.5 when it answers at once. It needs the newer engine (llama.cpp b13581): the proven engine does not know its tokenizer. 31 GB in three parts (Q4_K_M, from ggml-org, llama.cpp's own publishers), needing about 35.0 GB of memory: for a computer with 64 GB."},
"muse-glimmer-1.5-30b":{name:"Muse Glimmer 1.5 30B",maker:"Meta (meta-models)",params:29.6,thinks:true,kind:"muse-glimmer",fresh:true,
  file:"Muse-Glimmer-1.5-30B-Q4_K_M.gguf",size:19246235712,sha256:"46f1b94507d91fe7ffe943504e99e6c82dd763ba7cb380de85d9f6cbca16719a",
  url:HF+"ggml-org/Muse-Glimmer-1.5-30B-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Q4_K_M.gguf",page:HF+"meta-models/Muse-Glimmer-1.5-30B",licence:"Apache 2.0",licenceUrl:APACHE,
  why:"Meta Superintelligence Labs' Muse Glimmer 1.5 (December 2026), under Apache 2.0: a dense model of 29.6B parameters, its picture reader included, and a memory of more than a million tokens. Its makers say it is made for agentic work and coding, with shorter reasoning than before. All of its parameters work on each word, so it is slower than a mixture-of-experts model of its size. It reasons before it answers. Ingenium uses its card's settings (temperature 1.0, top_p 0.95, top_k 64). Its words run on either engine; its picture reader needs the newer engine (llama.cpp b13581), so pictures are offered only where this computer's copy carries it. 18 GB (Q4_K_M, from ggml-org), needing about 20.8 GB of memory: for a computer with 32 GB or more."},
"nemotron-labs-cascade-3-30b-a3b":{name:"Nemotron Labs Cascade 3 30B-A3B",maker:"NVIDIA",params:31.6,active:3,thinks:true,kind:"nemotron_h_moe",fresh:true,
  file:"Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf",size:24725747968,sha256:"03a38c83897fe361cd2f30dd0e53c86dcbe76049191f590ef5c2ab279415501a",
  url:HF+"bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/resolve/main/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf",page:HF+"nvidia/Nemotron-Labs-Cascade-3-30B-A3B",
  licence:MDW_NAME,licenceUrl:MDW,
  why:"NVIDIA's Nemotron Labs Cascade 3 (December 2026): a mixture of experts with about 31.6B parameters, of which about 3B work on each word, and a memory of 1,048,576 tokens. Its card says its use is governed by NVIDIA's OpenMDW 1.1 licence. NVIDIA says it \"delivers best-in-class agentic coding capabilities\"; that is its maker's claim, measured against Qwen3.6, Qwen3.8, Qwen4, Inkling 2 Mini and Muse Glimmer 30B. It thinks first by default; the Thinking key switches that off. Ingenium uses the settings its card was measured with (temperature 1.0, top_p 0.95, no top_k). 23 GB (Q4_K_M, from bartowski), needing about 26.5 GB of memory: for a computer with 48 GB or more."},
"nemotron-3.5-bolt-e2b":{name:"Nemotron 3.5 Bolt E2B",maker:"NVIDIA",params:5,thinks:true,kind:"gemma4",fresh:true,
  file:"Nemotron-3.5-Bolt-E2B-Q4_K_M.gguf",size:4094252352,sha256:"ca72b685d193c997f7a118aa00d95bf82b6ca69de7b91e540b4b602ac570c014",
  url:HF+"nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB/resolve/main/Nemotron-3.5-Bolt-E2B-Q4_K_M.gguf",page:HF+"nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB",
  licence:MDW_NAME,licenceUrl:MDW,
  why:"NVIDIA's Nemotron 3.5 Bolt E2B (4 December 2026), post-trained by NVIDIA on Google's Gemma 4 E2B: 5B parameters, of which 2B are effective, and up to 64K tokens in and out. NVIDIA made it for quick local voice and device assistants, with tool use over many turns and close following of instructions. Its card says its use is governed by NVIDIA's OpenMDW 1.1 licence, and the Gemma 4 model it was built on by Apache 2.0. Thinking is switched by the Thinking key; Ingenium uses its card's settings in both modes (temperature 1.0, top_p 0.95). 3.8 GB (Q4_K_M, NVIDIA's own copy), needing about 5.0 GB of memory: for a computer with 8 GB or more, or an iPad with 12 GB or more."},
"deepseek-v4.1-flash-1214":{name:"DeepSeek V4.1 Flash 1214",maker:"DeepSeek",thinks:true,kind:"deepseek41",newer:true,tested:TESTED,oracle:true,large:true,fresh:true,
  file:DS_PARTS[0].file,size:sum(DS_PARTS),sha256:DS_PARTS[0].sha256,url:DS_PARTS[0].url,parts:DS_PARTS,page:HF+"deepseek-ai/DeepSeek-V4.1-Flash-1214",licence:"MIT",
  licenceUrl:HF+"deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/LICENSE",
  why:"DeepSeek's V4.1 Flash 1214 (December 2026), under the MIT licence, with a memory of a million tokens. DeepSeek says it builds on V4.1 Flash and V4.1 Flash 1017: its replies stay about as long, while it calls tools side by side, which saves round trips between the model and its tools. Ingenium uses its card's settings (temperature 1.0, top_p 1.0). It needs the newer engine (llama.cpp b13581). Its smallest copy (unsloth's UD-IQ1_S, five parts) is 233.0 GB, needing about 243.7 GB of memory, so it is for a far larger computer than most."}};
Object.keys(NEW).forEach(function(k){if(!M[k])M[k]=NEW[k];});

/* ---------- 2. where the newer engine reads them: the computer app's own report (R385 asks it), at b13581 or later ---------- */
function build(v){var m=/\bb(\d{4,6})\b/.exec(String(v||""));return m?+m[1]:0;}
function newerOK(g){return !!(g&&g.newer&&g.choice!=="proven"&&build(g.version)>=AT);}
function can(g,sp){if(!sp||!sp.newer)return true;if(!newerOK(g))return false;return !!sp.both||(Array.isArray(g.only)&&g.only.indexOf(sp.kind)>=0);}
Object.keys(NEW).forEach(function(k){var sp=M[k];if(sp&&sp.newer&&typeof sp.engineOK!=="function")sp.engineOK=function(g){return can(g,this);};});

/* ---------- 3. the further choices, each where it fits its house, and only where its engine reads it ---------- */
var COMP={velox:["lfm3-1.7b","nemotron-3.5-bolt-e2b"],scriba:["lfm3-1.7b","minicpm5-15b-a2.5b","qwen4-35b-a3b","nemotron-3.5-bolt-e2b"],
  magister:["minicpm5-15b-a2.5b","qwen4-35b-a3b","muse-glimmer-1.5-30b"],faber:["minicpm5-15b-a2.5b","nemotron-labs-cascade-3-30b-a3b","qwen4-35b-a3b","muse-glimmer-1.5-30b"]};
var MORE={desktop:COMP,"mac-arm":COMP,ios:{velox:["nemotron-3.5-bolt-e2b"],scriba:["nemotron-3.5-bolt-e2b"]}};
var MINE=Object.keys(NEW),LAST={g:null,placed:0};
var KEEP="ingenium_r450_gate";
function cached(){try{var g=JSON.parse(localStorage.getItem(KEEP)||"null");return g&&typeof g==="object"?g:null;}catch(e){return null;}}
function place(g){g=g||cached()||{newer:false,choice:"",version:"",only:[]};LAST.g=g;LAST.placed++;
  Object.keys(MORE).forEach(function(dv){var d=DV[dv];if(!d)return;d.more=d.more||{};
    Object.keys(MORE[dv]).forEach(function(t){var have=[].concat((d.tiers&&d.tiers[t])||[]);
      var v=[].concat(d.more[t]||[]).filter(function(k){return MINE.indexOf(k)<0;});
      MORE[dv][t].forEach(function(k){if(M[k]&&have.indexOf(k)<0&&v.indexOf(k)<0&&can(g,M[k]))v.push(k);});
      d.more[t]=v;});});
  /* Muse Glimmer 1.5's picture reader: only where the newer engine is, since the proven one cannot open it */
  var mu=M["muse-glimmer-1.5-30b"];if(mu){if(newerOK(g))mu.vision={repos:MUSE_EYES.repos.slice(),prefer:MUSE_EYES.prefer.slice()};else delete mu.vision;}
  try{if(g&&g.asked)localStorage.setItem(KEEP,JSON.stringify({asked:true,newer:!!g.newer,choice:String(g.choice||""),version:String(g.version||""),only:[].concat(g.only||[])}));}catch(e){}
  return g;}
place(null);   /* at once, from what the computer app said last time, so a model she chose is in its house from the first moment */
/* R385 asks the computer app what its engine reads (at the start, after load, and after her clicks on the Models page) */
if(W.IngR385&&typeof W.IngR385.onPlace==="function")W.IngR385.onPlace(function(g){place(g);});

/* ---------- 4. sampling: the settings each card gives ---------- */
ING_SAMPLING["lfm3"]={temperature:0.1,top_k:50,top_p:1,min_p:0,repeat_penalty:1.1};
ING_SAMPLING["minicpm5-moe"]={think:{temperature:1.0,top_p:0.95,min_p:0,repeat_penalty:1},plain:{temperature:0.7,top_p:0.8,top_k:20,min_p:0,presence_penalty:1.5,repeat_penalty:1}};
ING_SAMPLING["qwen4"]={think:{temperature:1.0,top_p:0.95,top_k:20,min_p:0,presence_penalty:0,repeat_penalty:1},plain:{temperature:0.7,top_p:0.8,top_k:20,min_p:0,presence_penalty:1.5,repeat_penalty:1}};
ING_SAMPLING["muse-glimmer-1.5"]={temperature:1.0,top_p:0.95,top_k:64,min_p:0,repeat_penalty:1};
ING_SAMPLING["cascade-3"]={temperature:1.0,top_p:0.95,top_k:0,min_p:0};
(function families(){var sf=samplingFamily;
  samplingFamily=function(m){if(!m)return null;
    var key=(typeof lineupKeyOfRec==="function"&&lineupKeyOfRec(m))||"";
    var txt=(key+" "+(m.fileName||"")+" "+(m.customName||"")+" "+((m.meta&&(m.meta.name||m.meta.basename))||"")).toLowerCase();
    if(/(^|[^a-z0-9])lfm-?3(?![0-9.])/.test(txt))return "lfm3";
    if(/minicpm-?5[-_ ]?15b/.test(txt))return "minicpm5-moe";
    if(/(^|[^a-z0-9])qwen-?4(?![0-9.])/.test(txt))return "qwen4";
    if(/muse[-_ ]?glimmer[-_ ]?1\.5/.test(txt))return "muse-glimmer-1.5";
    if(/cascade[-_ ]?3(?![0-9])/.test(txt))return "cascade-3";
    return sf.apply(this,arguments);};
  window.samplingFamily=samplingFamily;})();

/* ---------- 5. before each drawing of the houses, the choices are placed again (R385 draws them again when its gate changes) ---------- */
(function hook(){if(typeof renderLineup!=="function")return;var o=renderLineup;
  renderLineup=function(){try{place(LAST.g);}catch(e){}return o.apply(this,arguments);};
  window.renderLineup=renderLineup;})();

W.IngR450={keys:MINE.slice(),more:MORE,can:can,newerOK:newerOK,place:place,last:function(){return LAST.g?Object.assign({},LAST.g):null;},at:AT};
})();
;try{window.__ingParts["p450"]="running";}catch(_){}
</script>
