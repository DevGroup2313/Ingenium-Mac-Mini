Ingenium 9.17 (1 January 2027): the other editions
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
  d0f8e4831b36883616272eea689a4f9392279d43cebdacf94d78f75271d4a5e0  ingenium_full.html (76253848 bytes)
  a8a7556d3bbf011c4abb411078456418836454bae0ed9f2679337fdaa84e87b1  ingenium_gift.html (71273831 bytes)
  967a74856d52938f6735910d0d312f4c9c9e0141a6f913b219fbd69a24fbbc48  ingenium_demo.html (71273831 bytes)
  3ff72c3af4a5891e97e76fda54d4dceacd21cb23db87220f3b4b6c36f80a95be  carried-ing-scene-babylon.txt (26514704 bytes)
  10625d8903e439ca89fef04818877d4e6aa46b82853c2f65b87e17c369341061  carried-ing-scene-citadelle.txt (1322381 bytes)
  4a38d013f4a11b9bf5c0220dd00beaad6cb0fff8509cef2668686617c7a6e6c0  carried-ing-scene-instruments.txt (12114962 bytes)
  647b08ddbe8d0bb3b281dd91af71c44ecb7106101c30b5492dce0af6e509de3d  carried-ing-scene-qsc-flowers.txt (1406779 bytes)
  695fdc0d30f3ec981afd3fbfe568625a8045047316661f4a6c84002fb5d57cf7  carried-wb-clavis-page.txt (26119116 bytes)

Each page whole, once the files beside it are back in their places (tools/get_editions.py does so):
  35db5c3c0d6d279b09936ac646ced2bae146198af584e4812456f8c5a7016582  whole:ingenium_full.html (117216014 bytes)
  92102b5f1ef0f92573a7a9d2d99ee150d3f48d35677120d65773e8c650775cad  whole:ingenium_gift.html (86117096 bytes)
  300235980c723af5b5685800a72d00eed14d75328f5ec2f23f8d7ee0dd8f5162  whole:ingenium_demo.html (86117096 bytes)
