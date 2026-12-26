/* Urbs · the city's words in the eight languages of the apps that carry it (Ingenium 8.91, Phaistos 3.86).
   A plain script set before the city's data, so that the veil, the keys and the hints read in the app's language from the
   first frame, while the city's files are still being read; the city's code (urbs.js) asks it for the rest: the steps
   while the city opens, the names of its places and the lines under them, and the line under its still picture.
   The language comes from the app that opens the city (STREET_EMBED.lang, set by the app's Babylon module), else from
   ?lang= in the address, else from the browser; any other language reads in English.
   "**" marks the words of a hint drawn bold. The place names follow the apps' own What's new lines on the city. */
(function () {
  'use strict';
  var T = {
    en: {
      name: 'Babylon', sub: 'The city by the Euphrates', back: 'Back', places: 'Places',
      day: 'Day', night: 'Night', dayNight: 'Day or Night',
      canvas: 'The city of Babylon, live. Drag to look round; walk with W A S D or the arrow keys; click the ground to walk there.',
      alt: 'Babylon by the Euphrates, its blue gate and its great tower',
      hintMouse: '**Drag** to look round · **W A S D** or the **arrows** to walk, **Shift** to go faster · **click** the ground to walk there · **wheel** to come closer',
      hintTouch: '**Drag** to look round · the **pad** to walk · **tap** the ground to walk there · **pinch** to come closer',
      opening: 'Opening the city', streets: 'Reading the streets', palms: 'Reading the palms',
      brick: 'Laying the brick and the plaster', walls: 'Raising the walls', paving: 'Paving the streets',
      lighting: 'Lighting the city', ready: 'Ready',
      lost: 'The live city stopped on this device, so its picture is shown.',
      none: 'This device cannot draw the live city, so its picture is shown.',
      p_gate: 'The Ishtar Gate', p_gate_line: 'Blue glazed brick, its bulls and dragons',
      p_way: 'The Processional Way', p_way_line: 'The road of the New Year procession',
      p_river: 'The river and the quay', p_river_line: 'The Euphrates, its boats and its walk',
      p_palm: 'The hanging gardens', p_palm_line: 'Terraces of trees, as later writers tell',
      p_tower: 'The great tower', p_tower_line: 'Etemenanki, the temple tower'
    },
    fr: {
      name: 'Babylone', sub: 'La ville au bord de l\u2019Euphrate', back: 'Retour', places: 'Lieux',
      day: 'Jour', night: 'Nuit', dayNight: 'Jour ou nuit',
      canvas: 'La ville de Babylone, en direct. Faites glisser pour regarder autour de vous\u00a0; marchez avec W A S D ou les fl\u00e8ches\u00a0; cliquez sur le sol pour y aller.',
      alt: 'Babylone au bord de l\u2019Euphrate, sa porte bleue et sa grande tour',
      hintMouse: '**Faites glisser** pour regarder autour de vous \u00b7 **W A S D** ou les **fl\u00e8ches** pour marcher, **Maj** pour aller plus vite \u00b7 **cliquez** sur le sol pour y aller \u00b7 **molette** pour vous rapprocher',
      hintTouch: '**Faites glisser** pour regarder autour de vous \u00b7 le **pav\u00e9** pour marcher \u00b7 **touchez** le sol pour y aller \u00b7 **pincez** pour vous rapprocher',
      opening: 'La ville s\u2019ouvre', streets: 'Lecture des rues', palms: 'Lecture des palmiers',
      brick: 'Pose de la brique et de l\u2019enduit', walls: '\u00c9l\u00e9vation des murs', paving: 'Pavage des rues',
      lighting: '\u00c9clairage de la ville', ready: 'Pr\u00eate',
      lost: 'La ville en direct s\u2019est arr\u00eat\u00e9e sur cet appareil\u00a0; son image est donc affich\u00e9e.',
      none: 'Cet appareil ne peut pas dessiner la ville en direct\u00a0; son image est donc affich\u00e9e.',
      p_gate: 'La porte d\u2019Ishtar', p_gate_line: 'Brique bleue \u00e9maill\u00e9e, ses taureaux et ses dragons',
      p_way: 'La Voie processionnelle', p_way_line: 'La route de la procession du Nouvel An',
      p_river: 'Le fleuve et le quai', p_river_line: 'L\u2019Euphrate, ses bateaux et sa promenade',
      p_palm: 'Les jardins suspendus', p_palm_line: 'Des terrasses d\u2019arbres, selon des auteurs plus tardifs',
      p_tower: 'La grande tour', p_tower_line: 'L\u2019Etemenanki, la tour du temple'
    },
    ht: {
      name: 'Babil\u00f2n', sub: 'Vil la bò larivy\u00e8 Efrat', back: 'Retounen', places: 'Kote yo',
      day: 'Jou', night: 'Lannwit', dayNight: 'Jou oswa lannwit',
      canvas: 'Vil Babil\u00f2n nan, an dir\u00e8k. Trennen pou gade toupatou; mache ak W A S D oswa fl\u00e8ch yo; klike sou t\u00e8 a pou w ale la.',
      alt: 'Babil\u00f2n b\u00f2 larivy\u00e8 Efrat, p\u00f2t ble li ak gwo tou li',
      hintMouse: '**Trennen** pou gade toupatou \u00b7 **W A S D** oswa **fl\u00e8ch** yo pou mache, **Shift** pou ale pi vit \u00b7 **klike** sou t\u00e8 a pou w ale la \u00b7 **wou** sourit la pou w pwoche',
      hintTouch: '**Trennen** pou gade toupatou \u00b7 **pad** la pou mache \u00b7 **tape** sou t\u00e8 a pou w ale la \u00b7 **pense** pou w pwoche',
      opening: 'Vil la ap louvri', streets: 'Y ap li lari yo', palms: 'Y ap li pye palmis yo',
      brick: 'Y ap poze brik yo ak kouch lacho a', walls: 'Y ap monte miray yo', paving: 'Y ap pave lari yo',
      lighting: 'Y ap limen vil la', ready: 'Pare',
      lost: 'Vil an dir\u00e8k la kanpe sou apar\u00e8y sa a, kidonk yo montre foto li.',
      none: 'Apar\u00e8y sa a pa ka desine vil an dir\u00e8k la, kidonk yo montre foto li.',
      p_gate: 'P\u00f2t Ishtar la', p_gate_line: 'Brik ble emaye, towo ak dragon li yo',
      p_way: 'Wout Pwosesyon an', p_way_line: 'Wout pwosesyon f\u00e8t Nouv\u00e8l Ane a',
      p_river: 'Rivy\u00e8 a ak waf la', p_river_line: 'Larivy\u00e8 Efrat, bato li yo ak pwomnad li',
      p_palm: 'Jaden sispandi yo', p_palm_line: 'Teras pye bwa, jan ekriven ki vin apre yo rakonte l',
      p_tower: 'Gwo tou a', p_tower_line: 'Etemenanki, tou tanp lan'
    },
    es: {
      name: 'Babilonia', sub: 'La ciudad junto al \u00c9ufrates', back: 'Atr\u00e1s', places: 'Lugares',
      day: 'D\u00eda', night: 'Noche', dayNight: 'D\u00eda o noche',
      canvas: 'La ciudad de Babilonia, en directo. Arrastra para mirar alrededor; camina con W A S D o las flechas; haz clic en el suelo para ir all\u00ed.',
      alt: 'Babilonia junto al \u00c9ufrates, su puerta azul y su gran torre',
      hintMouse: '**Arrastra** para mirar alrededor \u00b7 **W A S D** o las **flechas** para caminar, **May\u00fas** para ir m\u00e1s r\u00e1pido \u00b7 **haz clic** en el suelo para ir all\u00ed \u00b7 **rueda** para acercarte',
      hintTouch: '**Arrastra** para mirar alrededor \u00b7 el **mando** para caminar \u00b7 **toca** el suelo para ir all\u00ed \u00b7 **pellizca** para acercarte',
      opening: 'Abriendo la ciudad', streets: 'Leyendo las calles', palms: 'Leyendo las palmeras',
      brick: 'Colocando el ladrillo y el enlucido', walls: 'Levantando las murallas', paving: 'Pavimentando las calles',
      lighting: 'Iluminando la ciudad', ready: 'Lista',
      lost: 'La ciudad en directo se detuvo en este dispositivo, as\u00ed que se muestra su imagen.',
      none: 'Este dispositivo no puede dibujar la ciudad en directo, as\u00ed que se muestra su imagen.',
      p_gate: 'La puerta de Ishtar', p_gate_line: 'Ladrillo azul vidriado, sus toros y dragones',
      p_way: 'La V\u00eda Procesional', p_way_line: 'El camino de la procesi\u00f3n del A\u00f1o Nuevo',
      p_river: 'El r\u00edo y el muelle', p_river_line: 'El \u00c9ufrates, sus barcas y su paseo',
      p_palm: 'Los jardines colgantes', p_palm_line: 'Terrazas de \u00e1rboles, seg\u00fan cuentan autores posteriores',
      p_tower: 'La gran torre', p_tower_line: 'El Etemenanki, la torre del templo'
    },
    pt: {
      name: 'Babil\u00f4nia', sub: 'A cidade \u00e0 beira do Eufrates', back: 'Voltar', places: 'Lugares',
      day: 'Dia', night: 'Noite', dayNight: 'Dia ou noite',
      canvas: 'A cidade da Babil\u00f4nia, ao vivo. Arraste para olhar ao redor; ande com W A S D ou as setas; clique no ch\u00e3o para ir at\u00e9 l\u00e1.',
      alt: 'A Babil\u00f4nia \u00e0 beira do Eufrates, seu port\u00e3o azul e sua grande torre',
      hintMouse: '**Arraste** para olhar ao redor \u00b7 **W A S D** ou as **setas** para andar, **Shift** para ir mais r\u00e1pido \u00b7 **clique** no ch\u00e3o para ir at\u00e9 l\u00e1 \u00b7 **roda do mouse** para chegar mais perto',
      hintTouch: '**Arraste** para olhar ao redor \u00b7 o **controle** para andar \u00b7 **toque** no ch\u00e3o para ir at\u00e9 l\u00e1 \u00b7 **movimento de pin\u00e7a** para chegar mais perto',
      opening: 'Abrindo a cidade', streets: 'Lendo as ruas', palms: 'Lendo as palmeiras',
      brick: 'Assentando o tijolo e o reboco', walls: 'Erguendo as muralhas', paving: 'Pavimentando as ruas',
      lighting: 'Iluminando a cidade', ready: 'Pronta',
      lost: 'A cidade ao vivo parou neste dispositivo, por isso aparece a imagem dela.',
      none: 'Este dispositivo n\u00e3o consegue desenhar a cidade ao vivo, por isso aparece a imagem dela.',
      p_gate: 'O Port\u00e3o de Ishtar', p_gate_line: 'Tijolo azul vitrificado, seus touros e drag\u00f5es',
      p_way: 'A Via Processional', p_way_line: 'O caminho da prociss\u00e3o do Ano-Novo',
      p_river: 'O rio e o cais', p_river_line: 'O Eufrates, seus barcos e seu passeio',
      p_palm: 'Os jardins suspensos', p_palm_line: 'Terra\u00e7os de \u00e1rvores, como contam autores posteriores',
      p_tower: 'A grande torre', p_tower_line: 'O Etemenanki, a torre do templo'
    },
    it: {
      name: 'Babilonia', sub: 'La citt\u00e0 sull\u2019Eufrate', back: 'Indietro', places: 'Luoghi',
      day: 'Giorno', night: 'Notte', dayNight: 'Giorno o notte',
      canvas: 'La citt\u00e0 di Babilonia, dal vivo. Trascina per guardarti intorno; cammina con W A S D o le frecce; fai clic sul terreno per andarci.',
      alt: 'Babilonia sull\u2019Eufrate, la sua porta blu e la sua grande torre',
      hintMouse: '**Trascina** per guardarti intorno \u00b7 **W A S D** o le **frecce** per camminare, **Maiusc** per andare pi\u00f9 veloce \u00b7 **fai clic** sul terreno per andarci \u00b7 **rotellina** per avvicinarti',
      hintTouch: '**Trascina** per guardarti intorno \u00b7 il **pad** per camminare \u00b7 **tocca** il terreno per andarci \u00b7 **pizzica** per avvicinarti',
      opening: 'Apertura della citt\u00e0', streets: 'Lettura delle strade', palms: 'Lettura delle palme',
      brick: 'Posa del mattone e dell\u2019intonaco', walls: 'Innalzamento delle mura', paving: 'Lastricatura delle strade',
      lighting: 'Illuminazione della citt\u00e0', ready: 'Pronta',
      lost: 'La citt\u00e0 dal vivo si \u00e8 fermata su questo dispositivo, quindi se ne mostra l\u2019immagine.',
      none: 'Questo dispositivo non pu\u00f2 disegnare la citt\u00e0 dal vivo, quindi se ne mostra l\u2019immagine.',
      p_gate: 'La porta di Ishtar', p_gate_line: 'Mattoni blu invetriati, i suoi tori e draghi',
      p_way: 'La Via Processionale', p_way_line: 'La strada della processione del Capodanno',
      p_river: 'Il fiume e la banchina', p_river_line: 'L\u2019Eufrate, le sue barche e la sua passeggiata',
      p_palm: 'I giardini pensili', p_palm_line: 'Terrazze di alberi, come narrano autori pi\u00f9 tardi',
      p_tower: 'La grande torre', p_tower_line: 'L\u2019Etemenanki, la torre del tempio'
    },
    nl: {
      name: 'Babylon', sub: 'De stad aan de Eufraat', back: 'Terug', places: 'Plekken',
      day: 'Dag', night: 'Nacht', dayNight: 'Dag of nacht',
      canvas: 'De stad Babylon, live. Sleep om rond te kijken; loop met W A S D of de pijltoetsen; klik op de grond om erheen te lopen.',
      alt: 'Babylon aan de Eufraat, zijn blauwe poort en zijn grote toren',
      hintMouse: '**Sleep** om rond te kijken \u00b7 **W A S D** of de **pijltjes** om te lopen, **Shift** om sneller te gaan \u00b7 **klik** op de grond om erheen te lopen \u00b7 **scrollwiel** om dichterbij te komen',
      hintTouch: '**Sleep** om rond te kijken \u00b7 het **pad** om te lopen \u00b7 **tik** op de grond om erheen te lopen \u00b7 **knijp** om dichterbij te komen',
      opening: 'De stad wordt geopend', streets: 'De straten worden gelezen', palms: 'De palmen worden gelezen',
      brick: 'Baksteen en pleister worden gelegd', walls: 'De muren worden opgetrokken', paving: 'De straten worden geplaveid',
      lighting: 'De stad wordt verlicht', ready: 'Klaar',
      lost: 'De live stad is op dit apparaat gestopt, dus wordt haar afbeelding getoond.',
      none: 'Dit apparaat kan de live stad niet tekenen, dus wordt haar afbeelding getoond.',
      p_gate: 'De Isjtarpoort', p_gate_line: 'Blauw geglazuurde baksteen, haar stieren en draken',
      p_way: 'De Processieweg', p_way_line: 'De weg van de nieuwjaarsprocessie',
      p_river: 'De rivier en de kade', p_river_line: 'De Eufraat, zijn boten en zijn wandelweg',
      p_palm: 'De hangende tuinen', p_palm_line: 'Terrassen met bomen, zoals latere schrijvers vertellen',
      p_tower: 'De grote toren', p_tower_line: 'De Etemenanki, de tempeltoren'
    },
    de: {
      name: 'Babylon', sub: 'Die Stadt am Euphrat', back: 'Zur\u00fcck', places: 'Orte',
      day: 'Tag', night: 'Nacht', dayNight: 'Tag oder Nacht',
      canvas: 'Die Stadt Babylon, live. Ziehen, um dich umzusehen; mit W A S D oder den Pfeiltasten gehen; auf den Boden klicken, um dorthin zu gehen.',
      alt: 'Babylon am Euphrat, sein blaues Tor und sein gro\u00dfer Turm',
      hintMouse: '**Ziehen**, um dich umzusehen \u00b7 **W A S D** oder die **Pfeiltasten** zum Gehen, **Umschalt** f\u00fcr schneller \u00b7 **klicke** auf den Boden, um dorthin zu gehen \u00b7 **Mausrad**, um n\u00e4her zu kommen',
      hintTouch: '**Ziehen**, um dich umzusehen \u00b7 das **Steuerfeld** zum Gehen \u00b7 **tippe** auf den Boden, um dorthin zu gehen \u00b7 **zwei Finger** auseinanderziehen, um n\u00e4her zu kommen',
      opening: 'Die Stadt wird ge\u00f6ffnet', streets: 'Die Stra\u00dfen werden gelesen', palms: 'Die Palmen werden gelesen',
      brick: 'Ziegel und Putz werden gelegt', walls: 'Die Mauern werden errichtet', paving: 'Die Stra\u00dfen werden gepflastert',
      lighting: 'Die Stadt wird beleuchtet', ready: 'Bereit',
      lost: 'Die Live-Stadt hat auf diesem Ger\u00e4t angehalten, deshalb wird ihr Bild gezeigt.',
      none: 'Dieses Ger\u00e4t kann die Live-Stadt nicht zeichnen, deshalb wird ihr Bild gezeigt.',
      p_gate: 'Das Ischtar-Tor', p_gate_line: 'Blau glasierte Ziegel, seine Stiere und Drachen',
      p_way: 'Die Prozessionsstra\u00dfe', p_way_line: 'Der Weg der Neujahrsprozession',
      p_river: 'Der Fluss und der Kai', p_river_line: 'Der Euphrat, seine Boote und sein Uferweg',
      p_palm: 'Die H\u00e4ngenden G\u00e4rten', p_palm_line: 'Terrassen voller B\u00e4ume, wie sp\u00e4tere Autoren erz\u00e4hlen',
      p_tower: 'Der gro\u00dfe Turm', p_tower_line: 'Etemenanki, der Tempelturm'
    }
  };

  function pick() {
    var c = '';
    try {
      var E = window.STREET_EMBED;
      c = (E && typeof E === 'object' && E.lang) || new URLSearchParams(location.search).get('lang') || navigator.language || '';
    } catch (e) { c = ''; }
    c = String(c).toLowerCase().slice(0, 2);
    return Object.prototype.hasOwnProperty.call(T, c) ? c : 'en';
  }
  var lang = pick(), W = T[lang];
  function t(k) { return Object.prototype.hasOwnProperty.call(W, k) ? W[k] : (T.en[k] || ''); }

  function $(id) { return document.getElementById(id); }
  /* a hint: its words as text, the ones between "**" bold (no markup is read from the table) */
  function hintInto(el, s) {
    while (el.firstChild) el.removeChild(el.firstChild);
    var parts = String(s).split('**');
    for (var i = 0; i < parts.length; i++) {
      if (!parts[i]) continue;
      if (i % 2) { var b = document.createElement('b'); b.textContent = parts[i]; el.appendChild(b); }
      else el.appendChild(document.createTextNode(parts[i]));
    }
  }
  function apply() {
    document.documentElement.lang = lang;
    document.title = t('name');
    var c = $('urbs'); if (c) c.setAttribute('aria-label', t('canvas'));
    var box = document.querySelector('#veil .box');
    if (box) {
      var h = box.querySelector('h1'), p = box.querySelector('p');
      if (h) h.textContent = t('name');
      if (p) p.textContent = t('sub');
    }
    var st = $('stage'); if (st) st.textContent = t('opening');
    var im = $('still-img'); if (im) im.alt = t('alt');
    var kb = $('k-back'), sp = kb && kb.querySelector('span'); if (sp) sp.textContent = t('back');
    var kp = $('k-places');
    if (kp) for (var n = kp.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && /\S/.test(n.nodeValue)) { n.nodeValue = t('places'); break; }
    var g = document.querySelector('.look[role=group]'); if (g) g.setAttribute('aria-label', t('dayNight'));
    var kd = $('k-day'); if (kd) { kd.setAttribute('aria-label', t('day')); kd.title = t('day'); }
    var kn = $('k-night'); if (kn) { kn.setAttribute('aria-label', t('night')); kn.title = t('night'); }
    var hm = document.querySelector('#hint .mouse'); if (hm) hintInto(hm, t('hintMouse'));
    var ht = document.querySelector('#hint .touchy'); if (ht) hintInto(ht, t('hintTouch'));
  }
  try { apply(); } catch (e) { /* the city still opens, in English */ }
  window.URBS_WORDS = { lang: lang, t: t, langs: Object.keys(T) };
})();
