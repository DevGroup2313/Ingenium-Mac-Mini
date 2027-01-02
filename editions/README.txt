Ingenium 9.18 (1 January 2027): the other editions
==================================================

Each page is the whole app, with its largest parts kept in files beside it (carried-*.txt: Clavis in the
full edition's browser, the street of Babylon, the instruments' pictures, the Quiet Screen's visits), as the
master page keeps its own (9.17). Served with its files by any web server, a page works as it is, fetching
each file the first time it is wanted, checked against the length and fingerprint the page names. The apps
put every file back in its place when they build (tools/get_editions.py, tools/carried.py whole). Every
edition carries the heads, the instruments and the places the master edition carries; what it leaves out is
only what is the owner's alone. They are built from the same sources as the master edition
(source/build/editions.py says what each holds), by:  python3 source/build/release.py editions

ingenium_full.html   The full edition (for a person close to you).
                     Home, Chat, Code, Folders, Memoria, Focus, Models, Blend, Lector, the Career Studio, Build,
                     Fabrica, the five apps (Tabula, Abacus, Imago, Scriba, Fontes), the Guide, Custodia and Settings.
                     Not in it: renaming Ingenium, the owner's key, the Author Studio, any of the owner's other
                     apps (Carpe Diem, The Forge, Inkwell) or their information, and any of the owner's personal
                     information or Lector's recipe.

ingenium_gift.html   The public editions (the public, participants, friends and family).
ingenium_demo.html   Home, Chat, Code, Folders, Memoria, Focus, Models, Blend, Build, the Guide, Custodia and Settings.
                     Nothing else: no five apps, no Fabrica, Lector, Career Studio or Author Studio, no renaming, no
                     owner's key, none of the owner's other apps named. The two differ only in the name each stores
                     its data under, so a gift copy and a demo copy at one address never share a store.

Every edition keeps the copyright line and the licence (LICENCE.txt).

Fingerprints (SHA-256). A copy whose fingerprint differs is not the owner's release:
  02d17d5a74744470d86210cfb9d30b69286c3ceeaf71d17661b4055f2ee9571a  ingenium_full.html (81285565 bytes)
  feef79005598514505203615bbb7685d181e67d9ae7db447d2addcc530c27430  ingenium_gift.html (73955809 bytes)
  f30110ce51a4f6170347a901a9807195e7b7c6aedc660424eb53c380a3bc3fdb  ingenium_demo.html (73955809 bytes)
  3ff72c3af4a5891e97e76fda54d4dceacd21cb23db87220f3b4b6c36f80a95be  carried-ing-scene-babylon.txt (26514704 bytes)
  10625d8903e439ca89fef04818877d4e6aa46b82853c2f65b87e17c369341061  carried-ing-scene-citadelle.txt (1322381 bytes)
  e645bf8009e3b6cb04cfa5fcda04a42c8ab8484c24b6222b08816e5e5f24ff08  carried-ing-scene-instruments-silver.txt (11641978 bytes)
  4e1992e06894276b17040cb7ff990d862c1a47e73bae3bdf9175e949091f44ac  carried-ing-scene-instruments.txt (13556838 bytes)
  647b08ddbe8d0bb3b281dd91af71c44ecb7106101c30b5492dce0af6e509de3d  carried-ing-scene-qsc-flowers.txt (1406779 bytes)
  695fdc0d30f3ec981afd3fbfe568625a8045047316661f4a6c84002fb5d57cf7  carried-wb-clavis-page.txt (26119116 bytes)

Each page whole, once the files beside it are back in their places (tools/get_editions.py does so):
  4814529553565ea58436d7aaaff8910c91c8024322091783f6f82c13ec523a9d  whole:ingenium_full.html (135331342 bytes)
  57070258683a1fd6f1e288e6ddeec5dee89bf8c0f118fdb15f64a8a1206ebc10  whole:ingenium_gift.html (101882685 bytes)
  c911204f77b6db2c608c09854e9288a9d83966e9becb0898c90518fe2b29c3c1  whole:ingenium_demo.html (101882685 bytes)
