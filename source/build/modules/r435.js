<script>
/* ============ R435 · A MODEL FILE OF THE LINEUP, WHATEVER MARK ITS DOWNLOAD WAS GIVEN (Ingenium 8.38, 6 December 2026) ============
   Her choice of 6 December 2026, "b", for the copies with the models, which had outgrown GitHub's limit of 2 GiB for one file: the
   copy for a computer without internet carries Velox alone, and Scriba's model (Qwen3.5-2B-Q4_K_M.gguf) is published beside it as a
   file of its own, which Models, Add a model takes in. The page knows a file of the lineup by its name (lineupKeyOfRec; R116 adds the
   other quantisations). A browser or a folder that already holds a file of that name gives the next one a mark, such as " (1)",
   "(1)", "-2" or " 2", before ".gguf". Such a name is known as the lineup's file when, with the mark taken off, it is the lineup's
   own name and the file is the lineup's exact size, so no other file is ever taken for it. ============ */
(function(){try{
  if(typeof lineupKeyOfRec!=="function"||typeof ING_LINEUP!=="object"||!ING_LINEUP||!ING_LINEUP.models)return;
  var o=lineupKeyOfRec;
  function bare(n){return String(n||"").toLowerCase().replace(/(?:\s*\(\d{1,3}\)|\s+\d{1,3}|-\d{1,3})(\.gguf)$/,"$1");}
  lineupKeyOfRec=function(m){var k=o.apply(this,arguments);if(k||!m)return k;
    var f=String(m.fileName||"").toLowerCase(),b=bare(f),size=+m.sizeBytes||0;if(!b||b===f||!size)return k;
    for(var key in ING_LINEUP.models){var sp=ING_LINEUP.models[key];
      if(sp&&String(sp.file||"").toLowerCase()===b&&size===sp.size)return key;}
    return k;};
  lineupKeyOfRec.__r435=1;window.lineupKeyOfRec=lineupKeyOfRec;
}catch(e){}})();
</script>
