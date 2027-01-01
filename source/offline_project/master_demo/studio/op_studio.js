/* THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.  NO LICENCE IS GRANTED. See LICENCE.txt.
   ============ THE OFFLINE PROJECT'S OWN AUTHOR STUDIO (30 December 2026) ============
   Her words (30 December 2026): "It is supposed to be downloadable from GitHub with the ready-made apps and have the Author Studio
   fully built-in ... I am supposed to be able to freely edit and make changes inside of the app and have full authorship and control
   of the entire app and the edit and create different versions and editions of the app for different audiences and so forth.
   However, the app on GitHub is entirely missing its Author Studio and the top bar only shows the language toggle and the Day/Night
   theme button and nothing else. Please fix this issue as it is a priority."
   What was missing: the hall has carried the studio's engine since 26 December 2026 (the layer, window.__opLayer: every change kept
   as a step, each version with its own steps, laid over the page as built), but the panel that makes the steps was never put in its
   apps, and the apps were packed with the author's switch off. This is that panel, the Offline Project's own (no other app's studio
   is loaded or called). pack_site.py puts it, with the switch on, into the apps for Mac, Windows, iPhone and iPad, and Fire tablet;
   the public website stays as readers see it.
   - An Author key in the top bar opens the studio at the right, the page live beside it (on a phone, below it).
   - The page: choose any part of the page and rewrite its words on the page itself (bold, italic), change where a link leads,
     change a picture, hide the part in this version, move it, delete it, add a paragraph, a heading, a quotation, a picture (with
     its Night picture), a divider or a footnote after it.
   - Rooms: which apps a version shows and in what order; each app's name, line, about, Try this, where it runs and date, in English
     and in French; the screen it opens at; the edition it opens on, and whether only that edition is shown; the editions' names;
     every word of the rooms and the bar.
   - Look: the colours by Day and by Night, the type, the depth of keys and cards, the size, the space, the corners; the page's
     title, description and loading line.
   - Versions: the main version and any number of others (for a committee, for the public...), each with its own changes; made
     from the main version or from the page as built, renamed, deleted.
   - Change log: every change of this version, newest first, each undone on its own; Undo the last; Start again.
   - Publish: each version's changes saved as a file and brought back in; a copy of the page as readers will see it.
   Changes are kept on this device as they are made; readers see them only once they are published. */
(function () {
  "use strict";
  var D = document, WIN = window, H = WIN.__opHall, L = WIN.__opLayer;
  if (!H || !L || !H.build || !H.build.author || WIN.__opStudio) return;

  /* ---------------------------------------------------------------- its words, in English and in French */
  var T = {
    en: { author: "Author", studio: "Author Studio", close: "Close", kept: "All changes kept", count1: "1 change in this version", countN: "{n} changes in this version",
      full: "This device's storage is full: save this version's changes as a file (Publish), then undo some", editing: "Editing",
      main: "Main version", newV: "New version", rename: "Rename", del: "Delete", fromMain: "From the main version", fromBuilt: "From the page as built",
      vName: "Name of the new version", vMake: "Make it", cancel: "Cancel", vDel: "Delete the version “{v}” and its changes?", yesDel: "Delete",
      tPage: "The page", tRooms: "Rooms", tLook: "Look", tLog: "Change log", tPub: "Publish",
      direct: "Click any words on the page to rewrite them right where they are. A change is kept when you click away. Click a card, a picture or a section to choose it, then hide, move, delete or add after it here.",
      leave: "A change is kept when you leave its field.", roomOf: "{app}’s room", roomWords: "The words of every room", wTour: "The tour key", wAlone: "The key that opens it alone",
      wTry: "The heading of the list", wRuns: "The words before where it runs", wShown: "The words before the build", allWords: "Every other word of the rooms and the bar",
      pick: "Choose a part on the page", picking: "Point at a part of the page and press it. Escape stops.", stopPick: "Stop choosing",
      none: "No part chosen yet. Press Choose a part on the page, then press any words, card, picture or heading.",
      chosen: "The part chosen", around: "Choose the part around it", rewrite: "Rewrite it on the page", rewriteHint: "Type on the page itself. Done keeps it; Escape leaves it as it was.",
      container: "This part holds other parts. To rewrite words, click a heading or a paragraph inside it.",
      done: "Done", link: "Where it leads", linkSet: "Keep the address", pic: "Change the picture", alt: "What the picture shows (read aloud to those who cannot see it)", altSet: "Keep it",
      hide: "Hide in this version", show: "Show again", up: "Move up", down: "Move down", delPart: "Delete it", delAsk: "Delete this part from this version? Undo, at the top of the studio, brings it back, and so does History.",
      add: "Add after it", aPara: "A paragraph", aHead: "A heading", aQuote: "A quotation", aPic: "A picture", aRule: "A divider", aNote: "A footnote at its end",
      newPara: "New words. Choose them on the page to rewrite them.", newHead: "A new heading", newQuote: "A new quotation.",
      noteText: "The footnote's words", noteAdd: "Add the footnote", picDay: "The picture by Day", picNight: "Its Night picture (optional)", picCap: "Its caption (optional)", picAdd: "Add the picture",
      hidden: "Parts this version leaves out", hiddenNone: "None.",
      kHead: "Heading", kPara: "Paragraph", kItem: "Item of a list", kList: "List", kLink: "Link", kPic: "Picture", kCard: "Card", kSec: "Section", kQuote: "Quotation", kKey: "Key", kWords: "Words", kPart: "Part",
      shows: "Which apps this version shows, and in what order", showsHint: "An app left out leaves this version with its seal, its card and its room.",
      writing: "Writing in", english: "English", french: "Français",
      fName: "Name", fLine: "The line under its name", fAbout: "About the app", fTries: "Try this (one per line)", fRuns: "Where it runs", fDate: "Its date",
      fScreen: "The screen it opens at", scComputer: "Computer", scTablet: "Tablet", scPhone: "Phone",
      fEdition: "The edition it opens on in this version", fOnly: "Show that edition only", fEdName: "The name of edition {n}",
      words: "The words of every room and of the bar", wordsHint: "Search, then rewrite; a change is kept when you leave its field.", search: "Search the words",
      more: "{n} more: search to narrow them.",
      colours: "Colours", cAccent: "Links and marks", cKeys: "The main keys", cGold: "Gold", cPaper: "Paper", day: "By Day", night: "By Night",
      type: "Type", fHead: "Headings", fText: "Text", fCaps: "Small capitals", asBuilt: "As built",
      depth: "Depth of keys and cards", quiet: "Quiet", deep: "Deep", size: "Size of the page", space: "Space between sections", compact: "Compact", airy: "Airy",
      round: "Corners", sharper: "Sharper", rounder: "Rounder", lookReset: "Back to the look as built",
      meta: "The page's details", mTitle: "Its title (the window and the tab)", mDesc: "Its description (for search engines and links)", mLoad: "The line while it opens",
      logNone: "No change in this version yet.", undoLast: "Undo the last change", again: "Start again from the page as built",
      againAsk: "Start this version again from the page as built? Every change stays in the log, and each can be brought back by undoing this.", yesAgain: "Start again",
      undo: "Undo", published: "published", notFound: "not found in this build",
      sHtml: "Rewrote", sAttr: "Changed a part", sDel: "Deleted a part", sIns: "Added", sMove: "Moved a part", sLook: "The look", sApp: "Room", sWord: "Words",
      sHide: "Hid a part", sShow: "Showed a part again", sSeals: "Which apps it shows", sEd: "The edition it opens on", sMeta: "The page's details", sReset: "Started again from the page as built",
      pubTitle: "Publish", pubHint: "Your changes are kept on this device. Readers see them only once you publish.",
      exp1: "Save this version's changes as a file", expAll: "Save every version as a file", copy: "Copy this version's changes",
      copied: "Copied.", saved: "Saved.", notSaved: "This device did not save the file. Copy the changes instead.",
      imp: "Bring in a file of changes", impNew: "As a new version", impHere: "In place of this version's changes", impBad: "This file holds no changes of the Offline Project.",
      impDone: "Brought in.", pageCopy: "Save a copy of the page as readers will see it", pageCopyHint: "The page with this version's changes laid into it and no studio, to keep or to share. To publish them on the website, save this version's changes as a file: once baked into the site (studio/bake_steps.py), every reader sees them.",
      paste: "Or paste changes here", pasteKeep: "Bring them in",
      tHist: "History", undoK: "Undo", redoK: "Redo", nothingUndo: "Nothing to undo in this version.", nothingRedo: "Nothing to redo.",
      undone: "Undone: {w}", redone: "Done again: {w}", onMain: "The main version stays as it is: your first change goes into a new copy of it.",
      onCopy: "You are editing a copy, {v}. The main version is unchanged.", toCopy: "Your change went into a new copy, {v}. The main version is kept as it was.",
      workName: "Working copy, {d}", makeMain: "Make this the main version", makeMainAsk: "Make {v} the main version? The main version as it is now is kept as a version of its own, {w}, and can be taken up again at any time.",
      yesMain: "Make it the main version", mainWas: "The main version as it was, {d}", madeMain: "{v} is the main version now. The one before it is kept as {w}.",
      histOf: "The history of {v}", histHint: "Every change leaves a point here, and every change ever made is kept on this device. Restore any point: the state before it is kept as a point too, so a restore can be undone.",
      histNone: "No change in this version yet.", restore: "Restore", restoreCopy: "As a new copy", restored: "Restored to {d}.", restoredCopy: "Made a new copy from {d}: {v}.",
      hOpened: "As it was when the studio opened", hBefore: "Before restoring", hFrom: "Made from {v}", hFromMain: "Made from the main version", hRestore: "Restored a point of {d}", hMain: "Became the main version", hKept: "Kept from the main version",
      hUndoLast: "Undid the last change", hRemove: "Undid a change", hImport: "Brought in changes", hBack: "Brought back from Deleted versions",
      versAll: "Every version", open: "Open", cmpWith: "Compare", cmpTitle: "Comparing {a} and {b}", cmpShow: "Show {v}", cmpStop: "Stop comparing",
      cmpOnly: "Only in {v}", cmpSame: "The two versions hold the same changes.", trash: "Deleted versions", trashNone: "No version has been deleted.",
      bringBack: "Bring back", forGood: "Delete for good", forGoodAsk: "Delete {v} for good? It cannot be brought back after this.", gone: "deleted {d}",
      vDelKept: "Delete {v}? It goes to Deleted versions in History, and can be brought back from there.", steps: "{n} changes", step1: "1 change", fromThis: "From this version, {v}",
      modeHead: "Editing rules", strictK: "Strict", flexK: "Flexible", strictHint: "Strict: every change goes straight into the version that is open, the main one too, and a deletion is final.",
      flexHint: "Flexible: every change goes into a copy, and Undo, Redo, History and restore keep everything you have made.",
      delAskStrict: "Delete this part from this version? Undo is in the Change log.", vDelStrict: "Delete the version “{v}” and its changes?",
      pubVers: "Publish any version", pubVersHint: "Each version on its own: save it as a page readers can open, or save its changes as a file, without opening it.",
      asPage: "Save as a page", itsChanges: "Save its changes" },
    fr: { author: "Auteur", studio: "Atelier de l’auteur", close: "Fermer", kept: "Toutes les modifications gardées", count1: "1 modification dans cette version", countN: "{n} modifications dans cette version",
      full: "La mémoire de cet appareil est pleine : enregistrez les modifications de cette version dans un fichier (Publier), puis annulez-en quelques-unes", editing: "Version",
      main: "Version principale", newV: "Nouvelle version", rename: "Renommer", del: "Supprimer", fromMain: "À partir de la version principale", fromBuilt: "À partir de la page telle que construite",
      vName: "Nom de la nouvelle version", vMake: "La créer", cancel: "Annuler", vDel: "Supprimer la version « {v} » et ses modifications ?", yesDel: "Supprimer",
      tPage: "La page", tRooms: "Salles", tLook: "Apparence", tLog: "Journal", tPub: "Publier",
      direct: "Cliquez sur n’importe quels mots de la page pour les réécrire là où ils sont. Une modification est gardée quand vous cliquez ailleurs. Cliquez sur une carte, une image ou une section pour la choisir, puis masquez-la, déplacez-la, supprimez-la ou ajoutez après elle ici.",
      leave: "Une modification est gardée quand vous quittez son champ.", roomOf: "La salle de {app}", roomWords: "Les mots de chaque salle", wTour: "La touche de la visite", wAlone: "La touche qui l’ouvre seule",
      wTry: "Le titre de la liste", wRuns: "Les mots avant où elle fonctionne", wShown: "Les mots avant la version", allWords: "Tous les autres mots des salles et de la barre",
      pick: "Choisir une partie de la page", picking: "Pointez une partie de la page et appuyez dessus. Échap arrête.", stopPick: "Arrêter de choisir",
      none: "Aucune partie choisie. Appuyez sur Choisir une partie de la page, puis sur des mots, une carte, une image ou un titre.",
      chosen: "La partie choisie", around: "Choisir la partie qui l’entoure", rewrite: "La réécrire sur la page", rewriteHint: "Écrivez sur la page même. Terminé la garde ; Échap la laisse telle quelle.",
      container: "Cette partie en contient d’autres. Pour réécrire des mots, cliquez sur un titre ou un paragraphe à l’intérieur.",
      done: "Terminé", link: "Où mène le lien", linkSet: "Garder l’adresse", pic: "Changer l’image", alt: "Ce que montre l’image (lu à voix haute à qui ne la voit pas)", altSet: "Le garder",
      hide: "Masquer dans cette version", show: "Montrer de nouveau", up: "Monter", down: "Descendre", delPart: "La supprimer", delAsk: "Supprimer cette partie de cette version ? Annuler, en haut de l’atelier, la fait revenir, tout comme l’Historique.",
      add: "Ajouter après", aPara: "Un paragraphe", aHead: "Un titre", aQuote: "Une citation", aPic: "Une image", aRule: "Un séparateur", aNote: "Une note à la fin",
      newPara: "Nouveaux mots. Choisissez-les sur la page pour les réécrire.", newHead: "Un nouveau titre", newQuote: "Une nouvelle citation.",
      noteText: "Les mots de la note", noteAdd: "Ajouter la note", picDay: "L’image de jour", picNight: "Son image de nuit (facultative)", picCap: "Sa légende (facultative)", picAdd: "Ajouter l’image",
      hidden: "Parties que cette version laisse de côté", hiddenNone: "Aucune.",
      kHead: "Titre", kPara: "Paragraphe", kItem: "Élément de liste", kList: "Liste", kLink: "Lien", kPic: "Image", kCard: "Carte", kSec: "Section", kQuote: "Citation", kKey: "Touche", kWords: "Mots", kPart: "Partie",
      shows: "Les apps que montre cette version, et leur ordre", showsHint: "Une app laissée de côté quitte cette version avec son sceau, sa carte et sa salle.",
      writing: "Écrire en", english: "English", french: "Français",
      fName: "Nom", fLine: "La ligne sous son nom", fAbout: "À propos de l’app", fTries: "À essayer (un par ligne)", fRuns: "Où elle fonctionne", fDate: "Sa date",
      fScreen: "L’écran où elle s’ouvre", scComputer: "Ordinateur", scTablet: "Tablette", scPhone: "Téléphone",
      fEdition: "L’édition où elle s’ouvre dans cette version", fOnly: "Ne montrer que cette édition", fEdName: "Le nom de l’édition {n}",
      words: "Les mots de chaque salle et de la barre", wordsHint: "Cherchez, puis réécrivez ; une modification est gardée quand vous quittez son champ.", search: "Chercher dans les mots",
      more: "{n} de plus : cherchez pour les réduire.",
      colours: "Couleurs", cAccent: "Liens et marques", cKeys: "Les touches principales", cGold: "Or", cPaper: "Papier", day: "De jour", night: "De nuit",
      type: "Caractères", fHead: "Titres", fText: "Texte", fCaps: "Petites capitales", asBuilt: "Tel que construit",
      depth: "Relief des touches et des cartes", quiet: "Discret", deep: "Profond", size: "Taille de la page", space: "Espace entre les sections", compact: "Serré", airy: "Aéré",
      round: "Coins", sharper: "Plus nets", rounder: "Plus ronds", lookReset: "Revenir à l’apparence telle que construite",
      meta: "Les détails de la page", mTitle: "Son titre (la fenêtre et l’onglet)", mDesc: "Sa description (pour les moteurs de recherche et les liens)", mLoad: "La ligne pendant l’ouverture",
      logNone: "Aucune modification dans cette version pour l’instant.", undoLast: "Annuler la dernière modification", again: "Recommencer à partir de la page telle que construite",
      againAsk: "Recommencer cette version à partir de la page telle que construite ? Chaque modification reste dans le journal, et annuler ceci les ramène.", yesAgain: "Recommencer",
      undo: "Annuler", published: "publiée", notFound: "introuvable dans cette version de la page",
      sHtml: "Réécrit", sAttr: "Partie modifiée", sDel: "Partie supprimée", sIns: "Ajouté", sMove: "Partie déplacée", sLook: "L’apparence", sApp: "Salle", sWord: "Mots",
      sHide: "Partie masquée", sShow: "Partie montrée de nouveau", sSeals: "Les apps qu’elle montre", sEd: "L’édition où elle s’ouvre", sMeta: "Les détails de la page", sReset: "Recommencé à partir de la page telle que construite",
      pubTitle: "Publier", pubHint: "Vos modifications sont gardées sur cet appareil. Les lecteurs ne les voient qu’une fois publiées.",
      exp1: "Enregistrer les modifications de cette version dans un fichier", expAll: "Enregistrer toutes les versions dans un fichier", copy: "Copier les modifications de cette version",
      copied: "Copié.", saved: "Enregistré.", notSaved: "Cet appareil n’a pas enregistré le fichier. Copiez plutôt les modifications.",
      imp: "Apporter un fichier de modifications", impNew: "Comme nouvelle version", impHere: "À la place des modifications de cette version", impBad: "Ce fichier ne contient aucune modification de l’Offline Project.",
      impDone: "Apporté.", pageCopy: "Enregistrer une copie de la page telle que la verront les lecteurs", pageCopyHint: "La page avec les modifications de cette version, sans atelier, à garder ou à partager. Pour les publier sur le site, enregistrez les modifications de cette version dans un fichier : une fois intégrées au site (studio/bake_steps.py), chaque lecteur les voit.",
      paste: "Ou collez des modifications ici", pasteKeep: "Les apporter",
      tHist: "Historique", undoK: "Annuler", redoK: "Rétablir", nothingUndo: "Rien à annuler dans cette version.", nothingRedo: "Rien à rétablir.",
      undone: "Annulé : {w}", redone: "Rétabli : {w}", onMain: "La version principale reste telle quelle : votre première modification va dans une nouvelle copie.",
      onCopy: "Vous modifiez une copie, {v}. La version principale reste inchangée.", toCopy: "Votre modification est allée dans une nouvelle copie, {v}. La version principale est gardée telle qu’elle était.",
      workName: "Copie de travail, {d}", makeMain: "En faire la version principale", makeMainAsk: "Faire de {v} la version principale ? La version principale actuelle est gardée comme une version à part, {w}, et peut être reprise à tout moment.",
      yesMain: "En faire la version principale", mainWas: "La version principale telle qu’elle était, {d}", madeMain: "{v} est maintenant la version principale. La précédente est gardée sous le nom {w}.",
      histOf: "L’historique de {v}", histHint: "Chaque modification laisse ici un point, et chaque modification faite est gardée sur cet appareil. Restaurez n’importe quel point : l’état d’avant est gardé lui aussi, si bien qu’une restauration peut être annulée.",
      histNone: "Aucune modification dans cette version pour l’instant.", restore: "Restaurer", restoreCopy: "En nouvelle copie", restored: "Restauré au {d}.", restoredCopy: "Nouvelle copie faite à partir du {d} : {v}.",
      hOpened: "Tel qu’il était à l’ouverture de l’atelier", hBefore: "Avant la restauration", hFrom: "Faite à partir de {v}", hFromMain: "Faite à partir de la version principale", hRestore: "Restauré un point du {d}", hMain: "Devenue la version principale", hKept: "Gardée de la version principale",
      hUndoLast: "Annulé la dernière modification", hRemove: "Annulé une modification", hImport: "Apporté des modifications", hBack: "Reprise des versions supprimées",
      versAll: "Toutes les versions", open: "Ouvrir", cmpWith: "Comparer", cmpTitle: "Comparaison de {a} et {b}", cmpShow: "Montrer {v}", cmpStop: "Arrêter la comparaison",
      cmpOnly: "Seulement dans {v}", cmpSame: "Les deux versions contiennent les mêmes modifications.", trash: "Versions supprimées", trashNone: "Aucune version n’a été supprimée.",
      bringBack: "Reprendre", forGood: "Supprimer définitivement", forGoodAsk: "Supprimer {v} définitivement ? Elle ne pourra plus être reprise.", gone: "supprimée le {d}",
      vDelKept: "Supprimer {v} ? Elle va dans les versions supprimées de l’Historique, d’où elle peut être reprise.", steps: "{n} modifications", step1: "1 modification", fromThis: "À partir de cette version, {v}",
      modeHead: "Règles de modification", strictK: "Strictes", flexK: "Souples", strictHint: "Strictes : chaque modification va directement dans la version ouverte, la principale comprise, et une suppression est définitive.",
      flexHint: "Souples : chaque modification va dans une copie, et Annuler, Rétablir, l’Historique et la restauration gardent tout ce que vous avez fait.",
      delAskStrict: "Supprimer cette partie de cette version ? L’annulation est dans le journal des modifications.", vDelStrict: "Supprimer la version « {v} » et ses modifications ?",
      pubVers: "Publier n’importe quelle version", pubVersHint: "Chaque version à part : l’enregistrer comme une page que les lecteurs peuvent ouvrir, ou enregistrer ses modifications dans un fichier, sans l’ouvrir.",
      asPage: "Enregistrer comme page", itsChanges: "Enregistrer ses modifications" }
  };
  function lang() { try { return H.lang() === "fr" ? "fr" : "en"; } catch (e) { return "en"; } }
  /* 1 January 2027: the studio speaks English or French; it writes in every language of the hall (her words, 29 December 2026: "translate
     the Offline Project apps into all 8 languages ... as well as both American English and British English"), and an edit of the page's
     words belongs to the language it was made in (the hall lays each language's words under the author's changes) */
  function hallLang() { try { return H.lang() || "en"; } catch (e) { return "en"; } }
  function hallLangs() { try { return (H.langs && H.langs()) || ["en", "fr"]; } catch (e) { return ["en", "fr"]; } }
  function langName(l) { try { return (H.native && H.native(l)) || l; } catch (e) { return l; } }
  function t(k, o) { var v = T[lang()][k]; if (v == null) v = T.en[k]; return o ? String(v).replace(/\{(\w+)\}/g, function (m, n) { return o[n] != null ? o[n] : m; }) : v; }

  /* ---------------------------------------------------------------- small helpers */
  function $(id) { return D.getElementById(id); }
  function mk(tag, cls, txt) { var e = D.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function key(txt, fn, cls) { var b = mk("button", "key sm" + (cls ? " " + cls : ""), txt); b.type = "button"; if (fn) b.addEventListener("click", fn); return b; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function field(label, input) { var w = mk("label", "ops-field"); w.appendChild(mk("span", null, label)); w.appendChild(input); return w; }
  function text(val, onKeep, multi, type) { var i = mk(multi ? "textarea" : "input"); if (!multi) i.type = type || "text"; i.value = val == null ? "" : val;
    var last = i.value; function keep() { if (i.value !== last) { last = i.value; onKeep(i.value); } } i.addEventListener("change", keep); i.addEventListener("blur", keep); return i; }
  function select(opts, val, onPick) { var s = mk("select"); opts.forEach(function (o) { var op = mk("option", null, o[1]); op.value = o[0]; if (String(o[0]) === String(val)) op.selected = true; s.appendChild(op); });
    s.addEventListener("change", function () { onPick(s.value); }); return s; }
  function newId() { return "n" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  /* what the hall holds of the apps, their words and this version (the window pack_site.py opens in the apps' copy of the hall) */
  function st() { try { return (H.state && H.state()) || {}; } catch (e) { return {}; } }
  function g(name) { var o = st(); return { APPS: o.apps, HIDDEN_APPS: o.hidden, SEAL_ORDER: o.order, EDITION_OF: o.editionOf, EDITION_ONLY: o.editionOnly, W: o.words, META: o.meta }[name]; }
  function snip(s, n) { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1) + "\u2026" : s; }
  function readFile(f, asText) { return new Promise(function (ok, no) { var r = new FileReader(); r.onload = function () { ok(r.result); }; r.onerror = no; if (asText) r.readAsText(f); else r.readAsDataURL(f); }); }
  function b64(s) { return btoa(unescape(encodeURIComponent(s))); }
  function tell(el, s) { if (!el) return; el.textContent = s; clearTimeout(el.__t); el.__t = setTimeout(function () { el.textContent = ""; }, 4200); }

  /* a file out of the app, by the app's own Save (the Mac and Windows apps' Save dialog; the iPhone, iPad and Fire tablet's share and
     save sheet), else as a download in a browser */
  function saveFile(name, mime, data) {
    var enc = b64(data);
    try { if (WIN.pywebview && WIN.pywebview.api && WIN.pywebview.api.save_file) return Promise.resolve(WIN.pywebview.api.save_file(name, mime, enc)).then(function (r) { return r !== false; }); } catch (e) {}
    try { var n = WIN.OfflineNative || WIN.CarpeNative; if (n && n.saveFile) return Promise.resolve(n.saveFile(name, mime, enc)).then(function (r) { return r !== false; }); } catch (e) {}
    try { var url = URL.createObjectURL(new Blob([data], { type: mime })), a = mk("a"); a.href = url; a.download = name; D.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000); return Promise.resolve(true); } catch (e) { return Promise.resolve(false); }
  }
  function copyText(s) { try { if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(s).then(function () { return true; }, function () { return copyOld(s); }); } catch (e) {} return Promise.resolve(copyOld(s)); }
  function copyOld(s) { try { var ta = mk("textarea"); ta.value = s; ta.style.cssText = "position:fixed;left:-9999px;top:0"; D.body.appendChild(ta); ta.select(); var ok = D.execCommand("copy"); ta.remove(); return ok; } catch (e) { return false; } }

  /* ---------------------------------------------------------------- versions: the main one ("") and hers, each with its own steps */
  function versions() { try { var v = JSON.parse(localStorage.getItem("op:author:versions") || "[]"); return Array.isArray(v) ? v.filter(function (x) { return x && x.id; }) : []; } catch (e) { return []; } }
  function setVersions(v) { try { localStorage.setItem("op:author:versions", JSON.stringify(v)); } catch (e) {} }
  function vName(id) { if (!id) return t("main"); var v = versions().filter(function (x) { return x.id === id; })[0]; return v ? v.name : t("main"); }
  function makeVersion(name, from) { var id = "v" + Date.now().toString(36), vs = versions(); vs.push({ id: id, name: name || t("newV"), made: new Date().toISOString() }); setVersions(vs);
    L.setList(id, from === "main" ? L.stepsOf("") : from === "this" ? L.stepsOf(L.version()) : []); L.use(id); return id; }

  /* ---------------------------------------------------------------- the editing rules (1 January 2027)
     Her words (1 January 2027): "I actually want a version of the Offline Project that keeps the strict editing rules of the main version
     being edited directly and deletions being permanent but I also want the separate vesion that gives me more flexibility and more control
     over the editing and publishing of the different versions of the Offline Project." So the studio has two ways: strict, as it always was
     (every change straight into the version open, the main one too; a deletion final), and flexible (the safekeeping below, and every
     version published on its own). An edition fixes its way (BUILD.studioMode, written by pack_site.py); a copy with none fixed lets her
     choose at the top of the studio, and opens strict. */
  function fixedMode() { try { var m = H.build && H.build.studioMode; return m === "strict" || m === "flexible" ? m : ""; } catch (e) { return ""; } }
  function mode() { var f = fixedMode(); if (f) return f; try { return localStorage.getItem("op:author:mode") === "flexible" ? "flexible" : "strict"; } catch (e) { return "strict"; } }
  function flex() { return mode() === "flexible"; }

  /* ---------------------------------------------------------------- safekeeping (1 January 2027)
     Her words (1 January 2027): "I want a way built-in to restore and undo any edits, on many occasions I deleted a section or changed a text
     and clicked on "Done" but I changed my mind and tried to recover the old work/version and it was fully gone and I could not bring it
     back ... I want the app to actually save the current version and have the edits apply to another copy that isn't the main version so that
     I could potentially have a way to get back to my old work and versions of the app in case I want to compare them or accidently deleted an
     important section or any number of reasons."
     So the main version is never changed by an edit: the first change made while it is open goes into a new working copy made from it, and it
     becomes the main version only when she says so (the main version as it was is then kept as a version of its own). Every change of every
     version leaves a point in that version's history, and every change ever made is kept (op:author:archive), so any point can be restored,
     in place (the state before is kept as a point first) or as a new copy. Undo and Redo stand in the studio's head and answer Cmd or Ctrl Z
     and Shift Cmd or Ctrl Z. A deleted version goes to Deleted versions, with every change it held, and can be brought back. Two versions can
     be compared: the page turns from one to the other at a press, and the changes found in only one of them are listed. */
  var SK = "op:author:";
  function lsGet(k, d) { try { var v = JSON.parse(localStorage.getItem(SK + k)); return v == null ? d : v; } catch (e) { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(SK + k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  function stamp(iso) { var d = iso ? new Date(iso) : new Date(); try { return d.toLocaleString(lang() === "fr" ? "fr-FR" : "en-GB", { dateStyle: "medium", timeStyle: "short" }); } catch (e) { return d.toISOString().slice(0, 16).replace("T", " "); } }
  function keepOps(list) { var a = lsGet("archive", {}), n = 0; (list || []).forEach(function (op) { if (op && op.id && !a[op.id]) { a[op.id] = op; n++; } }); if (n) lsSet("archive", a); }
  function opsOf(ids) { var a = lsGet("archive", {}), b = {}; L.baked().forEach(function (o) { if (o && o.id) b[o.id] = o; });
    return (ids || []).map(function (id) { return a[id] || b[id]; }).filter(Boolean); }
  function hk(v) { return "hist:" + (v || "main"); }
  function hist(v) { var h = lsGet(hk(v), []); return Array.isArray(h) ? h : []; }
  function listNow(v) { return v ? L.stepsOf(v) : L.stepsOf("").filter(function (o) { return L.baked().indexOf(o) < 0; }); }
  /* the journal (hist:) keeps every state a version has ever reached, undone ones too, and only grows; the stack (stack:) is the way Undo
     walks back and Redo forward again */
  function sk(v) { return "stack:" + (v || "main"); }
  function stack(v) { var x = lsGet(sk(v), []); return Array.isArray(x) ? x : []; }
  function record(v, what, ids, toStack) { var now = new Date().toISOString(), h = hist(v), last = h[h.length - 1];
    if (!(last && last.what === what && last.ids.join(",") === ids.join(","))) { h.push({ at: now, what: what || "", ids: ids }); if (h.length > 400) h.splice(1, h.length - 400);
      if (!lsSet(hk(v), h)) { h.splice(1, Math.min(120, h.length - 2)); lsSet(hk(v), h); } }
    if (toStack) { var st = stack(v), top = st[st.length - 1]; if (!(top && top.ids.join(",") === ids.join(","))) { st.push({ at: now, what: what || "", ids: ids }); if (st.length > 240) st.splice(1, st.length - 240); lsSet(sk(v), st); } } }
  function point(what, v) { v = v == null ? L.version() : v; var list = listNow(v); keepOps(list); var ids = list.map(function (o) { return o.id; }), st = stack(v), top = st[st.length - 1];
    if (top && top.ids.join(",") === ids.join(",")) return false; record(v, what, ids, true); return true; }
  function firstPoint(v) { if (!stack(v).length) { var list = listNow(v); keepOps(list); record(v, t("hOpened"), list.map(function (o) { return o.id; }), true); } }
  function sayOp(op) { var s = said(op); return s[0] + (s[1] ? " \u00b7 " + s[1] : ""); }
  /* the main version kept: an edit made while it is open goes into a new copy of it */
  function toCopy() { firstPoint(""); var id = makeVersion(t("workName", { d: stamp() }), "main"); point(t("hFromMain"), id); S.note = t("toCopy", { v: vName(id) }); return id; }
  function change(fn, what) { if (!L.version()) toCopy(); else firstPoint(L.version()); fn(); S.redo = []; point(what); after(); if (S.note) paintHead(); }
  function setTo(v, ids) { L.setList(v, opsOf(ids)); }
  function undo() { var v = L.version(), st = stack(v); if (st.length < 2) { S.note = t("nothingUndo"); paintHead(); return; }
    var cur = st.pop(); lsSet(sk(v), st); (S.redo = S.redo || []).push({ v: v, what: cur.what, ids: cur.ids }); var prev = st[st.length - 1]; setTo(v, prev.ids);
    record(v, t("undone", { w: cur.what || "" }), prev.ids, false); S.note = t("undone", { w: cur.what || "" }); paint(); }
  function redo() { var r = (S.redo || []).pop(); if (!r || r.v !== L.version()) { S.note = t("nothingRedo"); paintHead(); return; }
    setTo(r.v, r.ids); var st = stack(r.v); st.push({ at: new Date().toISOString(), what: r.what, ids: r.ids }); lsSet(sk(r.v), st);
    record(r.v, t("redone", { w: r.what || "" }), r.ids, false); S.note = t("redone", { w: r.what || "" }); paint(); }
  function restorePoint(p, asCopy) { var v = L.version();
    if (asCopy) { var id = makeVersion(t("workName", { d: stamp() }), "built"); setTo(id, p.ids); record(id, t("hRestore", { d: stamp(p.at) }), p.ids, true); S.note = t("restoredCopy", { d: stamp(p.at), v: vName(id) }); paint(); return; }
    point(t("hBefore"), v); setTo(v, p.ids); S.redo = []; record(v, t("hRestore", { d: stamp(p.at) }), p.ids, true); S.note = t("restored", { d: stamp(p.at) }); paint(); }
  /* a copy made the main version: the main version as it was is kept as a version of its own; the main version then holds exactly what the
     copy holds (a fresh start, then each of the copy's changes, under ids of its own) */
  function promote() { var v = L.version(); if (!v) return; var was = t("mainWas", { d: stamp() }), keepId = "v" + Date.now().toString(36) + "m", vs = versions();
    vs.push({ id: keepId, name: was, made: new Date().toISOString() }); setVersions(vs); L.setList(keepId, L.stepsOf("")); point(t("hKept"), keepId);
    firstPoint(""); var now = new Date().toISOString(), n = 0, copy = L.stepsOf(v).map(function (o) { var c = JSON.parse(JSON.stringify(o)); c.id = "m" + Date.now().toString(36) + (n++).toString(36) + Math.random().toString(36).slice(2, 5); return c; });
    var name = vName(v); L.use(""); L.setList("", [{ t: "reset", id: "m" + Date.now().toString(36) + "r", when: now }].concat(copy)); point(t("hMain"), "");
    S.note = t("madeMain", { v: name, w: was }); paint(); }
  /* a version deleted goes to Deleted versions, with every change it held */
  function trash() { var x = lsGet("trash", []); return Array.isArray(x) ? x : []; }
  function delVersion(id) { var vs = versions(), v = vs.filter(function (x) { return x.id === id; })[0]; if (!v) return; point(t("hRemove"), id);
    var tr = trash(); tr.push({ id: id, name: v.name, made: v.made, gone: new Date().toISOString() }); lsSet("trash", tr); setVersions(vs.filter(function (x) { return x.id !== id; })); L.use(""); }
  function bringBack(id) { var tr = trash(), x = tr.filter(function (y) { return y.id === id; })[0]; if (!x) return; var vs = versions(); vs.push({ id: x.id, name: x.name, made: x.made }); setVersions(vs);
    lsSet("trash", tr.filter(function (y) { return y.id !== id; })); L.use(x.id); point(t("hBack"), x.id); paint(); }
  function forGood(id) { lsSet("trash", trash().filter(function (y) { return y.id !== id; })); L.dropList(id); try { localStorage.removeItem(SK + hk(id)); localStorage.removeItem(SK + sk(id)); } catch (e) {} paint(); }
  /* two versions compared: the page turns from one to the other; what only one of them holds is listed */
  function cmpBar() { var b = $("opsCmp"); if (!S.cmp) { if (b) b.remove(); return; } if (!b) { b = mk("div"); b.id = "opsCmp"; D.body.appendChild(b); } b.innerHTML = "";
    b.appendChild(mk("b", null, t("cmpTitle", { a: vName(S.cmp.a), b: vName(S.cmp.b) })));
    [S.cmp.a, S.cmp.b].forEach(function (v) { var k = key(t("cmpShow", { v: vName(v) }), function () { endInline(false); L.use(v); paint(); }); k.setAttribute("aria-pressed", L.version() === v ? "true" : "false"); b.appendChild(k); });
    b.appendChild(key(t("cmpStop"), function () { S.cmp = null; cmpBar(); paintBody(); })); }
  D.addEventListener("keydown", function (e) { if (!S.open || !flex() || !(e.metaKey || e.ctrlKey) || String(e.key).toLowerCase() !== "z") return;
    var a = D.activeElement; if (S.edit || (a && (a.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName)))) return;
    e.preventDefault(); if (e.shiftKey) redo(); else undo(); }, true);

  /* ---------------------------------------------------------------- the studio itself */
  var S = { open: false, tab: "page", sel: "", picking: false, edit: null, wlang: hallLang(), wq: "", ask: null };
  var bar = D.querySelector(".bar .minikeys"), akey;
  if (bar) { akey = mk("button", "key sm"); akey.type = "button"; akey.id = "authorKey"; akey.setAttribute("aria-pressed", "false");
    akey.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20l4.2-1 10-10a2.1 2.1 0 0 0-3-3l-10 10L4 20z"/><path d="M13.5 6.5l3 3"/></svg><span class="word"></span>';
    bar.insertBefore(akey, bar.firstChild); akey.addEventListener("click", function () { setOpen(!S.open); }); }
  var box = mk("aside", "ops"); box.id = "opStudio"; box.hidden = true; box.setAttribute("role", "dialog");
  var head = mk("div", "ops-head"), tabs = mk("div", "ops-tabs"), body = mk("div", "ops-body"), foot = mk("div", "ops-foot");
  tabs.setAttribute("role", "tablist"); box.appendChild(head); box.appendChild(tabs); box.appendChild(body); box.appendChild(foot); D.body.appendChild(box);
  var hov = mk("div"); hov.id = "opsHover"; var selBox = mk("div"); selBox.id = "opsSel"; D.body.appendChild(hov); D.body.appendChild(selBox);
  var inl = mk("div"); inl.id = "opsInline"; D.body.appendChild(inl);

  function barEdge() { var b = D.querySelector(".bar"); if (b) D.documentElement.style.setProperty("--ops-top", Math.max(0, Math.round(b.getBoundingClientRect().bottom)) + "px"); }
  WIN.addEventListener("resize", function () { if (S.open) barEdge(); });
  function setOpen(v) {
    S.open = !!v; if (S.open) { barEdge(); if (D.documentElement.classList.contains("in-room")) S.tab = "rooms"; } box.hidden = !S.open; D.documentElement.classList.toggle("op-authoring", S.open);
    if (akey) akey.setAttribute("aria-pressed", S.open ? "true" : "false");
    if (!S.open) { stopPick(); endInline(false); selBox.style.display = "none"; S.cmp = null; cmpBar(); } else { if (flex()) firstPoint(L.version()); paint(); }
  }
  WIN.__opAuthorOpen = function () { setOpen(true); };
  WIN.__opStudio = { open: function () { setOpen(true); }, close: function () { setOpen(false); }, isOpen: function () { return S.open; } };

  function paint() {
    if (akey) { akey.querySelector(".word").textContent = t("author"); akey.title = t("studio"); }
    box.setAttribute("aria-label", t("studio"));
    paintHead(); paintTabs(); paintBody();
    foot.textContent = t("pubHint");
  }
  function paintHead() {
    head.innerHTML = ""; var ti = mk("div", "ops-title"); ti.appendChild(mk("h2", null, t("studio"))); ti.appendChild(key(t("close"), function () { setOpen(false); })); head.appendChild(ti);
    var st = mk("div", "ops-state"); st.id = "opsState"; head.appendChild(st); paintState();
    var row = mk("div", "ops-ver"), cur = L.version(); row.appendChild(mk("label", null, t("editing")));
    var opts = [["", t("main")]].concat(versions().map(function (v) { return [v.id, v.name]; }));
    row.appendChild(select(opts, cur, function (v) { endInline(false); S.sel = ""; L.use(v); paint(); }));
    row.appendChild(key(t("newV"), function () { S.ask = { kind: "newV" }; paintHead(); }));
    if (cur) { row.appendChild(key(t("rename"), function () { S.ask = { kind: "rename" }; paintHead(); })); row.appendChild(key(t("del"), function () { S.ask = { kind: "delV" }; paintHead(); })); }
    head.appendChild(row);
    if (!fixedMode()) { var mr = mk("div", "ops-mode"); mr.appendChild(mk("span", "hint", t("modeHead") + ":"));
      [["strict", t("strictK")], ["flexible", t("flexK")]].forEach(function (x) { var k = key(x[1], function () { try { localStorage.setItem("op:author:mode", x[0]); } catch (e) {} S.redo = []; S.cmp = null; cmpBar(); if (x[0] === "flexible") firstPoint(L.version()); if (S.tab === "hist" && x[0] === "strict") S.tab = "page"; paint(); });
        k.setAttribute("aria-pressed", mode() === x[0] ? "true" : "false"); mr.appendChild(k); }); head.appendChild(mr); head.appendChild(mk("p", "ops-note ops-rule", t(flex() ? "flexHint" : "strictHint"))); }
    if (flex()) { var ur = mk("div", "ops-row ops-undo"); ur.appendChild(key("\u21b6 " + t("undoK"), undo)); ur.appendChild(key(t("redoK") + " \u21b7", redo));
      if (cur) ur.appendChild(key(t("makeMain"), function () { S.ask = { kind: "main" }; paintHead(); }, "pri")); head.appendChild(ur);
      var nt = mk("p", "ops-note ops-safe"); nt.setAttribute("aria-live", "polite"); nt.textContent = S.note || (cur ? t("onCopy", { v: vName(cur) }) : t("onMain")); head.appendChild(nt); }
    S.note = "";
    if (S.ask && S.ask.kind === "main" && cur) { var qm = mk("div", "ops-ask"); qm.appendChild(mk("p", null, t("makeMainAsk", { v: vName(cur), w: t("mainWas", { d: stamp() }) }))); var rm = mk("div", "ops-row");
      rm.appendChild(key(t("yesMain"), function () { S.ask = null; promote(); }, "pri")); rm.appendChild(key(t("cancel"), function () { S.ask = null; paintHead(); })); qm.appendChild(rm); head.appendChild(qm); }
    if (S.ask && (S.ask.kind === "newV" || S.ask.kind === "rename")) {
      var a = mk("div", "ops-ask"), nm = text(S.ask.kind === "rename" ? vName(cur) : "", function () {}); nm.placeholder = t("vName"); a.appendChild(field(t("vName"), nm));
      var r2 = mk("div", "ops-row"), from = cur && flex() ? "this" : "main";  /* (flexible, a copy open: a new version is made from it, unless she chooses otherwise) */
      if (S.ask.kind === "newV") { var fs = select((cur && flex() ? [["this", t("fromThis", { v: vName(cur) })]] : []).concat([["main", t("fromMain")], ["built", t("fromBuilt")]]), from, function (v) { from = v; }); r2.appendChild(fs); }
      r2.appendChild(key(S.ask.kind === "newV" ? t("vMake") : t("rename"), function () { var n = nm.value.trim() || t("newV");
        if (S.ask.kind === "newV") makeVersion(n, from); else { var vs = versions(); vs.forEach(function (x) { if (x.id === cur) x.name = n; }); setVersions(vs); }
        S.ask = null; paint(); }, "pri"));
      r2.appendChild(key(t("cancel"), function () { S.ask = null; paintHead(); })); a.appendChild(r2); head.appendChild(a); setTimeout(function () { try { nm.focus(); } catch (e) {} }, 30);
    }
    if (S.ask && S.ask.kind === "delV" && cur) {
      var q = mk("div", "ops-ask"); q.appendChild(mk("p", null, t(flex() ? "vDelKept" : "vDelStrict", { v: vName(cur) }))); var r3 = mk("div", "ops-row");
      r3.appendChild(key(t("yesDel"), function () { var id = L.version(); if (flex()) delVersion(id); else { L.use(""); L.dropList(id); setVersions(versions().filter(function (x) { return x.id !== id; })); } S.ask = null; paint(); }, "pri"));
      r3.appendChild(key(t("cancel"), function () { S.ask = null; paintHead(); })); q.appendChild(r3); head.appendChild(q);
    }
  }
  function paintState() { var st = $("opsState"); if (!st) return; var n = L.local().length; st.className = "ops-state" + (L.full() ? " warn" : "");
    st.innerHTML = ""; if (L.full()) { st.textContent = t("full"); return; } st.appendChild(mk("b", null, t("kept"))); st.appendChild(D.createTextNode(" \u00b7 " + (n === 1 ? t("count1") : t("countN", { n: n })))); }
  var TABS = [["page", "tPage"], ["rooms", "tRooms"], ["look", "tLook"], ["log", "tLog"], ["hist", "tHist"], ["pub", "tPub"]];
  function paintTabs() { tabs.innerHTML = ""; if (S.tab === "hist" && !flex()) S.tab = "page"; TABS.filter(function (x) { return x[0] !== "hist" || flex(); }).forEach(function (x) { var b = key(t(x[1]), function () { S.tab = x[0]; endInline(true); stopPick(); paintTabs(); paintBody(); });
    b.setAttribute("role", "tab"); b.setAttribute("aria-selected", S.tab === x[0] ? "true" : "false"); tabs.appendChild(b); }); }
  function paintBody() { var y = body.scrollTop; body.innerHTML = ""; ({ page: tabPage, rooms: tabRooms, look: tabLook, log: tabLog, hist: tabHist, pub: tabPub })[S.tab](); body.scrollTop = y; }
  function after() { paintState(); placeSel(); if (S.cmp) cmpBar(); }
  WIN.__opAfterRender = (function (prev) { return function () { try { if (prev) prev(); } catch (e) {} if (!S.open) return; after(); }; })(WIN.__opAfterRender);
  function push(op) { var r; if (!flex()) { r = L.push(op); after(); return r; } change(function () { r = L.push(op); }, sayOp(op)); return r; }

  /* ---------------------------------------------------------------- the page: choosing a part */
  function surfaces() { var s = H.surfaces || {}; return Object.keys(s).map(function (k) { return s[k]; }).filter(Boolean); }
  function onSurface(el) { return surfaces().some(function (s) { return s === el || s.contains(el); }); }
  /* (the tabs in the top bar stay tabs while the studio is open; their names are words of the bar, rewritten in Rooms) */
  function partOf(el) { if (el && el.closest && el.closest("#nav")) return null; var p = el && el.closest ? el.closest("[data-op]") : null; return p && onSurface(p) && !box.contains(p) ? p : null; }
  function frame(boxEl, el) { if (!el || !el.isConnected) { boxEl.style.display = "none"; return; } var r = el.getBoundingClientRect(); if (!r.width && !r.height) { boxEl.style.display = "none"; return; }
    boxEl.style.display = "block"; boxEl.style.left = r.left + "px"; boxEl.style.top = r.top + "px"; boxEl.style.width = r.width + "px"; boxEl.style.height = r.height + "px"; }
  function placeSel() { frame(selBox, S.open && S.sel ? L.find(S.sel) : null); if (S.edit) placeInline(); }
  function startPick() {}
  function stopPick() {}
  /* (30 December 2026, her words: "I can't just directly click on a surface and make edits like the original preview did") while the
     studio is open the page itself is the editor: the part under the pointer has a fine frame; a click on words writes in them where
     they are, the caret where the click fell; a click on a card, a picture or a section chooses it; links and keys do not lead away */
  function inStudio(t) { return box.contains(t) || inl.contains(t); }
  D.addEventListener("pointermove", function (e) { if (!S.open || S.edit || inStudio(e.target)) { if (!S.edit) hov.style.display = "none"; return; } frame(hov, partOf(e.target)); }, true);
  D.addEventListener("pointerleave", function () { hov.style.display = "none"; }, true);
  D.addEventListener("click", function (e) {
    if (!S.open || inStudio(e.target)) return;
    var ed = S.edit && L.find(S.edit.id);
    if (ed && ed.contains(e.target)) return;                       /* (writing: the caret moves as it would) */
    var p = partOf(e.target); if (!p) return;
    e.preventDefault(); e.stopPropagation();
    if (S.edit) endInline(true);
    var id = p.getAttribute("data-op"); S.sel = id; S.ask = null; hov.style.display = "none";
    if (S.tab !== "page") { S.tab = "page"; paintTabs(); }
    p = L.find(id); placeSel(); paintBody();
    if (p && wordsOnly(p)) startInline(p, e.clientX, e.clientY);
  }, true);
  D.addEventListener("keydown", function (e) { if (e.key === "Escape" && S.edit) { endInline(false); e.preventDefault(); } }, true);
  WIN.addEventListener("scroll", function () { if (S.open) placeSel(); }, true);
  WIN.addEventListener("resize", function () { if (S.open) placeSel(); });

  var BLOCKS = "div,section,article,aside,header,footer,nav,p,ul,ol,li,h1,h2,h3,h4,h5,h6,figure,table,img,svg,canvas,iframe,video,button,blockquote,form,hr";
  function kindOf(el) { var n = el.tagName.toLowerCase(), c = " " + (el.getAttribute("class") || "") + " ";
    if (/^h[1-6]$/.test(n)) return t("kHead"); if (n === "p") return t("kPara"); if (n === "li") return t("kItem"); if (n === "ul" || n === "ol") return t("kList");
    if (n === "a") return t("kLink"); if (n === "img" || n === "figure" || n === "svg") return t("kPic"); if (n === "blockquote") return t("kQuote"); if (n === "button") return t("kKey");
    if (/ card /.test(c)) return t("kCard"); if (n === "section") return t("kSec"); if (n === "span" || n === "b" || n === "em" || n === "i" || n === "strong") return t("kWords"); return t("kPart"); }
  function wordsOnly(el) { return !el.querySelector(BLOCKS) && !/^(img|svg|canvas|iframe|video|hr)$/i.test(el.tagName); }
  function sibling(el, dir) { var s = el; do { s = dir < 0 ? s.previousElementSibling : s.nextElementSibling; } while (s && !s.hasAttribute("data-op")); return s || null; }
  function hiddenNow() { var on = {}; L.steps().forEach(function (op) { if (op.t === "hide") { if (op.on === false) delete on[op.el]; else on[op.el] = 1; } if (op.t === "reset") on = {}; }); return Object.keys(on); }

  function tabPage() {
    var c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("tPage"))); c.appendChild(mk("p", null, t("direct"))); body.appendChild(c);
    var el = S.sel ? L.find(S.sel) : null;
    var s = mk("div", "ops-card"); s.appendChild(mk("h3", null, t("chosen")));
    if (!el) { body.appendChild(s); s.remove(); paintHidden(); return; }
    s.appendChild(mk("div", "ops-kind", kindOf(el)));
    var q = mk("div", "ops-quote", snip(el.textContent || el.getAttribute("alt") || "", 420)); s.appendChild(q);
    var up = el.parentElement ? el.parentElement.closest("[data-op]") : null;
    var r0 = mk("div", "ops-row"); if (up && onSurface(up)) r0.appendChild(key(t("around"), function () { S.sel = up.getAttribute("data-op"); placeSel(); paintBody(); })); s.appendChild(r0);
    if (!wordsOnly(el) && !/^(img)$/i.test(el.tagName)) s.appendChild(mk("p", "hint", t("container")));
    if (el.tagName === "A") { var lk = text(el.getAttribute("href") || "", function () {}, false, "url"); s.appendChild(field(t("link"), lk));
      s.appendChild(key(t("linkSet"), function () { var v = lk.value.trim(); if (!/^\s*(javascript|vbscript|data):/i.test(v)) push({ t: "attr", el: S.sel, name: "href", value: v }); })); }
    if (el.tagName === "IMG") { var fi = mk("input"); fi.type = "file"; fi.accept = "image/*"; s.appendChild(field(t("pic"), fi));
      fi.addEventListener("change", function () { var f = fi.files && fi.files[0]; if (f) readFile(f).then(function (u) { push({ t: "attr", el: S.sel, name: "src", value: u }); }); });
      var al = text(el.getAttribute("alt") || "", function () {}); s.appendChild(field(t("alt"), al)); s.appendChild(key(t("altSet"), function () { push({ t: "attr", el: S.sel, name: "alt", value: al.value }); })); }
    var r1 = mk("div", "ops-row"), isHid = hiddenNow().indexOf(S.sel) >= 0;
    r1.appendChild(key(isHid ? t("show") : t("hide"), function () { push(isHid ? { t: "hide", el: S.sel, on: false } : { t: "hide", el: S.sel }); paintBody(); }));
    var pv = sibling(el, -1), nx = sibling(el, 1);
    if (pv) r1.appendChild(key(t("up"), function () { push({ t: "move", el: S.sel, ref: pv.getAttribute("data-op"), pos: "before" }); paintBody(); }));
    if (nx) r1.appendChild(key(t("down"), function () { push({ t: "move", el: S.sel, ref: nx.getAttribute("data-op"), pos: "after" }); paintBody(); }));
    r1.appendChild(key(t("delPart"), function () { S.ask = { kind: "delP" }; paintBody(); })); s.appendChild(r1);
    if (S.ask && S.ask.kind === "delP") { var a = mk("div", "ops-ask"); a.appendChild(mk("p", null, t(flex() ? "delAsk" : "delAskStrict"))); var r2 = mk("div", "ops-row");
      r2.appendChild(key(t("yesDel"), function () { var id = S.sel; S.ask = null; S.sel = ""; push({ t: "del", el: id }); paintBody(); }, "pri")); r2.appendChild(key(t("cancel"), function () { S.ask = null; paintBody(); }));
      a.appendChild(r2); s.appendChild(a); }
    /* adding after it */
    s.appendChild(mk("h4", null, t("add"))); var r3 = mk("div", "ops-row");
    function addHtml(html) { var id = newId(); push({ t: "ins", ref: S.sel, pos: "after", html: html.replace(/^<(\w+)/, '<$1 data-op="' + id + '"') }); S.sel = id; placeSel(); paintBody(); }
    r3.appendChild(key(t("aPara"), function () { addHtml("<p>" + esc(t("newPara")) + "</p>"); }));
    r3.appendChild(key(t("aHead"), function () { addHtml("<h3>" + esc(t("newHead")) + "</h3>"); }));
    r3.appendChild(key(t("aQuote"), function () { addHtml("<blockquote><p>" + esc(t("newQuote")) + "</p></blockquote>"); }));
    r3.appendChild(key(t("aRule"), function () { addHtml('<hr class="op-rule">'); }));
    r3.appendChild(key(t("aPic"), function () { S.ask = { kind: "pic" }; paintBody(); }));
    if (/^(P|LI|H1|H2|H3|H4|BLOCKQUOTE)$/.test(el.tagName)) r3.appendChild(key(t("aNote"), function () { S.ask = { kind: "note" }; paintBody(); }));
    s.appendChild(r3);
    if (S.ask && S.ask.kind === "note") { var nb = mk("div", "ops-ask"), nt = text("", function () {}, true); nb.appendChild(field(t("noteText"), nt)); var r4 = mk("div", "ops-row");
      r4.appendChild(key(t("noteAdd"), function () { var v = nt.value.trim(); if (!v) return; S.ask = null; push({ t: "ins", ref: S.sel, pos: "end", html: '<span class="op-fn" data-op="' + newId() + '" data-note="' + esc(v) + '"></span>' }); paintBody(); }, "pri"));
      r4.appendChild(key(t("cancel"), function () { S.ask = null; paintBody(); })); nb.appendChild(r4); s.appendChild(nb); }
    if (S.ask && S.ask.kind === "pic") { var pb = mk("div", "ops-ask"), dI = mk("input"), nI = mk("input"); dI.type = nI.type = "file"; dI.accept = nI.accept = "image/*";
      var cap = text("", function () {}); pb.appendChild(field(t("picDay"), dI)); pb.appendChild(field(t("picNight"), nI)); pb.appendChild(field(t("picCap"), cap)); var r5 = mk("div", "ops-row");
      r5.appendChild(key(t("picAdd"), function () { var fd = dI.files && dI.files[0], fn = nI.files && nI.files[0]; if (!fd) return;
        Promise.all([readFile(fd), fn ? readFile(fn) : Promise.resolve("")]).then(function (u) { var c2 = cap.value.trim();
          var html = '<figure class="op-fig"><img src="' + esc(u[0]) + '" alt="' + esc(c2) + '"' + (u[1] ? ' class="op-day"' : "") + ">" + (u[1] ? '<img class="op-night" src="' + esc(u[1]) + '" alt="' + esc(c2) + '">' : "") + (c2 ? "<figcaption>" + esc(c2) + "</figcaption>" : "") + "</figure>";
          S.ask = null; addHtml(html); }); }, "pri"));
      r5.appendChild(key(t("cancel"), function () { S.ask = null; paintBody(); })); pb.appendChild(r5); s.appendChild(pb); }
    body.appendChild(s); paintHidden();
  }
  function paintHidden() { var hs = hiddenNow(), c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("hidden")));
    if (!hs.length) c.appendChild(mk("p", "hint", t("hiddenNone")));
    else { var ul = mk("ul", "ops-list"); hs.forEach(function (id) { var li = mk("li"), el = L.find(id), w = mk("div", "what");
      w.appendChild(mk("b", null, el ? kindOf(el) : t("kPart"))); w.appendChild(mk("small", null, el ? snip(el.textContent, 90) : t("notFound"))); li.appendChild(w);
      li.appendChild(key(t("show"), function () { push({ t: "hide", el: id, on: false }); paintBody(); })); ul.appendChild(li); }); c.appendChild(ul); }
    body.appendChild(c); }

  /* ---------------------------------------------------------------- rewriting on the page itself */
  function caretAt(el, x, y) {
    var r = null; try { if (D.caretRangeFromPoint) r = D.caretRangeFromPoint(x, y); else if (D.caretPositionFromPoint) { var cp = D.caretPositionFromPoint(x, y); if (cp) { r = D.createRange(); r.setStart(cp.offsetNode, cp.offset); } } } catch (e) {}
    if (!r || !el.contains(r.startContainer)) { r = D.createRange(); r.selectNodeContents(el); r.collapse(false); }
    try { var sl = WIN.getSelection(); sl.removeAllRanges(); sl.addRange(r); } catch (e) {}
  }
  function startInline(el, x, y) {
    endInline(true); if (!el) return; var id = el.getAttribute("data-op");
    S.edit = { id: id, before: el.innerHTML }; el.setAttribute("contenteditable", "true"); el.setAttribute("spellcheck", "true");
    try { el.focus({ preventScroll: true }); } catch (e) {}
    if (x != null) caretAt(el, x, y); else caretAt(el, -1, -1);
    inl.innerHTML = "";
    var bB = key("", function () { D.execCommand("bold"); }); bB.innerHTML = "<b>B</b>"; bB.title = "Bold";
    var bI = key("", function () { D.execCommand("italic"); }); bI.innerHTML = "<i>I</i>"; bI.title = "Italic";
    [bB, bI].forEach(function (b) { b.addEventListener("mousedown", function (e) { e.preventDefault(); }); inl.appendChild(b); });
    var dn = key(t("done"), function () { endInline(true); }, "pri"), cn = key(t("cancel"), function () { endInline(false); });
    [dn, cn].forEach(function (b) { b.addEventListener("mousedown", function (e) { e.preventDefault(); }); inl.appendChild(b); });
    inl.style.display = "flex"; placeInline();
    var single = /^(H1|H2|H3|H4|H5|H6|A|BUTTON|SPAN|B|STRONG|EM|I|LABEL|SMALL)$/.test(el.tagName);
    S.edit.kd = function (e) {
      if (e.key === "Enter" && (e.metaKey || e.ctrlKey || single)) { e.preventDefault(); endInline(true); return; }
      if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); D.execCommand("insertLineBreak"); }
    };
    S.edit.ps = function (e) { try { var tx = (e.clipboardData || WIN.clipboardData).getData("text/plain"); e.preventDefault(); D.execCommand("insertText", false, tx); } catch (x) {} };
    S.edit.bl = function () { setTimeout(function () { if (!S.edit || S.edit.id !== id) return; var a = D.activeElement; if (a && (inl.contains(a) || a === L.find(id))) return; endInline(true); }, 0); };
    el.addEventListener("keydown", S.edit.kd); el.addEventListener("paste", S.edit.ps); el.addEventListener("blur", S.edit.bl);
  }
  function placeInline() { var el = S.edit && L.find(S.edit.id); if (!el) { inl.style.display = "none"; return; } var r = el.getBoundingClientRect();
    inl.style.left = Math.max(8, Math.min(r.left, WIN.innerWidth - inl.offsetWidth - 8)) + "px"; inl.style.top = Math.max(70, r.top - inl.offsetHeight - 12) + "px"; }
  function endInline(keep) {
    if (!S.edit) return; var ed = S.edit, el = L.find(ed.id); S.edit = null; inl.style.display = "none";
    if (!el) return; el.removeAttribute("contenteditable"); el.removeAttribute("spellcheck");
    if (ed.kd) el.removeEventListener("keydown", ed.kd); if (ed.ps) el.removeEventListener("paste", ed.ps); if (ed.bl) el.removeEventListener("blur", ed.bl);
    var html = el.innerHTML;
    if (keep && html !== ed.before) push({ t: "html", el: ed.id, html: html, lang: hallLang() }); else if (!keep) { el.innerHTML = ed.before; }
  }

  /* ---------------------------------------------------------------- rooms: the apps, their editions, and every word */
  var FIELDS = [["name", "fName"], ["line", "fLine"], ["about", "fAbout", true], ["tries", "fTries", true], ["runs", "fRuns"]];
  function langSwitch(onPick) { var w = mk("div", "ops-lang"); w.appendChild(mk("span", "hint", t("writing") + ":"));
    hallLangs().map(function (l) { return [l, langName(l)]; }).forEach(function (x) { var b = key(x[1], function () { S.wlang = x[0]; onPick(); }); b.setAttribute("aria-pressed", S.wlang === x[0] ? "true" : "false"); b.setAttribute("lang", x[0]); w.appendChild(b); }); return w; }
  function tabRooms() {
    var APPS = g("APPS") || [], HID = g("HIDDEN_APPS") || {}, ORD = g("SEAL_ORDER"), EOF = g("EDITION_OF") || {}, EOO = g("EDITION_ONLY") || {};
    body.appendChild(langSwitch(paintBody));
    var c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("shows"))); c.appendChild(mk("p", "hint", t("showsHint")));
    var order = (Array.isArray(ORD) && ORD.length ? ORD.slice() : []).filter(function (k) { return APPS.some(function (a) { return a.k === k; }); });
    APPS.forEach(function (a) { if (order.indexOf(a.k) < 0) order.push(a.k); });
    function setSeals(ord, hid) { push({ t: "seals", order: ord, hide: Object.keys(hid) }); paintBody(); }
    order.forEach(function (k, i) { var a = APPS.filter(function (x) { return x.k === k; })[0]; if (!a) return; var row = mk("div", "ops-app"), cb = mk("input"); cb.type = "checkbox"; cb.checked = !HID[k];
      var lab = mk("label", "ops-check"); lab.appendChild(cb); lab.appendChild(mk("span", "nm", (a.name && (a.name[S.wlang] || a.name.en)) || k)); row.appendChild(lab);
      cb.addEventListener("change", function () { var h = {}; Object.keys(HID).forEach(function (x) { h[x] = 1; }); if (cb.checked) delete h[k]; else h[k] = 1; setSeals(order, h); });
      if (i > 0) row.appendChild(key(t("up"), function () { var o = order.slice(); o.splice(i, 1); o.splice(i - 1, 0, k); setSeals(o, HID); }));
      if (i < order.length - 1) row.appendChild(key(t("down"), function () { var o = order.slice(); o.splice(i, 1); o.splice(i + 1, 0, k); setSeals(o, HID); }));
      c.appendChild(row); });
    body.appendChild(c);
    var inRoom = D.documentElement.classList.contains("in-room") ? (location.hash || "").replace(/^#/, "") : "";
    APPS.slice().sort(function (x, y) { return (y.slug === inRoom) - (x.slug === inRoom); }).forEach(function (a) {
      var nm = (a.name && (a.name[S.wlang] || a.name.en)) || a.k;
      var d = mk("details"); d.appendChild(mk("summary", null, t("roomOf", { app: nm }))); var inn = mk("div", "in"); d.appendChild(inn);
      if (a.slug === inRoom) d.open = true; inn.appendChild(mk("p", "hint", t("leave")));
      FIELDS.forEach(function (f) { var v = a[f[0]]; if (!v) return; var cur = v[S.wlang] != null ? v[S.wlang] : v.en; if (Array.isArray(cur)) cur = cur.join("\n");
        inn.appendChild(field(t(f[1]), text(cur, function (val) { push({ t: "app", k: a.k, field: f[0], lang: S.wlang, value: f[0] === "tries" ? val.split(/\n+/).filter(Boolean) : val }); }, !!f[2]))); });
      if (a.date != null) inn.appendChild(field(t("fDate"), text(a.date, function (val) { push({ t: "app", k: a.k, field: "date", value: val }); })));
      inn.appendChild(field(t("fScreen"), select([["computer", t("scComputer")], ["tablet", t("scTablet")], ["phone", t("scPhone")]], a.screen || "computer", function (v) { push({ t: "app", k: a.k, field: "screen", value: v }); })));
      var vs = a.variants || [];
      if (vs.length > 1) {
        var eo = EOF[a.k] | 0, only = !!EOO[a.k];
        inn.appendChild(field(t("fEdition"), select(vs.map(function (v, i) { return [i, (v.label && (v.label[S.wlang] || v.label.en)) || ("#" + (i + 1))]; }), eo, function (v) { push({ t: "edition", k: a.k, i: +v, only: only }); })));
        var ol = mk("label", "ops-check"), oc = mk("input"); oc.type = "checkbox"; oc.checked = only; ol.appendChild(oc); ol.appendChild(mk("span", null, t("fOnly"))); inn.appendChild(ol);
        oc.addEventListener("change", function () { push({ t: "edition", k: a.k, i: EOF[a.k] | 0, only: oc.checked }); });
      }
      vs.forEach(function (v, i) { if (!v.label) return; inn.appendChild(field(t("fEdName", { n: i + 1 }), text(v.label[S.wlang] != null ? v.label[S.wlang] : v.label.en, function (val) { push({ t: "app", k: a.k, field: "label", i: i, lang: S.wlang, value: val }); }))); });
      body.appendChild(d);
    });
    /* every word the rooms and the bar say, searched */
    var Wd = g("W"); if (!Wd || !Wd.en) return;
    var rw = mk("div", "ops-card"); rw.appendChild(mk("h3", null, t("roomWords"))); rw.appendChild(mk("p", "hint", t("leave")));
    [["tour", "wTour"], ["alone", "wAlone"], ["tryH", "wTry"], ["runs", "wRuns"], ["thisDemo", "wShown"]].forEach(function (x) { if (typeof Wd.en[x[0]] !== "string") return;
      var cur = (Wd[S.wlang] && typeof Wd[S.wlang][x[0]] === "string") ? Wd[S.wlang][x[0]] : Wd.en[x[0]];
      rw.appendChild(field(t(x[1]), text(cur, function (val) { push({ t: "word", key: x[0], lang: S.wlang, value: val }); }))); });
    body.appendChild(rw);
    var wc = mk("div", "ops-card"); wc.appendChild(mk("h3", null, t("allWords"))); wc.appendChild(mk("p", "hint", t("wordsHint")));
    var sq = mk("input", "ops-search"); sq.type = "text"; sq.placeholder = t("search"); sq.value = S.wq; wc.appendChild(sq); var list = mk("div"); wc.appendChild(list);
    function paintWords() { list.innerHTML = ""; var q = S.wq.toLowerCase(), keys = Object.keys(Wd.en).filter(function (k) { var e = Wd.en[k], f = Wd.fr && Wd.fr[k];
        if (typeof e !== "string") return false; return !q || k.toLowerCase().indexOf(q) >= 0 || e.toLowerCase().indexOf(q) >= 0 || (typeof f === "string" && f.toLowerCase().indexOf(q) >= 0); });
      keys.slice(0, 30).forEach(function (k) { var w = mk("div", "ops-word"); w.appendChild(mk("code", null, k)); var cur = (Wd[S.wlang] && typeof Wd[S.wlang][k] === "string") ? Wd[S.wlang][k] : Wd.en[k];
        w.appendChild(text(cur, function (val) { push({ t: "word", key: k, lang: S.wlang, value: val }); }, cur.length > 70)); list.appendChild(w); });
      if (keys.length > 30) list.appendChild(mk("p", "hint", t("more", { n: keys.length - 30 }))); }
    sq.addEventListener("input", function () { S.wq = sq.value; paintWords(); }); paintWords(); body.appendChild(wc);
  }

  /* ---------------------------------------------------------------- look */
  var BUILT = (function () { var o = { day: {}, night: {} }; function hex(v) { var m = /#[0-9a-f]{6}\b|#[0-9a-f]{3}\b/i.exec(String(v || "")); return m ? m[0] : ""; }
    try { [].forEach.call(D.styleSheets, function (sh) { var rs; try { rs = sh.cssRules; } catch (e) { return; } [].forEach.call(rs || [], function (r) { if (!r.style || !r.selectorText) return;
      var which = /^:root$/.test(r.selectorText.trim()) ? "day" : /data-theme="night"/.test(r.selectorText) && /^:root/.test(r.selectorText.trim()) ? "night" : "";
      if (!which) return; [["accent", "--accent"], ["keys", "--pri-face"], ["gold", "--gold"], ["paper", "--paper"]].forEach(function (p) { var v = hex(r.style.getPropertyValue(p[1])); if (v && !o[which][p[0]]) o[which][p[0]] = v; }); }); }); } catch (e) {}
    var d0 = { accent: "#6a3fb5", keys: "#6a45b8", gold: "#a8823a", paper: "#f8f5ef" }, n0 = { accent: "#c7abf4", keys: "#7a56c8", gold: "#dcbb70", paper: "#12101a" };
    Object.keys(d0).forEach(function (k) { o.day[k] = o.day[k] || d0[k]; o.night[k] = o.night[k] || n0[k]; }); return o; })();
  function full6(c) { return /^#[0-9a-f]{3}$/i.test(c) ? "#" + c[1] + c[1] + c[2] + c[2] + c[3] + c[3] : c; }
  function tabLook() {
    var LK = L.look() || {}, c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("colours")));
    [["accent", "cAccent"], ["keys", "cKeys"], ["gold", "cGold"], ["paper", "cPaper"]].forEach(function (p) {
      var cur = LK[p[0]] && typeof LK[p[0]] === "object" ? LK[p[0]] : { day: LK[p[0]] || BUILT.day[p[0]], night: LK[p[0]] || BUILT.night[p[0]] };
      var dI = mk("input"), nI = mk("input"); dI.type = nI.type = "color"; dI.value = full6(cur.day || BUILT.day[p[0]]); nI.value = full6(cur.night || BUILT.night[p[0]]);
      function keep() { push({ t: "look", key: p[0], value: { day: dI.value, night: nI.value } }); } dI.addEventListener("change", keep); nI.addEventListener("change", keep);
      var pair = mk("div", "ops-pair"); pair.appendChild(field(t("day"), dI)); pair.appendChild(field(t("night"), nI)); c.appendChild(mk("h4", null, t(p[1]))); c.appendChild(pair); });
    body.appendChild(c);
    var FONTS = [["", t("asBuilt")], ["Cormorant", "Cormorant"], ["Cinzel", "Cinzel"], ["Gelasio", "Gelasio"], ["Georgia", "Georgia"], ["Palatino", "Palatino"], ["Baskerville", "Baskerville"], ["Plain", "Plain"]];
    var ty = mk("div", "ops-card"); ty.appendChild(mk("h3", null, t("type")));
    [["headFont", "fHead"], ["textFont", "fText"], ["capsFont", "fCaps"]].forEach(function (p) { ty.appendChild(field(t(p[1]), select(FONTS, LK[p[0]] || "", function (v) { push({ t: "look", key: p[0], value: v || null }); }))); });
    ty.appendChild(field(t("depth"), select([["", t("asBuilt")], ["quiet", t("quiet")], ["deep", t("deep")]], LK.depth || "", function (v) { push({ t: "look", key: "depth", value: v || null }); })));
    ty.appendChild(field(t("size"), select([["", t("asBuilt")], ["0.9", "90 %"], ["1.1", "110 %"], ["1.2", "120 %"], ["1.3", "130 %"]], LK.size ? String(LK.size) : "", function (v) { push({ t: "look", key: "size", value: v ? +v : null }); })));
    ty.appendChild(field(t("space"), select([["", t("asBuilt")], ["compact", t("compact")], ["airy", t("airy")]], LK.space || "", function (v) { push({ t: "look", key: "space", value: v || null }); })));
    ty.appendChild(field(t("round"), select([["", t("asBuilt")], ["sharper", t("sharper")], ["rounder", t("rounder")]], LK.round || "", function (v) { push({ t: "look", key: "round", value: v || null }); })));
    ty.appendChild(mk("div", "ops-row")).appendChild(key(t("lookReset"), function () { push({ t: "look", key: "*" }); paintBody(); }));
    body.appendChild(ty);
    var m = mk("div", "ops-card"); m.appendChild(mk("h3", null, t("meta"))); var MET = g("META") || {};
    m.appendChild(field(t("mTitle"), text(MET.title || D.title.replace(/^.* \u00b7 /, ""), function (v) { push({ t: "meta", key: "title", value: v }); })));
    var md = D.querySelector('meta[name="description"]'); m.appendChild(field(t("mDesc"), text(MET.description || (md ? md.getAttribute("content") : ""), function (v) { push({ t: "meta", key: "description", value: v }); }, true)));
    var ll = $("oplLine"); m.appendChild(field(t("mLoad"), text(MET.loading || (ll ? ll.textContent : ""), function (v) { push({ t: "meta", key: "loading", value: v }); })));
    body.appendChild(m);
  }

  /* ---------------------------------------------------------------- the change log */
  function plain(h) { try { return new DOMParser().parseFromString(String(h || ""), "text/html").body.textContent.replace(/\s+/g, " ").trim(); } catch (e) { return String(h || "").replace(/<[^>]+>/g, " "); } }
  function said(op) { var el = op.el ? L.find(op.el) : null, what = el ? snip(el.textContent, 70) : "";
    switch (op.t) {
      case "html": return [t("sHtml"), snip(plain(op.html), 80)];
      case "attr": return [t("sAttr"), op.name + (what ? " \u00b7 " + what : "")];
      case "del": return [t("sDel"), what]; case "move": return [t("sMove"), what];
      case "ins": return [t("sIns"), snip(plain(op.html), 80) || (/op-fig/.test(op.html) ? t("kPic") : /op-fn/.test(op.html) ? t("aNote") : t("kPart"))];
      case "look": return [t("sLook"), op.key === "*" ? t("lookReset") : op.key];
      case "app": return [t("sApp"), op.k + " \u00b7 " + op.field + (op.lang ? " (" + op.lang + ")" : "")];
      case "word": return [t("sWord"), op.key + " (" + op.lang + ")"];
      case "hide": return [op.on === false ? t("sShow") : t("sHide"), what];
      case "seals": return [t("sSeals"), (op.order || []).join(", ")]; case "edition": return [t("sEd"), op.k + " \u00b7 " + ((op.i | 0) + 1)];
      case "meta": return [t("sMeta"), op.key]; case "reset": return [t("sReset"), ""];
    } return [op.t, ""]; }
  function tabLog() {
    var all = L.version() ? L.local() : L.baked().concat(L.local()), mine = {}; L.local().forEach(function (o) { mine[o.id] = 1; });
    var c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("tLog")));
    var r = mk("div", "ops-row"); if (L.local().length) r.appendChild(key(t("undoLast"), function () { if (flex()) change(function () { L.pop(); }, t("hUndoLast")); else { L.pop(); after(); } paintBody(); }));
    r.appendChild(key(t("again"), function () { S.ask = { kind: "again" }; paintBody(); })); c.appendChild(r);
    if (S.ask && S.ask.kind === "again") { var a = mk("div", "ops-ask"); a.appendChild(mk("p", null, t("againAsk"))); var r2 = mk("div", "ops-row");
      r2.appendChild(key(t("yesAgain"), function () { S.ask = null; push({ t: "reset" }); paintBody(); }, "pri")); r2.appendChild(key(t("cancel"), function () { S.ask = null; paintBody(); })); a.appendChild(r2); c.appendChild(a); }
    if (!all.length) c.appendChild(mk("p", "hint", t("logNone")));
    var ul = mk("ul", "ops-list");
    all.slice().reverse().forEach(function (op) { var li = mk("li"), w = mk("div", "what"), s = said(op); w.appendChild(mk("b", null, s[0])); if (s[1]) w.appendChild(D.createTextNode(" \u00b7 " + s[1]));
      var when = op.when ? new Date(op.when) : null, sm = mk("small", null, (when && !isNaN(when) ? when.toLocaleString(lang() === "fr" ? "fr-FR" : "en-GB", { dateStyle: "medium", timeStyle: "short" }) : "") + (mine[op.id] ? "" : " \u00b7 " + t("published")));
      if (L.found(op.id) === false && op.t !== "reset") { var g2 = mk("span", "gone", " \u00b7 " + t("notFound")); sm.appendChild(g2); } w.appendChild(sm); li.appendChild(w);
      if (mine[op.id]) li.appendChild(key(t("undo"), function () { if (flex()) change(function () { L.remove(op.id); }, t("hRemove") + " \u00b7 " + sayOp(op)); else { L.remove(op.id); after(); } paintBody(); })); ul.appendChild(li); });
    c.appendChild(ul); body.appendChild(c);
  }

  /* ---------------------------------------------------------------- history: every point of this version, every version, the deleted ones */
  function tabHist() {
    var v = L.version(); firstPoint(v);
    var c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("histOf", { v: vName(v) }))); c.appendChild(mk("p", "hint", t("histHint")));
    var h = hist(v); if (!h.length) c.appendChild(mk("p", "hint", t("histNone")));
    var ul = mk("ul", "ops-list"); h.slice().reverse().forEach(function (p, i) { var li = mk("li"), w = mk("div", "what"); w.appendChild(mk("b", null, p.what || t("hOpened")));
      w.appendChild(mk("small", null, stamp(p.at) + " \u00b7 " + (p.ids.length === 1 ? t("step1") : t("steps", { n: p.ids.length })))); li.appendChild(w);
      if (i > 0) { li.appendChild(key(t("restore"), function () { restorePoint(p, false); })); li.appendChild(key(t("restoreCopy"), function () { restorePoint(p, true); })); } ul.appendChild(li); });
    c.appendChild(ul); body.appendChild(c);
    var c2 = mk("div", "ops-card"); c2.appendChild(mk("h3", null, t("versAll"))); var ul2 = mk("ul", "ops-list");
    [{ id: "", name: t("main") }].concat(versions()).forEach(function (x) { var li = mk("li"), w = mk("div", "what"); w.appendChild(mk("b", null, x.name)); w.appendChild(mk("small", null, (listNow(x.id).length === 1 ? t("step1") : t("steps", { n: listNow(x.id).length })))); li.appendChild(w);
      if (x.id !== v) { li.appendChild(key(t("open"), function () { endInline(false); L.use(x.id); paint(); })); li.appendChild(key(t("cmpWith"), function () { S.cmp = { a: v, b: x.id }; cmpBar(); paintBody(); })); }
      ul2.appendChild(li); });
    c2.appendChild(ul2);
    if (S.cmp) { var A = L.stepsOf(S.cmp.a), B = L.stepsOf(S.cmp.b), ia = {}, ib = {}; A.forEach(function (o) { ia[o.id] = 1; }); B.forEach(function (o) { ib[o.id] = 1; });
      var oa = A.filter(function (o) { return !ib[o.id]; }), ob = B.filter(function (o) { return !ia[o.id]; });
      var cc = mk("div", "ops-ask"); cc.appendChild(mk("b", null, t("cmpTitle", { a: vName(S.cmp.a), b: vName(S.cmp.b) })));
      if (!oa.length && !ob.length) cc.appendChild(mk("p", "hint", t("cmpSame")));
      [[S.cmp.a, oa], [S.cmp.b, ob]].forEach(function (g) { if (!g[1].length) return; cc.appendChild(mk("p", "hint", t("cmpOnly", { v: vName(g[0]) }))); var u = mk("ul", "ops-list");
        g[1].forEach(function (o) { var li = mk("li"); li.appendChild(mk("div", "what", sayOp(o))); u.appendChild(li); }); cc.appendChild(u); });
      c2.appendChild(cc); }
    body.appendChild(c2);
    var c3 = mk("div", "ops-card"); c3.appendChild(mk("h3", null, t("trash"))); var tr = trash(); if (!tr.length) c3.appendChild(mk("p", "hint", t("trashNone")));
    var ul3 = mk("ul", "ops-list"); tr.slice().reverse().forEach(function (x) { var li = mk("li"), w = mk("div", "what"); w.appendChild(mk("b", null, x.name)); w.appendChild(mk("small", null, t("gone", { d: stamp(x.gone) }))); li.appendChild(w);
      li.appendChild(key(t("bringBack"), function () { bringBack(x.id); }, "pri"));
      li.appendChild(key(t("forGood"), function () { if (S.ask && S.ask.kind === "forGood" && S.ask.id === x.id) { S.ask = null; forGood(x.id); } else { S.ask = { kind: "forGood", id: x.id }; paintBody(); } }));
      if (S.ask && S.ask.kind === "forGood" && S.ask.id === x.id) li.appendChild(mk("p", "hint", t("forGoodAsk", { v: x.name })));
      ul3.appendChild(li); });
    c3.appendChild(ul3); body.appendChild(c3);
  }

  /* ---------------------------------------------------------------- publish */
  function pack(all) { var o = { kind: "the-offline-project-author", made: new Date().toISOString() };
    if (all) { o.versions = [{ id: "", name: t("main"), steps: L.stepsOf("").filter(function (s) { return L.baked().indexOf(s) < 0; }) }].concat(versions().map(function (v) { return { id: v.id, name: v.name, steps: L.stepsOf(v.id) }; })); }
    else { var cur = L.version(); o.version = { id: cur, name: vName(cur) }; o.steps = L.local().slice(); }
    return JSON.stringify(o, null, 1); }
  function fileName(s) { return "The Offline Project - " + String(s).replace(/[^\w \-().,']/g, "").trim() + ".json"; }
  function bringIn(data, here, msg) {
    var o; try { o = JSON.parse(data); } catch (e) { o = null; }
    var ok = o && o.kind === "the-offline-project-author" && (Array.isArray(o.steps) || Array.isArray(o.versions));
    if (!ok) { tell(msg, t("impBad")); return; }
    function clean(l) { return (l || []).filter(function (s) { return s && typeof s.t === "string"; }); }
    if (o.versions && here) { var cur = L.version(), mine = o.versions.filter(function (v) { return v && (v.id || "") === cur; })[0] || o.versions[0]; if (flex()) change(function () { L.replaceLocal(clean(mine && mine.steps)); }, t("hImport")); else L.replaceLocal(clean(mine && mine.steps)); }
    else if (o.versions) { o.versions.forEach(function (v) { if (!v) return;
        var id = "v" + Date.now().toString(36) + Math.random().toString(36).slice(2, 4), vs = versions(); vs.push({ id: id, name: (v.name || t("newV")), made: new Date().toISOString() }); setVersions(vs); L.setList(id, clean(v.steps)); }); }
    else if (here) { if (flex()) change(function () { L.replaceLocal(clean(o.steps)); }, t("hImport")); else L.replaceLocal(clean(o.steps)); }
    else { makeVersion((o.version && o.version.name) || t("newV"), "built"); L.replaceLocal(clean(o.steps)); }
    tell(msg, t("impDone")); paint();
  }
  function tabPub() {
    var c = mk("div", "ops-card"); c.appendChild(mk("h3", null, t("pubTitle"))); c.appendChild(mk("p", "hint", t("pubHint"))); var msg = mk("p", "hint"); msg.setAttribute("aria-live", "polite");
    var r = mk("div", "ops-row"), cur = L.version();
    r.appendChild(key(t("exp1"), function () { saveFile(fileName(vName(cur)), "application/json", pack(false)).then(function (ok) { tell(msg, ok ? t("saved") : t("notSaved")); }); }, "pri"));
    r.appendChild(key(t("expAll"), function () { saveFile(fileName("every version"), "application/json", pack(true)).then(function (ok) { tell(msg, ok ? t("saved") : t("notSaved")); }); }));
    r.appendChild(key(t("copy"), function () { copyText(pack(false)).then(function (ok) { tell(msg, ok ? t("copied") : t("notSaved")); }); }));
    c.appendChild(r); c.appendChild(msg); body.appendChild(c);
    var i = mk("div", "ops-card"); i.appendChild(mk("h3", null, t("imp"))); var fi = mk("input"); fi.type = "file"; fi.accept = ".json,application/json"; i.appendChild(fi);
    var imsg = mk("p", "hint"); var r2 = mk("div", "ops-row");
    function go(here) { var f = fi.files && fi.files[0]; if (!f) return; readFile(f, true).then(function (s) { bringIn(s, here, imsg); }); }
    r2.appendChild(key(t("impNew"), function () { go(false); })); r2.appendChild(key(t("impHere"), function () { go(true); })); i.appendChild(r2);
    var pa = text("", function () {}, true); i.appendChild(field(t("paste"), pa)); i.appendChild(mk("div", "ops-row")).appendChild(key(t("pasteKeep"), function () { if (pa.value.trim()) bringIn(pa.value, false, imsg); }));
    i.appendChild(imsg); body.appendChild(i);
    var p = mk("div", "ops-card"); p.appendChild(mk("h3", null, t("pageCopy"))); p.appendChild(mk("p", "hint", t("pageCopyHint"))); var pmsg = mk("p", "hint");
    p.appendChild(key(t("pageCopy"), function () { readerCopy().then(function (html) { if (!html) { tell(pmsg, t("notSaved")); return; }
      saveFile("index.html", "text/html", html).then(function (ok) { tell(pmsg, ok ? t("saved") : t("notSaved")); }); }); })); p.appendChild(pmsg); body.appendChild(p);
    if (flex()) { var pv = mk("div", "ops-card"); pv.appendChild(mk("h3", null, t("pubVers"))); pv.appendChild(mk("p", "hint", t("pubVersHint"))); var vmsg = mk("p", "hint"); vmsg.setAttribute("aria-live", "polite");
      var ulv = mk("ul", "ops-list"); [{ id: "", name: t("main") }].concat(versions()).forEach(function (x) { var li = mk("li"), w = mk("div", "what"); w.appendChild(mk("b", null, x.name));
        var nn = listNow(x.id).length; w.appendChild(mk("small", null, nn === 1 ? t("step1") : t("steps", { n: nn }))); li.appendChild(w);
        li.appendChild(key(t("asPage"), function () { readerCopy(x.id).then(function (html) { if (!html) { tell(vmsg, t("notSaved")); return; } saveFile(fileName(x.name).replace(/\.json$/, ".html"), "text/html", html).then(function (ok) { tell(vmsg, ok ? t("saved") : t("notSaved")); }); }); }));
        li.appendChild(key(t("itsChanges"), function () { var o = { kind: "the-offline-project-author", made: new Date().toISOString(), version: { id: x.id, name: x.name }, steps: listNow(x.id) };
          saveFile(fileName(x.name), "application/json", JSON.stringify(o, null, 1)).then(function (ok) { tell(vmsg, ok ? t("saved") : t("notSaved")); }); }));
        ulv.appendChild(li); }); pv.appendChild(ulv); pv.appendChild(vmsg); body.appendChild(pv); }
  }
  /* the page as readers will see it: this version's steps laid into it (the block op-layer the hall reads as it starts), the
     author's switch off and no studio */
  function readerCopy(v) {
    if (v == null) v = L.version();
    var url = location.href.split("#")[0];
    return fetch(url, { cache: "no-store" }).then(function (r) { return r.ok ? r.text() : ""; }).then(function (html) {
      if (!html) return "";
      var steps = L.stepsOf(v), json = JSON.stringify(steps).replace(/</g, "\\u003c");
      html = html.replace(/<style id="ops-css">[\s\S]*?<\/style>\s*/, "").replace(/<script id="ops-js">[\s\S]*?<\/script>\s*/, "");
      html = html.replace('"author": true', '"author": false');
      var blk = '<script type="application/json" id="op-layer">' + json + "<\/script>";
      if (/<script type="application\/json" id="op-layer">[\s\S]*?<\/script>/.test(html)) html = html.replace(/<script type="application\/json" id="op-layer">[\s\S]*?<\/script>/, function () { return blk; });
      else html = html.replace(/<body([^>]*)>/, function (m) { return m + "\n" + blk; });
      return html;
    }).catch(function () { return ""; });
  }

  /* ---------------------------------------------------------------- the language follows the hall's */
  var lastLang = hallLang();  /* (any language of the hall: the studio then writes in it, and speaks English or French) */
  setInterval(function () { if (hallLang() !== lastLang) { lastLang = hallLang(); S.wlang = lastLang; if (akey) akey.querySelector(".word").textContent = t("author"); if (S.open && !S.edit) paint(); } }, 700);
  if (akey) { akey.querySelector(".word").textContent = t("author"); akey.title = t("studio"); }
})();
