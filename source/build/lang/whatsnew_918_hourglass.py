"""whatsnew_918_hourglass.py : What is new for 9.18, Vesta's hourglass, in English and the seven languages (1 January 2027).
Her words: "I approve of the Vesta hourglass previews, please build them all into the app". Vesta's card now holds one of four
instruments (the line that said three now says four), and a line for the hourglass joins it."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.join(HERE, "..", "modules", "r222.js")
s = open(MOD, encoding="utf-8").read()
L3 = [ln for ln in s.splitlines() if "Vesta's card can now hold one of three" in ln]
assert len(L3) == 1, "the Vesta line"
OLD3 = re.match(r'\s*\["9\.18", "(.*)"\],?\s*$', L3[0]).group(1); NEW3 = OLD3.replace("one of three instruments", "one of four instruments", 1)
NUM = {"fr": ("l\u2019un de trois instruments", "l\u2019un de quatre instruments"), "ht": ("youn nan twa enstriman", "youn nan kat enstriman"),
       "es": ("uno de tres instrumentos", "uno de cuatro instrumentos"), "pt": ("um de tr\u00eas instrumentos", "um de quatro instrumentos"),
       "it": ("uno di tre strumenti", "uno di quattro strumenti"), "nl": ("een van drie instrumenten", "een van vier instrumenten"),
       "de": ("eines von drei Instrumenten", "eines von vier Instrumenten")}
L4 = ("Vesta's fourth instrument is a real hourglass: its glass one blown double bulb, its sand rendered through the glass at every moment of "
      "its run, so it falls for about a minute, the falling stream drawn grain by grain; press it to turn it. Its sand is purple, or natural, "
      "chosen in a row of Vesta's customising panel; in gold or in silver, the silver polished and deep.")
T4 = {"fr": "Le quatri\u00e8me instrument de Vesta est un vrai sablier\u00a0: son verre est un seul double bulbe souffl\u00e9, son sable est rendu \u00e0 travers le verre \u00e0 chaque instant de sa course, si bien qu\u2019il coule pendant une minute environ, le filet qui tombe dessin\u00e9 grain par grain\u00a0; appuyez pour le retourner. Son sable est violet, ou naturel, au choix dans une rang\u00e9e du panneau de personnalisation de Vesta\u00a0; en or ou en argent, l\u2019argent poli et profond.",
      "ht": "Katriy\u00e8m enstriman Vesta a se yon vr\u00e8 sabliye: v\u00e8 li se yon s\u00e8l doub boul yo soufle, sab li rann atrav\u00e8 v\u00e8 a nan chak moman pandan l ap koule, konsa li koule pandan apepr\u00e8 yon minit, ti fil\u00e8 ki tonbe a desine grenn pa grenn; peze l pou vire l. Sab li vyol\u00e8t, oswa natir\u00e8l, ou chwazi nan yon ranje nan panno p\u00e8sonalizasyon Vesta a; an l\u00f2 oswa an ajan, ajan an poli e fon.",
      "es": "El cuarto instrumento de Vesta es un reloj de arena real: su cristal es un solo bulbo doble soplado, su arena se ha representado a trav\u00e9s del cristal en cada momento de su ca\u00edda, de modo que corre durante un minuto m\u00e1s o menos, el hilo que cae dibujado grano a grano; p\u00falsalo para darle la vuelta. Su arena es morada, o natural, a elegir en una fila del panel de personalizaci\u00f3n de Vesta; en oro o en plata, la plata pulida y profunda.",
      "pt": "O quarto instrumento de Vesta \u00e9 uma ampulheta real: seu vidro \u00e9 um \u00fanico bulbo duplo soprado, sua areia foi representada atrav\u00e9s do vidro em cada momento da sua queda, de modo que corre por cerca de um minuto, o fio que cai desenhado gr\u00e3o a gr\u00e3o; toque para vir\u00e1-la. Sua areia \u00e9 roxa, ou natural, \u00e0 escolha em uma linha do painel de personaliza\u00e7\u00e3o de Vesta; em ouro ou em prata, a prata polida e profunda.",
      "it": "Il quarto strumento di Vesta \u00e8 una vera clessidra: il suo vetro \u00e8 un unico doppio bulbo soffiato, la sua sabbia \u00e8 resa attraverso il vetro in ogni momento della sua corsa, cos\u00ec che scorre per circa un minuto, il filo che cade disegnato granello per granello; premila per capovolgerla. La sua sabbia \u00e8 viola, o naturale, a scelta in una riga del pannello di personalizzazione di Vesta; in oro o in argento, l\u2019argento lucido e profondo.",
      "nl": "Het vierde instrument van Vesta is een echte zandloper: het glas is \u00e9\u00e9n geblazen dubbele bol, het zand is op elk moment van zijn loop door het glas heen weergegeven, zodat het ongeveer een minuut loopt, het vallende straaltje korrel voor korrel getekend; druk erop om hem om te draaien. Het zand is paars, of natuurlijk, te kiezen in een rij van het aanpassingspaneel van Vesta; in goud of in zilver, het zilver gepolijst en diep.",
      "de": "Vestas viertes Instrument ist eine echte Sanduhr: ihr Glas ist ein einziger geblasener Doppelkolben, ihr Sand ist in jedem Augenblick seines Laufs durch das Glas hindurch gerendert, sodass er etwa eine Minute rinnt, der fallende Strahl Korn f\u00fcr Korn gezeichnet; dr\u00fcck sie, um sie umzudrehen. Ihr Sand ist violett oder nat\u00fcrlich, w\u00e4hlbar in einer Zeile von Vestas Anpassungsfeld; in Gold oder in Silber, das Silber poliert und tief."}
assert '"' not in L4
line3_new = L3[0].replace(OLD3, NEW3, 1); comma = "," if L3[0].rstrip().endswith(",") else ""
s = s.replace(L3[0], line3_new.rstrip().rstrip(",") + ",\n  [\"9.18\", \"" + L4 + "\"]" + comma, 1)
open(MOD, "w", encoding="utf-8").write(s)
for l, (a, b) in NUM.items():
    p = os.path.join(HERE, l + ".json"); d = json.load(open(p, encoding="utf-8")); x = d["x"]
    v = x.pop(OLD3); assert a in v, (l, a); x[NEW3] = v.replace(a, b, 1); x[L4] = T4[l]
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=0))
print("whatsnew_918_hourglass.py: the Vesta line says four; the hourglass line added, in 8 languages")
