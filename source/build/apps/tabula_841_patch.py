"""8.42 (8 December 2026): Tabula's Comments and its Header and Footer by night, its comment cards raised, and no Header or
Footer on a file that has none. (Its name and marks say 841, the release it was made for; another release took 8.41 first, so it
ships in Ingenium 8.42.)

The owner's words (8 December 2026): "The Comments section inside of Tabula do not have a Night mode look and neither does the
Header and Footer of the documents inside of Tabula, please fix it." "Also, Tabula seems to automatically add a Header and Footer to
all the documents that I open from my device on there and I really don't like it, please fix that as well." "I also want the
Comments cards to have the popped animated 3D raised upon hover look that the sticky notes' menu panel have, please make the fix."

1. By night (Tabula's own dark dress, html.cd-dark, which follows the app around it) the Comments margin, its head, its cards and
   the marked words take the night's colours: the margin was a light sheet with white cards on the dark page. The Header and Footer
   take them too: their dashed lines and labels, and the words a Word file brings in with its own dark colour (windowtext, black),
   which vanished on the dark page, as the body's words did before cd-531.
2. The comment cards rest as raised cards and rise under the pointer, the sticky notes' menu standard (Ingenium's R359): the same
   lift, the same spring, the same shadow, by day and by night; pressed, they sink. Still where the system asks for less motion.
3. A file opened from the device shows a Header or a Footer only when it has words or a picture there. A Word file often carries an
   empty header and footer, or a footer that holds only the page number (Tabula numbers its pages itself): Tabula showed them all,
   an empty dashed box with its label at the top and the foot of every document. What the file carries is still kept, so a header
   with words in it still shows, prints and goes back into Word.

patch(text) returns the patched Tabula page; apply it after tabula_ribbon_patch.py (6.8.1). Usage on its own:
  python3 -I tabula_841_patch.py tabula.html OUT.html
"""
import sys

MARK = "TABULA-841"

STYLE = ("<style id=\"tab-841\">/* " + MARK + " · Comments and the Header and Footer by night; comment cards raised */\n"
         # 1. the Comments margin by night
         "html.cd-dark #cd-cm-pane{background:var(--paper);border-left-color:var(--line-2);box-shadow:-8px 0 22px rgba(0,0,0,.45)}\n"
         "html.cd-dark #cd-cm-head{border-bottom-color:var(--line)}\n"
         "html.cd-dark #cd-cm-head b{color:#8cc3e6}\n"
         "html.cd-dark #cd-cm-head .cnt{color:var(--ink-3)}\n"
         "html.cd-dark #cd-cm-head button{background:#262b31;border-color:var(--line-2);color:var(--ink)}\n"
         "html.cd-dark .cd-cm-card{background:#262b31;border-color:var(--line-2);border-left-color:#d9b44a}\n"
         "html.cd-dark .cd-cm-card:hover,html.cd-dark .cd-cm-card.sel{border-color:#5aa7d6;border-left-color:#5aa7d6}\n"
         "html.cd-dark .cd-cm-card.sel{box-shadow:0 0 0 2px rgba(90,167,214,.22)}\n"
         "html.cd-dark .cd-cm-who{color:var(--ink)}\n"
         "html.cd-dark .cd-cm-when{color:#a3acb6}\n"
         "html.cd-dark .cd-cm-quote{color:var(--ink-3);border-left-color:rgba(255,255,255,.16)}\n"
         "html.cd-dark .cd-cm-body{color:var(--ink-2)}\n"
         "html.cd-dark .comment{background:rgba(217,180,74,.26);border-bottom-color:#d9b44a}\n"
         "html.cd-dark .comment.cd-cm-live{background:rgba(217,180,74,.40);box-shadow:0 0 0 2px rgba(217,180,74,.45)}\n"
         "html.cd-dark .cm-mark{color:#d9b44a}\n"
         # the Header and Footer by night: lines, labels, and the dark colours a Word file brings
         "html.cd-dark #docheader.hf-on{border-bottom-color:#5d6670 !important}\n"
         "html.cd-dark #docfooter.hf-on{border-top-color:#5d6670 !important}\n"
         "html.cd-dark #docheader,html.cd-dark #docfooter{color:var(--ink-3)}\n"
         # the label sits on the night sheet (#31373f, tab-realpages) as it sits on the white sheet by day
         "html.cd-dark .hf-tab,html.cd-dark .hf-same{color:#a3acb6;background:#31373f}\n"
         "html.cd-dark #docheader [class*='Mso'],html.cd-dark #docheader [class*='mso'],html.cd-dark #docheader font[color],"
         "html.cd-dark #docheader [style*='color'],html.cd-dark #docfooter [class*='Mso'],html.cd-dark #docfooter [class*='mso'],"
         "html.cd-dark #docfooter font[color],html.cd-dark #docfooter [style*='color']{color:var(--ink-3) !important}\n"
         "html.cd-dark #docheader:empty::before,html.cd-dark #docfooter:empty::before{color:#7d8792}\n"
         # 2. the comment cards raised, rising under the pointer (R359's lift and spring)
         ".cd-cm-card{transition:transform .2s cubic-bezier(.34,1.3,.64,1),box-shadow .2s ease,border-color .14s ease;"
         "box-shadow:0 1px 0 rgba(40,20,70,.05),0 2px 6px rgba(40,20,70,.06)}\n"
         ".cd-cm-card:hover{transform:translateY(-1px);box-shadow:0 1px 1px rgba(40,20,70,.08),0 4px 10px rgba(40,20,70,.10)}\n"
         ".cd-cm-card:active{transform:translateY(0);transition-duration:.04s;box-shadow:inset 0 1px 2px rgba(40,20,70,.14)}\n"
         ".cd-cm-card.sel{box-shadow:0 0 0 2px rgba(27,107,147,.14),0 1px 1px rgba(40,20,70,.08),0 4px 10px rgba(40,20,70,.10)}\n"
         "html.cd-dark .cd-cm-card{box-shadow:0 1px 0 rgba(0,0,0,.35),0 2px 6px rgba(0,0,0,.28)}\n"
         "html.cd-dark .cd-cm-card:hover{box-shadow:0 1px 1px rgba(0,0,0,.4),0 4px 10px rgba(0,0,0,.3)}\n"
         "html.cd-dark .cd-cm-card:active{box-shadow:inset 0 1px 3px rgba(0,0,0,.5)}\n"
         "@media (prefers-reduced-motion:reduce){.cd-cm-card{transition:none}.cd-cm-card:hover{transform:none}}\n"
         # 4. the grey strip at the top (the line of help above the title bar) is gone: Guide, in the title bar, holds the same help
         "html body .pn{display:none !important}\n"
         # 5. the row of Write, Documents, Daily and Conversations folds away as the counter bar at the foot does: "Hide bar" at its
         #    right end, and "Show bar" at the right end of the ribbon's tabs while it is folded. The keys wear the foot's own key,
         #    and rise a little under the pointer
         ".tabs .cd-tabs-tog,.ribtabs .cd-tabs-show{position:absolute;right:12px;top:50%;transform:translateY(-50%);"
         "border:1px solid rgba(127,127,127,.5);background:rgba(120,120,128,.16);color:inherit;cursor:pointer;"
         "font:700 11px/1 -apple-system,system-ui,sans-serif;padding:4px 10px;border-radius:9px;z-index:30;"
         "transition:transform .2s cubic-bezier(.34,1.3,.64,1),box-shadow .2s ease,background .14s ease}\n"
         ".ribtabs .cd-tabs-show{border-color:rgba(255,255,255,.34);background:rgba(255,255,255,.10);color:#fff}\n"
         ".tabs .cd-tabs-tog:hover,.ribtabs .cd-tabs-show:hover{transform:translateY(calc(-50% - 1px));box-shadow:0 1px 1px rgba(0,0,0,.08),0 4px 10px rgba(0,0,0,.12)}\n"
         ".tabs .cd-tabs-tog:active,.ribtabs .cd-tabs-show:active{transform:translateY(-50%);transition-duration:.04s;box-shadow:none}\n"
         ".ribtabs .cd-tabs-show[hidden],.tabs .cd-tabs-tog[hidden]{display:none !important}\n"
         "html body .tabs[data-cd-tabs-folded='1']{display:none !important}\n"
         "@media (prefers-reduced-motion:reduce){.tabs .cd-tabs-tog,.ribtabs .cd-tabs-show{transition:none}"
         ".tabs .cd-tabs-tog:hover,.ribtabs .cd-tabs-show:hover{transform:translateY(-50%)}}\n"
         "</style>\n"
         "<script id=\"tab-841-tabs\">/* " + MARK + " · the row of Write, Documents, Daily and Conversations folds away */\n"
         "(function(){function wire(){try{var row=document.querySelector('.tabs'),rt=document.querySelector('.ribtabs');if(!row||!rt)return false;"
         "if(row.querySelector('.cd-tabs-tog'))return true;"
         "if(getComputedStyle(rt).position==='static')rt.style.setProperty('position','relative','important');"
         "var hide=document.createElement('button');hide.type='button';hide.className='cd-tabs-tog';hide.textContent='\\u2303 Hide bar';"
         "hide.title='Hide the bar of Write, Documents, Daily and Conversations';hide.setAttribute('aria-label',hide.title);"
         "var show=document.createElement('button');show.type='button';show.className='cd-tabs-show';show.textContent='\\u2304 Show bar';"
         "show.title='Show the bar of Write, Documents, Daily and Conversations';show.setAttribute('aria-label',show.title);show.hidden=true;"
         "function set(on){row.setAttribute('data-cd-tabs-folded',on?'1':'0');show.hidden=!on;"
         "try{window.dispatchEvent(new Event('resize'));}catch(e){}}"
         "hide.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();set(true);});"
         "show.addEventListener('click',function(ev){ev.preventDefault();ev.stopPropagation();set(false);});"
         "row.appendChild(hide);rt.appendChild(show);return true;}catch(e){return false;}}"
         "if(document.readyState!=='loading')wire();else document.addEventListener('DOMContentLoaded',wire);"
         "var n=0,iv=setInterval(function(){if(wire()||++n>24)clearInterval(iv);},700);})();\n"
         "</script>\n")

# 3. a Header or Footer has something in it only when it holds words or a picture. Its labels ("Header", "Same as Previous") do
#    not count, nor do empty paragraphs, spaces, tabs or a page number field (Word leaves the field's place empty here)
KEEP = ("<script id=\"tab-841-hf\">/* " + MARK + " · a Header or Footer shows only when it holds words or a picture */\n"
        "window.__tab841Keep=function(h){try{if(!h)return '';var d=new DOMParser().parseFromString('<div>'+h+'</div>','text/html').body;"
        "[].forEach.call(d.querySelectorAll('.hf-tab,.hf-same'),function(x){x.remove();});"
        "if((d.textContent||'').replace(/[\\s\\u00a0\\u200b\\ufeff]+/g,'')!=='')return h;"
        "return d.querySelector('img,svg,picture,canvas,video,object,embed')?h:'';}catch(e){return h||'';}};\n"
        "</script>\n")

# where a Word file arrives (cdOpenDocx): its header and footer pass through the test before they are shown and stored
OPEN_OLD = "var hd=$g('docheader');if(hd){hd.innerHTML=res.header||'';hd.style.display=res.header?'block':'none';}"
OPEN_NEW = ("if(window.__tab841Keep){res.header=window.__tab841Keep(res.header);res.footer=window.__tab841Keep(res.footer);}/* " + MARK
            + " */" + OPEN_OLD)
# where a document saved in Tabula comes back (setAux): one that was saved with an empty Header or Footer showing no longer shows it
AUX_OLD = "n.innerHTML=a?(a.h||''):'';n.style.display=(a&&a.show)?'block':'none';"
AUX_NEW = ("n.innerHTML=a?(a.h||''):'';n.style.display=(a&&a.show&&(!window.__tab841Keep||window.__tab841Keep(a.h||'')))?'block':'none';/* "
           + MARK + " */")


def patch(text, kept_parts=True):
    """kept_parts: the page carries Ingenium's R124 (apps/tabula_patch.py), which keeps a document's Header and Footer when it is
    saved and brought back; Ingenium's build passes True (and the place must be found), Clavis's Desk carries Tabula without it"""
    if MARK in text:
        return text
    for old in ((OPEN_OLD, AUX_OLD) if kept_parts else (OPEN_OLD,)):
        if text.count(old) != 1:
            raise SystemExit("tabula_841_patch: expected one place for: " + old[:60])
    text = text.replace(OPEN_OLD, OPEN_NEW)
    if text.count(AUX_OLD) == 1:
        text = text.replace(AUX_OLD, AUX_NEW)
    h = text.find("</head>")
    if h < 0:
        raise SystemExit("tabula_841_patch: no </head>")
    text = text[:h] + KEEP + text[h:]
    i = text.rfind("</body>")
    if i < 0:
        raise SystemExit("tabula_841_patch: no </body>")
    return text[:i] + STYLE + text[i:]


if __name__ == "__main__":
    src, out = sys.argv[1:3]
    open(out, "w", encoding="utf-8").write(patch(open(src, encoding="utf-8").read()))
