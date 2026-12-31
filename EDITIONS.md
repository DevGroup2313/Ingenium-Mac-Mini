# Ingenium's editions

Every build of Ingenium is made into every edition below, in the same session (the working rule "Every edition follows every build", CLAUDE.md). The release that makes a build writes each row's new build here. A row marked behind or waiting is not done.

| Edition | Where it lives | Devices | Build | Made by | Checked by |
| --- | --- | --- | --- | --- | --- |
| Master (the owner's own) | `ingenium.html` in Ingenium-Mac-Mini, Ingenium-Mac-Intel, Ingenium-HPWindows and Ingenium-Android-fire, and each one's Releases | Mac (Apple silicon and Intel), Windows, iPhone and iPad, Fire and Android | 9.11 (30 December 2026) | `source/build/release.py` bump, page and main, then each repository's build | `source/rig/` tests; every Releases file downloads |
| Full | `editions/ingenium_full.html`; `Ingenium-Full-Setup.exe` on Ingenium-HPWindows' Releases | page; Windows | 9.11 | `release.py editions`; the Windows build's `tools/get_editions.py` | its fingerprint in the master page's slot |
| Gift | `editions/ingenium_gift.html`; `Ingenium-Gift-Setup.exe` | page; Windows | 9.11 | as above | as above |
| Demo | `editions/ingenium_demo.html`; `Ingenium-Demo-Setup.exe` | page; Windows | 9.11 | as above | as above |
| Full, Gift and Demo for Mac, iPhone and iPad, Fire and Android | not made yet | Mac, iPhone and iPad, Fire and Android | behind | to be added to those repositories' builds, as the Windows build does | each Releases file downloads |
| The committee demo carried by The Offline Project (copy IN-YMBQY5) | Offline-project-forest `apps/ingenium.html` and `without-inkwell/apps/ingenium.html` (each with the hall's shim) | (inside The Offline Project) | 9.11 (its build 8, 31 December 2026) | `source/build/committee/make_committee.py` on `editions/ingenium_demo.html` (the owner's words, 31 December 2026: "Make committee demos"; previews approved), then copied in as its own step | The Offline Project's checks (its build, its shim, its storage in its own corner, its copy code) |
