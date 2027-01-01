"""whatsnew_919_op.py : What is new for 9.19, in English and the seven languages (1 January 2027).
The Offline Project among her apps on every page (her words, 29 December 2026: "I want the Offline Project app added to all of
Ingenium's pages and not jsut Fabrica ... the Ingenia page, the Memoria page, Lector, Vocatio, Adamas and so forth"), made fresh, in
every language, with its own Author Studio (Strict and Flexible editing, every version and change kept). The translations were made
by Claude; a native reader should check them, Kreyòl above all."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "modules", "r222.js")
L1 = ("The Offline Project now stands among your apps on every page that shows them: in the app library, with its own folder in "
      "Ingenia, its star in Memoria, its tile in Lector and in Adamas, its shield by Day and its own by Night. It is made fresh each time "
      "from the newest demonstrations, so no old copy is ever kept.")
L2 = ("The Offline Project opens in every language of the family, English (UK) and (US), French, Kreyòl, Spanish, Portuguese, Italian, "
      "Dutch and German, and Clavis has its own room in it beside Carpe Diem, The Forge, Ingenium and Inkwell.")
L3 = ("The copy of The Offline Project you open from Ingenium carries its own Author Studio, with two editing rules: Strict, which "
      "changes the open version directly, and Flexible, which keeps every change in a copy with Undo, Redo, History, deleted versions "
      "kept and every version published on its own. The Author key always says Author, on every screen.")
T1 = {"fr": "The Offline Project figure désormais parmi vos apps sur chaque page qui les montre : dans la bibliothèque d’apps, avec son propre dossier dans Ingenia, son étoile dans Memoria, sa tuile dans Lector et dans Adamas, son écu de jour et le sien de nuit. Il est fait à neuf chaque fois à partir des démonstrations les plus récentes, si bien qu’aucune ancienne copie n’est jamais gardée.",
      "ht": "The Offline Project kounye a kanpe pami aplikasyon ou yo sou chak paj ki montre yo: nan bibliyotèk aplikasyon yo, ak pwòp dosye li nan Ingenia, zetwal li nan Memoria, mozayik li nan Lector ak nan Adamas, blazon li lajounen ak pwòp pa li lannwit. Yo fè li tou nèf chak fwa ak demonstrasyon ki pi nouvo yo, kidonk okenn ansyen kopi pa janm rete.",
      "es": "The Offline Project figura ahora entre sus apps en cada página que las muestra: en la biblioteca de apps, con su propia carpeta en Ingenia, su estrella en Memoria, su tarjeta en Lector y en Adamas, su escudo de día y el suyo propio de noche. Se hace de nuevo cada vez a partir de las demostraciones más recientes, de modo que nunca se guarda una copia antigua.",
      "pt": "The Offline Project agora está entre seus apps em cada página que os mostra: na biblioteca de apps, com sua própria pasta no Ingenia, sua estrela no Memoria, seu bloco no Lector e no Adamas, seu escudo de dia e o seu próprio de noite. É feito de novo a cada vez a partir das demonstrações mais recentes, de modo que nenhuma cópia antiga é guardada.",
      "it": "The Offline Project ora sta tra le tue app in ogni pagina che le mostra: nella biblioteca delle app, con la sua cartella in Ingenia, la sua stella in Memoria, la sua tessera in Lector e in Adamas, il suo stemma di giorno e il suo di notte. Viene fatto da capo ogni volta dalle dimostrazioni più recenti, così nessuna vecchia copia viene mai tenuta.",
      "nl": "The Offline Project staat nu tussen uw apps op elke pagina die ze toont: in de appbibliotheek, met een eigen map in Ingenia, een eigen ster in Memoria, een tegel in Lector en in Adamas, een eigen schild overdag en een eigen schild ’s nachts. Het wordt telkens opnieuw gemaakt uit de nieuwste demonstraties, zodat er nooit een oude kopie bewaard blijft.",
      "de": "The Offline Project steht jetzt unter Ihren Apps auf jeder Seite, die sie zeigt: in der App-Bibliothek, mit einem eigenen Ordner in Ingenia, seinem Stern in Memoria, seiner Kachel in Lector und in Adamas, seinem Wappen bei Tag und seinem eigenen bei Nacht. Es wird jedes Mal neu aus den neuesten Demonstrationen gemacht, sodass nie eine alte Kopie aufbewahrt wird."}
T2 = {"fr": "The Offline Project s’ouvre dans chaque langue de la famille, anglais (R.-U.) et (É.-U.), français, kreyòl, espagnol, portugais, italien, néerlandais et allemand, et Clavis y a sa propre salle à côté de Carpe Diem, The Forge, Ingenium et Inkwell.",
      "ht": "The Offline Project louvri nan chak lang fanmi an, angle (Wayòm Ini) ak (Etazini), franse, kreyòl, panyòl, pòtigè, italyen, olandè ak alman, e Clavis gen pwòp sal li ladan l bò kote Carpe Diem, The Forge, Ingenium ak Inkwell.",
      "es": "The Offline Project se abre en cada idioma de la familia, inglés (RU) y (EE. UU.), francés, criollo haitiano, español, portugués, italiano, neerlandés y alemán, y Clavis tiene en él su propia sala junto a Carpe Diem, The Forge, Ingenium e Inkwell.",
      "pt": "The Offline Project abre em cada idioma da família, inglês (RU) e (EUA), francês, crioulo haitiano, espanhol, português, italiano, neerlandês e alemão, e Clavis tem nele sua própria sala ao lado de Carpe Diem, The Forge, Ingenium e Inkwell.",
      "it": "The Offline Project si apre in ogni lingua della famiglia, inglese (RU) e (USA), francese, creolo haitiano, spagnolo, portoghese, italiano, olandese e tedesco, e Clavis vi ha la sua sala accanto a Carpe Diem, The Forge, Ingenium e Inkwell.",
      "nl": "The Offline Project opent in elke taal van de familie, Engels (VK) en (VS), Frans, Haïtiaans Creools, Spaans, Portugees, Italiaans, Nederlands en Duits, en Clavis heeft er een eigen zaal naast Carpe Diem, The Forge, Ingenium en Inkwell.",
      "de": "The Offline Project öffnet sich in jeder Sprache der Familie, Englisch (UK) und (US), Französisch, Haitianisch-Kreolisch, Spanisch, Portugiesisch, Italienisch, Niederländisch und Deutsch, und Clavis hat darin einen eigenen Raum neben Carpe Diem, The Forge, Ingenium und Inkwell."}
T3 = {"fr": "La copie de The Offline Project que vous ouvrez depuis Ingenium porte son propre Atelier d’auteur, avec deux règles de modification : Strictes, qui modifie directement la version ouverte, et Souples, qui garde chaque modification dans une copie, avec Annuler, Rétablir, l’Historique, les versions supprimées gardées et chaque version publiée à part. La touche Auteur dit toujours Auteur, sur chaque écran.",
      "ht": "Kopi The Offline Project ou louvri nan Ingenium an pote pwòp Atelye Otè li, ak de règ pou modifye: Sevè, ki chanje vèsyon ki louvri a dirèkteman, ak Souple, ki kenbe chak chanjman nan yon kopi ak Defèt, Refè, Istwa, vèsyon yo efase yo kenbe, e chak vèsyon pibliye apa. Bouton Otè a toujou di Otè, sou chak ekran.",
      "es": "La copia de The Offline Project que usted abre desde Ingenium lleva su propio Estudio del autor, con dos reglas de edición: Estricta, que cambia directamente la versión abierta, y Flexible, que guarda cada cambio en una copia con Deshacer, Rehacer, Historial, las versiones borradas guardadas y cada versión publicada por separado. La tecla Autor siempre dice Autor, en cada pantalla.",
      "pt": "A cópia de The Offline Project que você abre a partir do Ingenium traz seu próprio Estúdio do autor, com duas regras de edição: Estrita, que muda diretamente a versão aberta, e Flexível, que guarda cada mudança em uma cópia com Desfazer, Refazer, Histórico, as versões apagadas guardadas e cada versão publicada à parte. A tecla Autor sempre diz Autor, em cada tela.",
      "it": "La copia di The Offline Project che apri da Ingenium porta il suo Studio dell’autore, con due regole di modifica: Rigide, che cambiano direttamente la versione aperta, e Flessibili, che tengono ogni modifica in una copia con Annulla, Ripeti, Cronologia, le versioni eliminate tenute e ogni versione pubblicata a sé. Il tasto Autore dice sempre Autore, su ogni schermo.",
      "nl": "De kopie van The Offline Project die u vanuit Ingenium opent, draagt een eigen Auteursstudio, met twee bewerkingsregels: Strikt, dat de geopende versie rechtstreeks wijzigt, en Flexibel, dat elke wijziging in een kopie bewaart met Ongedaan maken, Opnieuw, Geschiedenis, verwijderde versies bewaard en elke versie apart gepubliceerd. De Auteur-toets zegt altijd Auteur, op elk scherm.",
      "de": "Die Kopie von The Offline Project, die Sie aus Ingenium öffnen, trägt ihr eigenes Autorenstudio, mit zwei Bearbeitungsregeln: Streng, das die geöffnete Version direkt ändert, und Flexibel, das jede Änderung in einer Kopie behält, mit Rückgängig, Wiederholen, Verlauf, aufbewahrten gelöschten Versionen und jeder Version einzeln veröffentlicht. Die Autor-Taste sagt immer Autor, auf jedem Bildschirm."}


def js(x): return json.dumps(x, ensure_ascii=False)


s = open(MOD, encoding="utf-8").read()
anchor = "var NEW=[\n"
assert s.count(anchor) == 1, "the start of What is new"
if js(L1) not in s:
    s = s.replace(anchor, anchor + '  ["9.19", %s, "master"],\n  ["9.19", %s, "master"],\n  ["9.19", %s, "master"],\n' % (js(L1), js(L2), js(L3)))
    open(MOD, "w", encoding="utf-8").write(s)
for l in ("fr", "ht", "es", "pt", "it", "nl", "de"):
    p = os.path.join(HERE, l + ".json"); d = json.load(open(p, encoding="utf-8")); x = d["x"]
    x[L1] = T1[l]; x[L2] = T2[l]; x[L3] = T3[l]
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=0))
print("What is new 9.19: the Offline Project on every page, in every language, with its Author Studio")
