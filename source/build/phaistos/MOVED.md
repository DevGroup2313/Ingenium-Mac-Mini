# Phaistos's build moved to its own repository (27 December 2026)

The owner's rule of 27 December 2026: "I want my apps to not have any dependencies on any other apps, not even the ones that I make.
Everything should always be optional and the apps be self sustained." The tools that made Phaistos (make_phaistos.py and everything
beside it: its looks, icons, renders, scenes, cities, What's new and purple guard) were here until that day. They are now in
Phaistos's own repository, DevGroup2313/Phaistos-Mac, in `source/make`, with Phaistos's notes on how it is built (`source/README.md`)
and its own checks (`source/rig`).

Phaistos is changed now by passes on its own page, in Phaistos-Mac's `source/passes`. Nothing of Phaistos is built from this
repository any more, and nothing here reads Phaistos's tools: Ingenium keeps its own copies of the three things it took from them
(three.js r128 for Opes's astrolabe, `vendor/three.min.js`; the Phi's layers for its app library's mark, `apps/phaistos_logo_layers.json`;
and the purple guard its Quiet Screen pictures are checked against, `thoughts/quiet_v3/no_purple.py`).
