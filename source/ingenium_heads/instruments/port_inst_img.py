"""port_inst_img.py OUT_DIR : Ingenium's instruments as the owner's approved pictures in layers (27 December 2026).

Made from the engine port_inst_gl.py writes (its words in eight languages, its pages, the picker in the corner's well, the seat on a phone,
the rooms), with the live redraw taken out (the owner's words: "These are not the designs that I approved of. Please stop and put the ones
that I chose and not this mess") and ing_img.js put in its place: the very pictures she approved, cut into layers that turn."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
subprocess.run([sys.executable, os.path.join(HERE, "port_inst_gl.py"), out], check=True, stdout=subprocess.DEVNULL)
p = os.path.join(out, "ing_inst3d.js"); s = open(p, encoding="utf-8").read()
def cut(a, b, new=""):
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i] + new + s[j:]
def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
# the light, the materials, the shapes and the models of the redraw: gone
cut("  /* ---------- the light, by Day and by Night", "  var HEADS = {}, ACTIVE = null, RAF = 0, LAST = 0, INTER = 0;", "  function spring(s, goal, dt, k, c) { s.v += (k * (goal - s.x) - c * s.v) * dt; s.x += s.v * dt; return s.x; }\n")
# its camera, scene and drawing: the layered pictures in their place
cut("  function frame(box, inst) {", "  function loop(ts) {", open(os.path.join(HERE, "ing_img.js"), encoding="utf-8").read() + "\n")
i = s.index("  function hitAt(H, e) { var r = H.stage.getBoundingClientRect(); var v = new THREE.Vector2("); j = s.index("return hs[0] || null; }\n", i) + len("return hs[0] || null; }\n"); s = s[:i] + s[j:]
once("var h = hitAt(H, e), o = h ? partOf(H, h.object) : null;", "var h = hitAt(H, e), o = h ? h.part : null;")
once("if (o && H.inst.press) { if (o.userData.pop) o.userData.pop.v += 7; H.inst.press(o, h); }", "if (o && H.inst && H.inst.press) { pop(H, h); H.inst.press(o, h); }")
once("var ps = H.inst && H.inst.parts ? H.inst.parts() : []; if (ps[0] && H.inst.press) H.inst.press(ps[0], null);", "if (H.inst && H.inst.press) { H.sink.v += 6; H.inst.press(\"_key\", null); }")
once("if (!W.THREE) return false; THREE = W.THREE; if (!GLREADY) { loadModels().then(function () { GLREADY = true; makeAll(); }); return false; }", "if (!imgs()) return false;")
# Mentes's and Concordia's new options (27 December 2026: "Crystal minds (Recommended),The bookwheel,The chassis of valves"; "The alembic
# (Recommended),The harmonograph,The tuning forks"), each beside the instrument the page had, chosen in the head's corner key
once('list: ["turret"]', 'list: ["turret", "cloches", "bookwheel", "valves"]')
once('list: ["movement"]', 'list: ["movement", "alembic", "harmonograph", "forks"]')
WORDS = {
 "en": [("cloches", "Crystal minds", "Five violet stones, one for each model kept, each under its own glass bell round a column with Ingenium's star. Press a bell to lift it."),
        ("bookwheel", "The bookwheel", "A reading wheel with five lecterns, an open book for each model kept, kept level as the wheel turns. Press a book, or turn the wheel."),
        ("valves", "The valves", "Five glass valves, one for each model kept, glowing lilac on a silver chassis. Press a valve to light it."),
        ("alembic", "The alembic", "Two flasks, one for each model joined, distilled into one before them. Press a flask, or the still."),
        ("harmonograph", "The harmonograph", "Two pendulums, one for each model joined, drawing one figure together on a pearl card. Press a bob to set it swinging."),
        ("forks", "The tuning forks", "Two silver forks a fifth apart on a sounding box, one for each model joined. Press a fork, or the mallet.")],
 "fr": [("cloches", "Esprits de cristal", "Cinq pierres violettes, une pour chaque mod\u00e8le gard\u00e9, chacune sous sa cloche de verre autour d\u2019une colonne \u00e0 l\u2019\u00e9toile d\u2019Ingenium. Appuyez sur une cloche pour la soulever."),
        ("bookwheel", "La roue \u00e0 livres", "Une roue de lecture \u00e0 cinq pupitres, un livre ouvert pour chaque mod\u00e8le gard\u00e9, toujours \u00e0 plat quand la roue tourne. Appuyez sur un livre, ou faites tourner la roue."),
        ("valves", "Les lampes", "Cinq lampes de verre, une pour chaque mod\u00e8le gard\u00e9, qui luisent lilas sur un ch\u00e2ssis d\u2019argent. Appuyez sur une lampe pour l\u2019allumer."),
        ("alembic", "L\u2019alambic", "Deux fioles, une pour chaque mod\u00e8le r\u00e9uni, distill\u00e9es en une seule devant elles. Appuyez sur une fiole, ou sur l\u2019alambic."),
        ("harmonograph", "L\u2019harmonographe", "Deux pendules, un pour chaque mod\u00e8le r\u00e9uni, qui tracent ensemble une seule figure sur une carte nacr\u00e9e. Appuyez sur un poids pour le lancer."),
        ("forks", "Les diapasons", "Deux diapasons d\u2019argent \u00e0 la quinte sur une caisse de r\u00e9sonance, un pour chaque mod\u00e8le r\u00e9uni. Appuyez sur un diapason, ou sur le maillet.")],
 "ht": [("cloches", "Lespri kristal", "Senk w\u00f2ch vyol\u00e8t, youn pou chak mod\u00e8l ou kenbe, chak anba pw\u00f2p kl\u00f2ch v\u00e8 pa l alantou yon kol\u00f2n ak zetwal Ingenium. Peze yon kl\u00f2ch pou leve l."),
        ("bookwheel", "Wou liv la", "Yon wou lekti ak senk pipit, yon liv louvri pou chak mod\u00e8l ou kenbe, toujou plat pandan wou a ap vire. Peze yon liv, oswa vire wou a."),
        ("valves", "Lanp yo", "Senk lanp v\u00e8, youn pou chak mod\u00e8l ou kenbe, ki klere lila sou yon chasi ajan. Peze yon lanp pou limen l."),
        ("alembic", "Alanbik la", "De flakon, youn pou chak mod\u00e8l ki mete ansanm, distile an youn devan yo. Peze yon flakon, oswa alanbik la."),
        ("harmonograph", "Am\u00f2nograf la", "De pandil, youn pou chak mod\u00e8l ki mete ansanm, ki desinen yon s\u00e8l figi ansanm sou yon kat koul\u00e8 p\u00e8l. Peze yon pwa pou f\u00e8 l balanse."),
        ("forks", "Dyapazon yo", "De dyapazon ajan a yon kent sou yon b\u00f2t rezonans, youn pou chak mod\u00e8l ki mete ansanm. Peze yon dyapazon, oswa may\u00e8t la.")],
 "es": [("cloches", "Mentes de cristal", "Cinco piedras violetas, una por cada modelo guardado, cada una bajo su campana de vidrio alrededor de una columna con la estrella de Ingenium. Pulsa una campana para alzarla."),
        ("bookwheel", "La rueda de libros", "Una rueda de lectura con cinco atriles, un libro abierto por cada modelo guardado, siempre horizontal al girar la rueda. Pulsa un libro, o gira la rueda."),
        ("valves", "Las v\u00e1lvulas", "Cinco v\u00e1lvulas de vidrio, una por cada modelo guardado, que brillan lila sobre un chasis de plata. Pulsa una v\u00e1lvula para encenderla."),
        ("alembic", "El alambique", "Dos matraces, uno por cada modelo unido, destilados en uno solo ante ellos. Pulsa un matraz, o el alambique."),
        ("harmonograph", "El armon\u00f3grafo", "Dos p\u00e9ndulos, uno por cada modelo unido, que dibujan juntos una sola figura sobre una tarjeta nacarada. Pulsa una pesa para hacerla oscilar."),
        ("forks", "Los diapasones", "Dos diapasones de plata a una quinta sobre una caja de resonancia, uno por cada modelo unido. Pulsa un diapas\u00f3n, o el mazo.")],
 "pt": [("cloches", "Mentes de cristal", "Cinco pedras violeta, uma para cada modelo guardado, cada uma sob sua campana de vidro em volta de uma coluna com a estrela do Ingenium. Toque numa campana para ergu\u00ea-la."),
        ("bookwheel", "A roda de livros", "Uma roda de leitura com cinco estantes, um livro aberto para cada modelo guardado, sempre na horizontal quando a roda gira. Toque num livro, ou gire a roda."),
        ("valves", "As v\u00e1lvulas", "Cinco v\u00e1lvulas de vidro, uma para cada modelo guardado, que brilham lil\u00e1s num chassi de prata. Toque numa v\u00e1lvula para acend\u00ea-la."),
        ("alembic", "O alambique", "Dois frascos, um para cada modelo unido, destilados em um s\u00f3 diante deles. Toque num frasco, ou no alambique."),
        ("harmonograph", "O harmon\u00f3grafo", "Dois p\u00eandulos, um para cada modelo unido, que desenham juntos uma s\u00f3 figura num cart\u00e3o perolado. Toque num peso para faz\u00ea-lo balan\u00e7ar."),
        ("forks", "Os diapas\u00f5es", "Dois diapas\u00f5es de prata a uma quinta numa caixa de resson\u00e2ncia, um para cada modelo unido. Toque num diapas\u00e3o, ou no martelo.")],
 "it": [("cloches", "Menti di cristallo", "Cinque pietre viola, una per ogni modello tenuto, ciascuna sotto la sua campana di vetro attorno a una colonna con la stella di Ingenium. Premi una campana per sollevarla."),
        ("bookwheel", "La ruota dei libri", "Una ruota da lettura con cinque leggii, un libro aperto per ogni modello tenuto, sempre in piano mentre la ruota gira. Premi un libro, o gira la ruota."),
        ("valves", "Le valvole", "Cinque valvole di vetro, una per ogni modello tenuto, che brillano lilla su un telaio d\u2019argento. Premi una valvola per accenderla."),
        ("alembic", "L\u2019alambicco", "Due fiasche, una per ogni modello unito, distillate in una sola davanti a loro. Premi una fiasca, o l\u2019alambicco."),
        ("harmonograph", "L\u2019armonografo", "Due pendoli, uno per ogni modello unito, che disegnano insieme una sola figura su un cartoncino perlato. Premi un peso per farlo oscillare."),
        ("forks", "I diapason", "Due diapason d\u2019argento a una quinta su una cassa armonica, uno per ogni modello unito. Premi un diapason, o il martelletto.")],
 "nl": [("cloches", "Kristallen geesten", "Vijf violette stenen, \u00e9\u00e9n voor elk bewaard model, elk onder een eigen glazen stolp rond een zuil met de ster van Ingenium. Druk op een stolp om hem op te tillen."),
        ("bookwheel", "Het boekenrad", "Een leesrad met vijf lessenaars, een open boek voor elk bewaard model, steeds vlak terwijl het rad draait. Druk op een boek, of draai het rad."),
        ("valves", "De buizen", "Vijf glazen buizen, \u00e9\u00e9n voor elk bewaard model, die lila gloeien op een zilveren chassis. Druk op een buis om haar te laten gloeien."),
        ("alembic", "De distilleerkolf", "Twee kolven, \u00e9\u00e9n voor elk samengevoegd model, tot \u00e9\u00e9n gedistilleerd voor hen. Druk op een kolf, of op de ketel."),
        ("harmonograph", "De harmonograaf", "Twee slingers, \u00e9\u00e9n voor elk samengevoegd model, die samen \u00e9\u00e9n figuur tekenen op een parelmoeren kaart. Druk op een gewicht om het te laten slingeren."),
        ("forks", "De stemvorken", "Twee zilveren stemvorken een kwint uit elkaar op een klankkast, \u00e9\u00e9n voor elk samengevoegd model. Druk op een stemvork, of op de hamer.")],
 "de": [("cloches", "Kristallgeister", "F\u00fcnf violette Steine, einer f\u00fcr jedes behaltene Modell, jeder unter seiner eigenen Glasglocke um eine S\u00e4ule mit dem Stern von Ingenium. Dr\u00fcck eine Glocke, um sie zu heben."),
        ("bookwheel", "Das B\u00fccherrad", "Ein Leserad mit f\u00fcnf Pulten, ein offenes Buch f\u00fcr jedes behaltene Modell, stets waagerecht, w\u00e4hrend das Rad sich dreht. Dr\u00fcck ein Buch, oder dreh das Rad."),
        ("valves", "Die R\u00f6hren", "F\u00fcnf Glasr\u00f6hren, eine f\u00fcr jedes behaltene Modell, die auf einem silbernen Chassis lila gl\u00fchen. Dr\u00fcck eine R\u00f6hre, um sie gl\u00fchen zu lassen."),
        ("alembic", "Der Destillierkolben", "Zwei Kolben, einer f\u00fcr jedes vereinte Modell, zu einem destilliert vor ihnen. Dr\u00fcck einen Kolben, oder den Brennhelm."),
        ("harmonograph", "Der Harmonograph", "Zwei Pendel, eines f\u00fcr jedes vereinte Modell, die zusammen eine einzige Figur auf eine perlmuttene Karte zeichnen. Dr\u00fcck ein Gewicht, um es schwingen zu lassen."),
        ("forks", "Die Stimmgabeln", "Zwei silberne Stimmgabeln eine Quinte auseinander auf einem Resonanzkasten, eine f\u00fcr jedes vereinte Modell. Dr\u00fcck eine Gabel, oder den Schl\u00e4gel.")],
}
# Adamas's holders (8.92; the owner's choices of 27 December 2026: "Armillary bowl (Recommended), The low coronet, The halo plinth"), her
# drum kept as the first choice: the holder stands beneath the page's own live diamond (modules/r292.js), laid exactly on its canvas
once('    settings: { head: ".ihx-plaque.ihx-settings", spot: ".skh-obj", list: ["watch", "dial", "gyro", "panel"], kind: "rooms", grow: 1.0 }',
     '    settings: { head: ".ihx-plaque.ihx-settings", spot: ".skh-obj", list: ["watch", "dial", "gyro", "panel"], kind: "rooms", grow: 1.0 },\n'
     '    build: { head: "section.skh", spot: ".skh-obj", list: ["drum", "hcradle", "hcrown", "hhalo"], kind: "holder", grow: 1.0 }')
once('H.base = function () { if (PAGES[pg].kind === "rooms")', 'H.base = function () { if (PAGES[pg].kind === "holder") return ""; if (PAGES[pg].kind === "rooms")')
once('  function seat(H) {\n', '''  function seatHold(H) {   /* (Adamas: the box laid exactly on the scene's canvas, beneath it) */
    var cv = H.head.querySelector(".bd-cv:not(.ov)"); if (!cv || !cv.parentNode) return;
    if (H.box.parentNode !== cv.parentNode || H.box.nextSibling !== cv) cv.parentNode.insertBefore(H.box, cv);
    var bs = H.box.style; bs.left = cv.offsetLeft + "px"; bs.top = cv.offsetTop + "px"; bs.width = cv.offsetWidth + "px"; bs.height = cv.offsetHeight + "px";
    if (!H.cvMo) { H.cvMo = new MutationObserver(function () { H.box.classList.toggle("down", cv.classList.contains("down")); }); H.cvMo.observe(cv, { attributes: true, attributeFilter: ["class"] }); }
    if (H.A && H.fitW && (Math.abs(H.fitW - cv.offsetWidth) > 2 || Math.abs(H.fitH - cv.offsetHeight) > 2)) { fit(H); if (H.ready) mount(H); } wake(H); }
  function seat(H) {
    if (PAGES[H.pg].kind === "holder") { seatHold(H); return; }
''')
once('  W.IngInst3D = { make: makeAll,', '''  /* Adamas: what the scene's canvas hands on of the pointer beneath its stone */
  var HOLDAPI = {
    move: function (e) { var H = HEADS.build; if (!H || !H.A || !H.ready) return null; var r = H.stage.getBoundingClientRect(); if (!r.width) return null;
      H.tilt.gx = ((e.clientX - r.left) / r.width - 0.5) * 2; H.tilt.gy = ((e.clientY - r.top) / r.height - 0.5) * 2; INTER = Date.now(); H.ptr = { clientX: e.clientX, clientY: e.clientY, dirty: true }; wake(H);
      var h = hitAt(H, e); return h ? h.part : null; },
    leave: function () { var H = HEADS.build; if (!H) return; H.tilt.gx = H.tilt.gy = 0; H.ptr = null; H.hov = null; wake(H); },
    press: function (e) { var H = HEADS.build; if (!H || !H.ready || !H.inst) return false; var h = hitAt(H, e), o = h ? h.part : null; if (!o) return false;
      pop(H, h); if (H.inst.press) H.inst.press(o, h); INTER = Date.now(); wake(H); return true; },
    on: function () { var H = HEADS.build; return !!(H && H.A && H.ready); } };
  W.IngInst3D = { hold: HOLDAPI, make: makeAll,''')
WORDS["en"] += [("drum", "The orrery drum", "The silver drum with the compass's orrery open in its seat and Ingenium's engine at its heart. Each part answers a press."),
  ("hcradle", "The armillary bowl", "A horizon ring in silver and violet enamel on four half meridians, over a round base with Ingenium's star engraved at its heart. The diamond floats above it."),
  ("hcrown", "The low coronet", "A band of eight faceted points and cut stones on a turned stem, Ingenium's star engraved in its floor. The diamond floats above it."),
  ("hhalo", "The halo plinth", "A plinth cut in eight facets as a stone is, its top a halo of violet stones round Ingenium's star. Press the halo to turn it.")]
WORDS["fr"] += [("drum", "Le tambour au planétaire", "Le tambour d\u2019argent, le planétaire de la boussole ouvert dans son siège et le moteur d\u2019Ingenium en son cœur. Chaque partie répond à une pression."),
  ("hcradle", "La coupe armillaire", "Un anneau d\u2019horizon en argent et émail violet sur quatre demi-méridiens, au-dessus d\u2019un socle rond où l\u2019étoile d\u2019Ingenium est gravée. Le diamant flotte au-dessus."),
  ("hcrown", "La couronne basse", "Un bandeau de huit pointes à facettes et de pierres taillées sur une tige tournée, l\u2019étoile d\u2019Ingenium gravée en son fond. Le diamant flotte au-dessus."),
  ("hhalo", "Le socle au halo", "Un socle taillé en huit facettes comme une pierre, son sommet un halo de pierres violettes autour de l\u2019étoile d\u2019Ingenium. Appuyez sur le halo pour le faire tourner.")]
WORDS["ht"] += [("drum", "Tanbou planetaryòm nan", "Tanbou ajan an, planetaryòm bousòl la louvri nan syèj li ak motè Ingenium nan kè l. Chak pati reponn yon peze."),
  ("hcradle", "Bòl amilè a", "Yon bag orizon an ajan ak emay vyolèt sou kat demi meridyen, anlè yon baz won ak zetwal Ingenium grave nan kè l. Dyaman an flote anlè l."),
  ("hcrown", "Ti kouwòn ba a", "Yon bann uit pwent ak fasèt ak wòch taye sou yon tij tounen, zetwal Ingenium grave nan fon l. Dyaman an flote anlè l."),
  ("hhalo", "Pyedestal limyè a", "Yon pyedestal taye an uit fasèt tankou yon wòch, tèt li yon wonn wòch vyolèt alantou zetwal Ingenium. Peze wonn nan pou vire l.")]
WORDS["es"] += [("drum", "El tambor del planetario", "El tambor de plata con el planetario de la brújula abierto en su asiento y el motor de Ingenium en su centro. Cada parte responde a una pulsación."),
  ("hcradle", "El cuenco armilar", "Un anillo de horizonte en plata y esmalte violeta sobre cuatro medios meridianos, sobre una base redonda con la estrella de Ingenium grabada en su centro. El diamante flota encima."),
  ("hcrown", "La corona baja", "Una banda de ocho puntas facetadas y piedras talladas sobre un tallo torneado, la estrella de Ingenium grabada en su fondo. El diamante flota encima."),
  ("hhalo", "El pedestal del halo", "Un pedestal tallado en ocho facetas como una piedra, su cima un halo de piedras violetas alrededor de la estrella de Ingenium. Pulsa el halo para girarlo.")]
WORDS["pt"] += [("drum", "O tambor do planetário", "O tambor de prata com o planetário da bússola aberto no seu assento e o motor do Ingenium no centro. Cada parte responde a um toque."),
  ("hcradle", "A taça armilar", "Um anel de horizonte em prata e esmalte violeta sobre quatro meios meridianos, sobre uma base redonda com a estrela do Ingenium gravada no centro. O diamante flutua acima."),
  ("hcrown", "A coroa baixa", "Uma faixa de oito pontas facetadas e pedras lapidadas sobre uma haste torneada, a estrela do Ingenium gravada no fundo. O diamante flutua acima."),
  ("hhalo", "O pedestal do halo", "Um pedestal lapidado em oito facetas como uma pedra, o topo um halo de pedras violeta em volta da estrela do Ingenium. Toque no halo para girá-lo.")]
WORDS["it"] += [("drum", "Il tamburo del planetario", "Il tamburo d\u2019argento con il planetario della bussola aperto nella sua sede e il motore di Ingenium al centro. Ogni parte risponde a una pressione."),
  ("hcradle", "La coppa armillare", "Un anello d\u2019orizzonte in argento e smalto viola su quattro mezzi meridiani, sopra una base rotonda con la stella di Ingenium incisa al centro. Il diamante fluttua sopra."),
  ("hcrown", "La corona bassa", "Una fascia di otto punte sfaccettate e pietre tagliate su uno stelo tornito, la stella di Ingenium incisa sul fondo. Il diamante fluttua sopra."),
  ("hhalo", "Il piedistallo con l\u2019alone", "Un piedistallo tagliato in otto facce come una pietra, la cima un alone di pietre viola attorno alla stella di Ingenium. Premi l\u2019alone per farlo girare.")]
WORDS["nl"] += [("drum", "De trommel met het planetarium", "De zilveren trommel met het planetarium van het kompas open in zijn zitting en de motor van Ingenium in het hart. Elk deel antwoordt op een druk."),
  ("hcradle", "De armillaire schaal", "Een horizonring in zilver en violet email op vier halve meridianen, boven een ronde voet met de ster van Ingenium in het hart gegraveerd. De diamant zweeft erboven."),
  ("hcrown", "De lage kroon", "Een band van acht gefacetteerde punten en geslepen stenen op een gedraaide steel, de ster van Ingenium in de bodem gegraveerd. De diamant zweeft erboven."),
  ("hhalo", "De sokkel met de halo", "Een sokkel in acht facetten geslepen zoals een steen, de top een halo van violette stenen rond de ster van Ingenium. Druk op de halo om hem te draaien.")]
WORDS["de"] += [("drum", "Die Trommel mit dem Planetarium", "Die silberne Trommel mit dem Planetarium des Kompasses offen in ihrem Sitz und dem Motor von Ingenium im Herzen. Jeder Teil antwortet auf einen Druck."),
  ("hcradle", "Die Armillarschale", "Ein Horizontring in Silber und violettem Email auf vier halben Meridianen, über einem runden Sockel mit dem Stern von Ingenium in der Mitte graviert. Der Diamant schwebt darüber."),
  ("hcrown", "Die niedrige Krone", "Ein Reif aus acht facettierten Spitzen und geschliffenen Steinen auf einem gedrechselten Stiel, der Stern von Ingenium in seinen Boden graviert. Der Diamant schwebt darüber."),
  ("hhalo", "Der Sockel mit dem Halo", "Ein Sockel, in acht Facetten geschliffen wie ein Stein, oben ein Halo aus violetten Steinen um den Stern von Ingenium. Drück den Halo, um ihn zu drehen.")]
# Lector (Ingenium 9.11, 30 December 2026). Her words: "The design of the lector page 3D instrument is basic and the colour palette reads
# harshly against the rest of the landscape. Please redesign it and provide me with different options and looks"; then "The lector preview
# designs seem a bit too familiar and repetitive. I want to see different designs in addition to these ones to choose from"; and of the
# seven in a fuller gold: "The gold however, looks much improved and I approve of them, please build them into the app". So Lector's head
# takes an instrument in place of its fan of documents, the seven designs on its chooser (the reading glass first, as in the preview),
# each the very picture rendered for her (ing_layers.py, previews/ing_lector4.py and ing_lector3.py, in gold). A press says the step the
# reading is at; its hint names the instrument, not the fan.
once('    build: { head: "section.skh", spot: ".skh-obj", list: ["drum", "hcradle", "hcrown", "hhalo"], kind: "holder", grow: 1.0 }',
     '    build: { head: "section.skh", spot: ".skh-obj", list: ["drum", "hcradle", "hcrown", "hhalo"], kind: "holder", grow: 1.0 },\n'
     '    lector: { head: "section.skh", spot: ".skh-obj", list: ["lens", "lectern", "quill", "cipher", "binding", "rdial", "rscroll"], kind: "lector", grow: 1.0 }')
once('H.base = function () { if (PAGES[pg].kind === "holder") return "";', 'H.base = function () { if (PAGES[pg].kind === "holder") return ""; if (PAGES[pg].kind === "lector") return lectorNow();')
once('    if (PAGES[pg].kind === "rooms") { var bar = D.getElementById("rmBar-" + pg);', '    if (PAGES[pg].kind === "lector") lectorHead(H);\n    if (PAGES[pg].kind === "rooms") { var bar = D.getElementById("rmBar-" + pg);')
LECTOR_JS = """  /* Lector (9.11): the step the reading is at, as its own row of steps names it; the hint names the instrument */
  function lectorNow() { var li = [].slice.call(D.querySelectorAll("#lx7 .l-steps li[data-s]")), i = -1; if (!li.length) return "";
    li.forEach(function (x, k) { if (i < 0 && x.classList.contains("now")) i = k; }); if (i < 0) i = 0;
    var nm = ((li[i].querySelector("span") || li[i]).textContent || "").trim(); return t("step") + " " + (i + 1) + " " + t("of") + " " + li.length + (nm ? " \\u00b7 " + nm : ""); }
  function lectorHint(H) { var hn = H.head.querySelector(".skh-hint"); if (hn && hn.textContent !== t("lectorHint")) hn.textContent = t("lectorHint"); }
  function lectorHead(H) {
    lectorHint(H); if (H.lxMo) return; var lx = D.getElementById("lx7"), pend = 0; if (!lx) return;
    H.lxMo = new MutationObserver(function () { if (pend) return; pend = setTimeout(function () { pend = 0; if (!H.box.classList.contains("is-saying")) { var s = H.base(); if (H.say.textContent !== s) { H.say.textContent = s; wake(H); } } }, 400); });
    H.lxMo.observe(lx, { attributes: true, attributeFilter: ["class"], subtree: true, childList: true });
    W.addEventListener("ing-lang", function () { setTimeout(function () { lectorHint(H); if (!H.box.classList.contains("is-saying")) H.say.textContent = H.base(); }, 60); }); }
"""
once('  function make(pg) {\n', LECTOR_JS + '  function make(pg) {\n')
once('  BEH._ = function () { return { tick: function () { return false; }, glows: /^$/ }; };',
     '  BEH._ = function () { return { tick: function () { return false; }, glows: /^$/ }; };\n'
     '  /* Lector (9.11): each design a picture in one layer; a press sounds, sways it and says the step the reading is at */\n'
     '  function lectorBeh(H, ctx) { return { glows: /^(lens|book|arm|lamp|crest|quill|well|letter|outer|inner|heart|medallion|clasps|title|leaves|studs|scroll|seal|wheels)$/,\n'
     '      tick: function () { return false; },\n'
     '      press: function (o) { snd(); H.wob.v += 4; var s = lectorNow(); if (s) ctx.say(s); } }; }\n'
     '  ["lens", "lectern", "quill", "cipher", "binding", "rdial", "rscroll"].forEach(function (k) { BEH[k] = lectorBeh; });')
LW = {
 "en": ("Step", "of", "Press the instrument to see where the reading stands. The key in the corner offers other instruments.", [
   ("lens", "The reading glass", "A crystal lens in a gilt rim on a jointed arm, over an open manuscript on a gilt stand. Press it to see where the reading stands."),
   ("lectern", "The lectern", "A turned gilt stand on three scrolled feet, an open book on its desk under a crest with Ingenium's star, an oil lamp at its side. Press it to see where the reading stands."),
   ("quill", "The inkwell and the quill", "A cut-crystal well of violet ink in a beaded gilt stand, a white quill in it, a gilt pen and a sealed letter beside it. Press it to see where the reading stands."),
   ("cipher", "The cipher disc", "A fixed ring of engraved capitals, an enamel ring of letters within it and a gilt index with its stone, as on Alberti's wheel of 1467. Press it to see where the reading stands."),
   ("binding", "The treasure binding", "A codex in a jewelled gold cover: enamel plaques, cabochons, Ingenium's star in a medallion and two clasps. Press it to see where the reading stands."),
   ("rdial", "The reading dial", "Five leaves of vellum fanned round Ingenium's star like the petals of a rose, each in a gilt frame with a jewel at its tip. Press it to see where the reading stands."),
   ("rscroll", "The scroll movement", "A scroll wound between two gilt rollers, its seal pressed with Ingenium's star, over enamel wheels and the great wheel. Press it to see where the reading stands.")]),
 "fr": ("\u00c9tape", "sur", "Appuyez sur l\u2019instrument pour savoir o\u00f9 en est la lecture. La touche du coin propose d\u2019autres instruments.", [
   ("lens", "La loupe de lecture", "Une lentille de cristal dans un cercle dor\u00e9 sur un bras articul\u00e9, au-dessus d\u2019un manuscrit ouvert sur un support dor\u00e9. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("lectern", "Le lutrin", "Un f\u00fbt dor\u00e9 tourn\u00e9 sur trois pieds en volute, un livre ouvert sur son pupitre sous un cimier \u00e0 l\u2019\u00e9toile d\u2019Ingenium, une lampe \u00e0 huile \u00e0 son c\u00f4t\u00e9. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("quill", "L\u2019encrier et la plume", "Un encrier de cristal taill\u00e9 plein d\u2019encre violette dans un support dor\u00e9 perl\u00e9, une plume blanche dedans, un stylo dor\u00e9 et une lettre scell\u00e9e \u00e0 c\u00f4t\u00e9. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("cipher", "Le disque \u00e0 chiffrer", "Un anneau fixe de capitales grav\u00e9es, un anneau d\u2019\u00e9mail \u00e0 lettres \u00e0 l\u2019int\u00e9rieur et un index dor\u00e9 avec sa pierre, comme sur la roue d\u2019Alberti de 1467. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("binding", "La reliure d\u2019orf\u00e8vrerie", "Un codex dans une couverture d\u2019or orn\u00e9e de pierres : plaques d\u2019\u00e9mail, cabochons, l\u2019\u00e9toile d\u2019Ingenium dans un m\u00e9daillon et deux fermoirs. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("rdial", "Le cadran de lecture", "Cinq feuilles de v\u00e9lin en \u00e9ventail autour de l\u2019\u00e9toile d\u2019Ingenium comme les p\u00e9tales d\u2019une rose, chacune dans un cadre dor\u00e9 avec une pierre \u00e0 sa pointe. Appuyez dessus pour savoir o\u00f9 en est la lecture."),
   ("rscroll", "Le mouvement au rouleau", "Un parchemin enroul\u00e9 entre deux cylindres dor\u00e9s, son sceau frapp\u00e9 de l\u2019\u00e9toile d\u2019Ingenium, au-dessus de roues d\u2019\u00e9mail et de la grande roue. Appuyez dessus pour savoir o\u00f9 en est la lecture.")]),
 "ht": ("Etap", "sou", "Peze enstriman an pou w konnen kote lekti a rive. Bouton nan kwen an ofri l\u00f2t enstriman.", [
   ("lens", "Loup lekti a", "Yon lantiy kristal nan yon s\u00e8k dore sou yon bra ki pliye, anl\u00e8 yon maniskri louvri sou yon sip\u00f2 dore. Peze l pou w konnen kote lekti a rive."),
   ("lectern", "Pipit la", "Yon pye dore tounen sou twa pye an volit, yon liv louvri sou pipit li anba yon kr\u00e8s ak zetwal Ingenium, yon lanp lwil b\u00f2 kote l. Peze l pou w konnen kote lekti a rive."),
   ("quill", "Lankriye a ak plim nan", "Yon lankriye kristal taye plen lank vyol\u00e8t nan yon sip\u00f2 dore ak ti p\u00e8l, yon plim blan ladan l, yon plim dore ak yon l\u00e8t sele b\u00f2 kote l. Peze l pou w konnen kote lekti a rive."),
   ("cipher", "Disk chif la", "Yon bag fiks ak gwo l\u00e8t grave, yon bag emay ak l\u00e8t anndan l ak yon endis dore ak w\u00f2ch li, tankou sou wou Alberti a nan 1467. Peze l pou w konnen kote lekti a rive."),
   ("binding", "Kouv\u00e8ti trez\u00f2 a", "Yon liv nan yon kouv\u00e8ti l\u00f2 ak bijou: plak emay, kabochon, zetwal Ingenium nan yon medayon ak de agraf. Peze l pou w konnen kote lekti a rive."),
   ("rdial", "Kadran lekti a", "Senk f\u00e8y velen louvri an evantay alantou zetwal Ingenium tankou petal yon w\u00f2z, chak nan yon ankadreman dore ak yon bijou nan pwent li. Peze l pou w konnen kote lekti a rive."),
   ("rscroll", "Mouvman woulo a", "Yon woulo papye ant de silenn dore, sele l make ak zetwal Ingenium, anl\u00e8 wou emay ak gwo wou a. Peze l pou w konnen kote lekti a rive.")]),
 "es": ("Paso", "de", "Pulsa el instrumento para saber en qu\u00e9 punto est\u00e1 la lectura. La tecla de la esquina ofrece otros instrumentos.", [
   ("lens", "La lupa de lectura", "Una lente de cristal en un aro dorado sobre un brazo articulado, encima de un manuscrito abierto en un soporte dorado. P\u00falsala para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("lectern", "El atril", "Un pie dorado torneado sobre tres patas en voluta, un libro abierto en su pupitre bajo una cresta con la estrella de Ingenium y una l\u00e1mpara de aceite a su lado. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("quill", "El tintero y la pluma", "Un tintero de cristal tallado con tinta violeta en un soporte dorado con perlas, una pluma blanca dentro, una pluma dorada y una carta sellada al lado. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("cipher", "El disco de cifrado", "Un anillo fijo de may\u00fasculas grabadas, un anillo de esmalte con letras dentro y un \u00edndice dorado con su piedra, como en la rueda de Alberti de 1467. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("binding", "La encuadernaci\u00f3n de orfebrer\u00eda", "Un c\u00f3dice en una cubierta de oro con joyas: placas de esmalte, cabujones, la estrella de Ingenium en un medall\u00f3n y dos broches. P\u00falsala para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("rdial", "El dial de lectura", "Cinco hojas de vitela en abanico alrededor de la estrella de Ingenium como los p\u00e9talos de una rosa, cada una en un marco dorado con una joya en la punta. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura."),
   ("rscroll", "El mecanismo del rollo", "Un rollo enrollado entre dos rodillos dorados, su sello con la estrella de Ingenium, sobre ruedas de esmalte y la gran rueda. P\u00falsalo para saber en qu\u00e9 punto est\u00e1 la lectura.")]),
 "pt": ("Passo", "de", "Toque no instrumento para saber em que ponto est\u00e1 a leitura. A tecla do canto oferece outros instrumentos.", [
   ("lens", "A lupa de leitura", "Uma lente de cristal num aro dourado sobre um bra\u00e7o articulado, por cima de um manuscrito aberto num suporte dourado. Toque nela para saber em que ponto est\u00e1 a leitura."),
   ("lectern", "A estante de leitura", "Um p\u00e9 dourado torneado sobre tr\u00eas p\u00e9s em voluta, um livro aberto na estante sob um bras\u00e3o com a estrela do Ingenium e uma lamparina de azeite ao lado. Toque nela para saber em que ponto est\u00e1 a leitura."),
   ("quill", "O tinteiro e a pena", "Um tinteiro de cristal lapidado com tinta violeta num suporte dourado com p\u00e9rolas, uma pena branca dentro, uma caneta dourada e uma carta selada ao lado. Toque nele para saber em que ponto est\u00e1 a leitura."),
   ("cipher", "O disco cifrador", "Um anel fixo de mai\u00fasculas gravadas, um anel de esmalte com letras por dentro e um \u00edndice dourado com a sua pedra, como na roda de Alberti de 1467. Toque nele para saber em que ponto est\u00e1 a leitura."),
   ("binding", "A encaderna\u00e7\u00e3o de ourivesaria", "Um c\u00f3dice numa capa de ouro com joias: placas de esmalte, cabuch\u00f5es, a estrela do Ingenium num medalh\u00e3o e dois fechos. Toque nela para saber em que ponto est\u00e1 a leitura."),
   ("rdial", "O mostrador de leitura", "Cinco folhas de velino em leque \u00e0 volta da estrela do Ingenium como as p\u00e9talas de uma rosa, cada uma numa moldura dourada com uma joia na ponta. Toque nele para saber em que ponto est\u00e1 a leitura."),
   ("rscroll", "O mecanismo do rolo", "Um rolo enrolado entre dois cilindros dourados, o seu selo com a estrela do Ingenium, sobre rodas de esmalte e a grande roda. Toque nele para saber em que ponto est\u00e1 a leitura.")]),
 "it": ("Passo", "di", "Premi lo strumento per sapere a che punto \u00e8 la lettura. Il tasto nell\u2019angolo offre altri strumenti.", [
   ("lens", "La lente da lettura", "Una lente di cristallo in una cornice dorata su un braccio snodato, sopra un manoscritto aperto su un supporto dorato. Premila per sapere a che punto \u00e8 la lettura."),
   ("lectern", "Il leggio", "Un fusto dorato tornito su tre piedi a voluta, un libro aperto sul leggio sotto un cimiero con la stella di Ingenium e una lucerna a olio accanto. Premilo per sapere a che punto \u00e8 la lettura."),
   ("quill", "Il calamaio e la penna d\u2019oca", "Un calamaio di cristallo molato con inchiostro viola in un supporto dorato perlinato, una penna d\u2019oca bianca dentro, una penna dorata e una lettera sigillata accanto. Premilo per sapere a che punto \u00e8 la lettura."),
   ("cipher", "Il disco cifrante", "Un anello fisso di maiuscole incise, un anello di smalto con lettere al suo interno e un indice dorato con la sua pietra, come nella ruota di Alberti del 1467. Premilo per sapere a che punto \u00e8 la lettura."),
   ("binding", "La legatura di oreficeria", "Un codice in una coperta d\u2019oro con gemme: placche di smalto, cabochon, la stella di Ingenium in un medaglione e due fermagli. Premila per sapere a che punto \u00e8 la lettura."),
   ("rdial", "Il quadrante di lettura", "Cinque fogli di pergamena a ventaglio attorno alla stella di Ingenium come i petali di una rosa, ciascuno in una cornice dorata con una gemma in punta. Premilo per sapere a che punto \u00e8 la lettura."),
   ("rscroll", "Il meccanismo del rotolo", "Un rotolo avvolto tra due rulli dorati, il suo sigillo con la stella di Ingenium, sopra ruote di smalto e la ruota grande. Premilo per sapere a che punto \u00e8 la lettura.")]),
 "nl": ("Stap", "van", "Druk op het instrument om te zien hoe ver het lezen is. De toets in de hoek biedt andere instrumenten.", [
   ("lens", "Het leesglas", "Een kristallen lens in een vergulde rand aan een scharnierende arm, boven een open handschrift op een vergulde standaard. Druk erop om te zien hoe ver het lezen is."),
   ("lectern", "De lessenaar", "Een gedraaide vergulde standaard op drie krulpoten, een open boek op het pult onder een kam met de ster van Ingenium, een olielampje ernaast. Druk erop om te zien hoe ver het lezen is."),
   ("quill", "De inktpot en de veer", "Een inktpot van geslepen kristal met violette inkt in een vergulde standaard met parelrand, een witte veer erin, een vergulde pen en een verzegelde brief ernaast. Druk erop om te zien hoe ver het lezen is."),
   ("cipher", "De cijferschijf", "Een vaste ring van gegraveerde hoofdletters, een emaillen ring met letters erbinnen en een vergulde wijzer met zijn steen, zoals op het wiel van Alberti uit 1467. Druk erop om te zien hoe ver het lezen is."),
   ("binding", "De schatband", "Een codex in een gouden band met edelstenen: emaillen platen, cabochons, de ster van Ingenium in een medaillon en twee sloten. Druk erop om te zien hoe ver het lezen is."),
   ("rdial", "De leesschijf", "Vijf bladen perkament als een waaier rond de ster van Ingenium, zoals de bloembladen van een roos, elk in een vergulde lijst met een steen aan de punt. Druk erop om te zien hoe ver het lezen is."),
   ("rscroll", "Het rolmechanisme", "Een rol gewonden tussen twee vergulde rollen, het zegel met de ster van Ingenium, boven emaillen raderen en het grote rad. Druk erop om te zien hoe ver het lezen is.")]),
 "de": ("Schritt", "von", "Dr\u00fcck das Instrument, um zu sehen, wie weit das Lesen ist. Die Taste in der Ecke bietet andere Instrumente.", [
   ("lens", "Das Leseglas", "Eine Kristalllinse in einer vergoldeten Fassung an einem Gelenkarm, \u00fcber einer offenen Handschrift auf einem vergoldeten St\u00e4nder. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("lectern", "Das Lesepult", "Ein gedrechselter vergoldeter St\u00e4nder auf drei Volutenf\u00fc\u00dfen, ein offenes Buch auf seinem Pult unter einem Aufsatz mit dem Stern von Ingenium, eine \u00d6llampe daneben. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("quill", "Das Tintenfass und die Feder", "Ein Tintenfass aus geschliffenem Kristall mit violetter Tinte in einem vergoldeten St\u00e4nder mit Perlrand, eine wei\u00dfe Feder darin, daneben ein vergoldeter Stift und ein versiegelter Brief. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("cipher", "Die Chiffrierscheibe", "Ein fester Ring aus gravierten Gro\u00dfbuchstaben, darin ein Emailring mit Buchstaben und ein vergoldeter Zeiger mit seinem Stein, wie auf Albertis Scheibe von 1467. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("binding", "Der Prachteinband", "Ein Kodex in einem goldenen Einband mit Edelsteinen: Emailplatten, Cabochons, der Stern von Ingenium in einem Medaillon und zwei Schlie\u00dfen. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("rdial", "Das Lesezifferblatt", "F\u00fcnf Bl\u00e4tter Pergament f\u00e4cherf\u00f6rmig um den Stern von Ingenium wie die Bl\u00fctenbl\u00e4tter einer Rose, jedes in einem vergoldeten Rahmen mit einem Stein an der Spitze. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist."),
   ("rscroll", "Das Rollenwerk", "Eine Rolle zwischen zwei vergoldeten Walzen gewickelt, ihr Siegel mit dem Stern von Ingenium, \u00fcber Emailr\u00e4dern und dem gro\u00dfen Rad. Dr\u00fcck darauf, um zu sehen, wie weit das Lesen ist.")]),
}
for c, (st, of, hint, items) in LW.items():
    i = s.index('    %s: { key:' % c); j = s.index('movement: [', i); k = s.index('\n', j)
    s = s[:k] + '\n          step: "%s", of: "%s", lectorHint: "%s",' % (st, of, hint) + s[k:]
    WORDS[c] += items
# Adamas's list is headed with the holder, and its key names it (8.92)
HOLDW = {"en": ("The holder", "Choose the diamond's holder"), "fr": ("Le support", "Choisir le support du diamant"), "ht": ("Sip\\u00f2 a", "Chwazi sip\\u00f2 dyaman an"),
         "es": ("El soporte", "Elegir el soporte del diamante"), "pt": ("O suporte", "Escolher o suporte do diamante"), "it": ("Il sostegno", "Scegli il sostegno del diamante"),
         "nl": ("De houder", "Kies de houder van de diamant"), "de": ("Der Halter", "Den Halter des Diamanten w\\u00e4hlen")}
for c, (ti, ky) in HOLDW.items():
    i = s.index('    %s: { key:' % c); j = s.index('movement: [', i); k = s.index('\n', j)
    s = s[:k] + '\n          holdTitle: "%s", holdKey: "%s",' % (ti, ky) + s[k:]
once('H.panel.appendChild(mk("div", "ihx-ic-title", t("title")));', 'H.panel.appendChild(mk("div", "ihx-ic-title", t(PAGES[H.pg].kind === "holder" ? "holdTitle" : "title")));')
once('H.key.setAttribute("aria-label", t("key")); H.key.title = t("key");', 'var kw = PAGES[H.pg].kind === "holder" ? "holdKey" : "key"; H.key.setAttribute("aria-label", t(kw)); H.key.title = t(kw);')
once('H.panel.__k = key; H.panel.innerHTML = ""; H.panel.setAttribute("aria-label", t("key"));', 'H.panel.__k = key; H.panel.innerHTML = ""; H.panel.setAttribute("aria-label", t(kw));')
for c, items in WORDS.items():
    i = s.index('    %s: { key:' % c); j = s.index('movement: [', i); k = s.index('\n', j)
    s = s[:k] + ''.join('\n          %s: ["%s", "%s"],' % (iid, n, d) for iid, n, d in items) + s[k:]
assert "THREE." not in s.replace("var THREE = null;", ""), [l for l in s.split("\n") if "THREE." in l][:3]
open(p, "w", encoding="utf-8").write(s)
c = os.path.join(out, "ing_inst3d.css"); css = open(c, encoding="utf-8").read()
css += """
/* 27 December 2026: the approved pictures, in layers */
html body .ihx-i3-stage .iil-tilt{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:50% 50%;will-change:transform}
html body .ihx-i3-stage .iil-full,html body .ihx-i3-stage .iil-l,html body .ihx-i3-stage .iil-fx{position:absolute;left:0;top:0;transform-origin:0 0;pointer-events:none;user-select:none;-webkit-user-select:none;-webkit-user-drag:none;max-width:none}
html body .ihx-i3-stage .iil-glow{position:absolute;left:0;top:0;border-radius:50%;pointer-events:none;transform-origin:0 0;mix-blend-mode:screen;background:radial-gradient(circle,rgba(214,196,255,.8),rgba(176,148,255,.3) 42%,rgba(150,120,255,0) 70%)}
html body .ihx-i3-stage .iil-mark{background:radial-gradient(circle,rgba(226,210,255,.75),rgba(180,150,255,.32) 40%,rgba(150,120,255,0) 72%)}
html body .ihx-i3-stage .iil-sheen{position:absolute;inset:0;pointer-events:none;background:linear-gradient(112deg,rgba(255,255,255,0) 38%,rgba(255,255,255,.22) 50%,rgba(255,255,255,0) 62%);background-size:260% 260%;mix-blend-mode:soft-light;opacity:.9}
html body[data-theme=night] .ihx-i3-stage .iil-sheen{mix-blend-mode:screen;opacity:.35}
html body .ihx-i3-stage .iil-planet{z-index:3}
/* Adamas's holders: laid on the scene's canvas, beneath it; the pointer is the canvas's, handed on (modules/r292.js) */
html body .ihx-i3.ihx-i3-build:not(#ihx-z){position:absolute;z-index:auto;pointer-events:none;background:none !important;box-shadow:none !important;border:0 !important;transition:transform .55s cubic-bezier(.25,.8,.3,1)}
html body .ihx-i3.ihx-i3-build:not(#ihx-z) .ihx-i3-stage{position:absolute;inset:0;pointer-events:none !important}
html body .ihx-i3.ihx-i3-build:not(#ihx-z) .ihx-i3-say{display:none !important}
html body .ihx-i3.ihx-i3-build.down:not(#ihx-z){transform:scale(.99)}
html body[data-motion="minimal"] .ihx-i3.ihx-i3-build:not(#ihx-z){transition:none}
/* the holder's round key beside the diamond's own colours key (modules/r314.js), not over it */
html body #page-build section.skh > .ihx-ic-corner:not(#ihx-z){right:62px;top:13px}
/* Lector (9.11): the instrument in the place of the fan of documents, at the head's right as in the preview she approved (each design
   fitted to about 300 pixels, clear of the Library); the fan and its seal hidden beneath it; on a phone, as the fan was, none */
html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z),html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z) *{visibility:hidden !important;pointer-events:none !important}
html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){transform:none !important;width:300px !important;height:300px !important;right:30px !important;top:calc(50% - 150px) !important}
@media (max-width:1180px){html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){width:260px !important;height:260px !important;right:24px !important;top:calc(50% - 130px) !important}}
@media (max-width:980px){html body #page-lector section.skh.ihx-has-i3 > .skh-obj:not(#ihx-z){width:220px !important;height:220px !important;right:18px !important;top:calc(50% - 110px) !important}}
@media (max-width:760px){html body #page-lector section.skh > .ihx-i3:not(#ihx-z),html body #page-lector section.skh > .ihx-ic-corner:not(#ihx-z){display:none !important}}
"""
open(c, "w", encoding="utf-8").write(css)
# 9.18 (1 January 2027): every instrument in one gold, or every one in silver, with a key on each head (metal.py)
subprocess.run([sys.executable, os.path.join(HERE, "metal.py"), out], check=True)
print("port_inst_img.py: %s %d bytes, %s %d bytes" % (os.path.basename(p), len(s), os.path.basename(c), len(css)))
