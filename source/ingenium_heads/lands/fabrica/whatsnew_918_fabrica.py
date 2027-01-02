"""whatsnew_918_fabrica.py : What is new for 9.18, Fabrica's loom, hand press and tower of floors, in English and the seven languages
(1 January 2027). The owner's words: "I approve of all the previews for Fabrica's 3D instruments, I want you to build the loom, the hand
press, and the tower of floors into the app in addition to the Fabrica tree." The line joins the top of the list in modules/r222.js,
its translations the "x" of each language file. Run once; a second run changes nothing.
    python3 whatsnew_918_fabrica.py   (from anywhere)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "..", "build")
MOD = os.path.join(B, "modules", "r222.js")
EN = ("Fabrica's card can now hold one of four instruments, chosen in its customising panel: the tree of your versions, as before; the loom, "
      "whose shuttle runs across the warp when pressed and lights the newest row; the hand press, whose bar is pulled when pressed, bringing "
      "the platen down over a sheet printed with Ingenium's star; or the tower of floors, whose crane lets the newest floor down and draws it "
      "up again. Each lifts and leans under the pointer, in gold or in silver as every instrument is, and the card's hint speaks of the one chosen.")
T = {
 "fr": "La carte de Fabrica peut d\u00e9sormais porter l\u2019un de quatre instruments, choisi dans son panneau de personnalisation\u00a0: l\u2019arbre de vos versions, comme avant\u00a0; le m\u00e9tier \u00e0 tisser, dont la navette traverse la cha\u00eene quand on appuie et allume le rang le plus r\u00e9cent\u00a0; la presse \u00e0 bras, dont le barreau est tir\u00e9 quand on appuie, ce qui abaisse la platine sur une feuille imprim\u00e9e de l\u2019\u00e9toile d\u2019Ingenium\u00a0; ou la tour des \u00e9tages, dont la grue descend le nouvel \u00e9tage puis le remonte. Chacun se soul\u00e8ve et s\u2019incline sous le pointeur, en or ou en argent comme tous les instruments, et l\u2019indication de la carte parle de celui qui est choisi.",
 "ht": "Kat Fabrica a ka kounye a gen youn nan kat enstriman, ou chwazi nan panno p\u00e8sonalizasyon li: pyebwa v\u00e8syon ou yo, tankou anvan; metye pou tise a, ki f\u00e8 nav\u00e8t li trav\u00e8se fil ch\u00e8n yo l\u00e8 ou peze l epi ki limen d\u00e8nye ran an; pr\u00e8s a men an, ki f\u00e8 yo rale ba li l\u00e8 ou peze l, pou plato a desann sou yon f\u00e8y ki enprime ak zetwal Ingenium; oswa tou etaj yo, ki f\u00e8 grye li desann d\u00e8nye etaj la epi remonte l. Chak leve epi panche anba kurs\u00e8 a, an l\u00f2 oswa an ajan tankou tout enstriman, e endikasyon kat la pale de sa ou chwazi a.",
 "es": "La tarjeta de Fabrica puede llevar ahora uno de cuatro instrumentos, elegido en su panel de personalizaci\u00f3n: el \u00e1rbol de tus versiones, como antes; el telar, cuya lanzadera cruza la urdimbre al pulsarlo y enciende la hilera m\u00e1s nueva; la prensa de mano, cuya barra se tira al pulsarla, y la platina baja sobre una hoja impresa con la estrella de Ingenium; o la torre de pisos, cuya gr\u00faa baja el piso m\u00e1s nuevo y lo vuelve a subir. Cada uno se eleva y se inclina bajo el puntero, en oro o en plata como todos los instrumentos, y la indicaci\u00f3n de la tarjeta habla del elegido.",
 "pt": "O cart\u00e3o de Fabrica agora pode ter um de quatro instrumentos, escolhido em seu painel de personaliza\u00e7\u00e3o: a \u00e1rvore das suas vers\u00f5es, como antes; o tear, cuja lan\u00e7adeira atravessa a urdidura quando tocado e acende a fileira mais nova; a prensa manual, cuja barra \u00e9 puxada quando tocada, e a platina desce sobre uma folha impressa com a estrela do Ingenium; ou a torre de andares, cujo guindaste baixa o andar mais novo e o sobe de novo. Cada um se ergue e se inclina sob o ponteiro, em ouro ou em prata como todos os instrumentos, e a dica do cart\u00e3o fala do escolhido.",
 "it": "La scheda di Fabrica ora pu\u00f2 portare uno di quattro strumenti, scelto nel suo pannello di personalizzazione: l\u2019albero delle tue versioni, come prima; il telaio, la cui navetta attraversa l\u2019ordito quando lo premi e accende la fila pi\u00f9 nuova; il torchio a mano, la cui barra viene tirata quando lo premi, e la platina scende su un foglio stampato con la stella di Ingenium; oppure la torre dei piani, la cui gru cala il piano pi\u00f9 nuovo e poi lo risolleva. Ognuno si solleva e si inclina sotto il puntatore, in oro o in argento come tutti gli strumenti, e il suggerimento della scheda parla di quello scelto.",
 "nl": "De kaart van Fabrica kan nu een van vier instrumenten dragen, gekozen in het aanpassingspaneel: de boom van je versies, zoals voorheen; het weefgetouw, waarvan de schietspoel door de schering gaat als je erop drukt en de nieuwste rij oplicht; de handpers, waarvan de stang wordt getrokken als je erop drukt, zodat de degel zakt op een vel bedrukt met de ster van Ingenium; of de toren van verdiepingen, waarvan de kraan de nieuwste verdieping laat zakken en weer ophaalt. Elk komt iets omhoog en helt over onder de aanwijzer, in goud of in zilver zoals elk instrument, en de aanwijzing op de kaart gaat over het gekozen instrument.",
 "de": "Die Karte von Fabrica kann jetzt eines von vier Instrumenten tragen, gew\u00e4hlt in ihrem Anpassungsfeld: den Baum deiner Versionen, wie bisher; den Webstuhl, dessen Schiffchen durch die Kette l\u00e4uft, wenn man ihn dr\u00fcckt, und die neueste Reihe aufleuchten l\u00e4sst; die Handpresse, deren Bengel gezogen wird, wenn man sie dr\u00fcckt, sodass sich der Tiegel auf einen Bogen mit Ingeniums Stern senkt; oder den Turm der Stockwerke, dessen Kran das neueste Stockwerk herabl\u00e4sst und wieder hochzieht. Jedes hebt sich unter dem Zeiger und neigt sich ihm zu, in Gold oder Silber wie jedes Instrument, und der Hinweis der Karte spricht von dem gew\u00e4hlten.",
}
for t in [EN] + list(T.values()):
    assert "\u2014" not in t and "\u2013" not in t and " - " not in t, "no dashes in the owner's apps"
assert '"' not in EN and "\\" not in EN
s = open(MOD, encoding="utf-8").read()
HEAD = "var NEW=[\n"
assert s.count(HEAD) == 1
if EN in s:
    print("whatsnew_918_fabrica.py: already there")
else:
    s = s.replace(HEAD, HEAD + '  ["9.18", "' + EN + '", "fabrica"],\n', 1)
    open(MOD, "w", encoding="utf-8").write(s)
for l, v in T.items():
    p = os.path.join(B, "lang", l + ".json"); d = json.load(open(p, encoding="utf-8")); d["x"][EN] = v
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=0))
print("whatsnew_918_fabrica.py: the Fabrica line for 9.18, in 8 languages")
