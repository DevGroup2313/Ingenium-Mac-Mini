#!/usr/bin/env bash
# The checks run on each release page before it is pushed (7.72; the set the 7.71 release ran, two at a time: four at once makes false
# failures on this machine). Run from source/:  bash rig/release_checks.sh <out folder> [master|editions] [extra tests...]
#   master    the master page, served at http://127.0.0.1:8193/ingenium.html from the Mac mini repository's root
#   editions  the full, gift and demo editions beside it (editions/), after release.py editions
# Each line of <out folder>/results.txt is "<test> <its last line>"; the full output stays beside it.
set -u
OUT=${1:?out folder}; WHAT=${2:-master}; shift 2 || true; EXTRA=("$@")
mkdir -p "$OUT"; R="$OUT/results.txt"; : > "$R"
ROOT=$(cd .. && pwd); U=http://127.0.0.1:8193; PAGE="$ROOT/ingenium.html"
run(){ local name=$1; shift; timeout 1800 node "rig/$name.js" "$@" > "$OUT/$name${TAG:-}.txt" 2>&1; echo "$name${TAG:-} $(tail -1 "$OUT/$name${TAG:-}.txt")" >> "$R"; }
pair(){ "$@" & }
if [ "$WHAT" = master ]; then
  # 8.34: the page in the repository keeps her apps beside it (carried-*.txt); the tests that read the page as a file read it whole, as
  # the apps carry it (build/carried.py checks each file first), and the tests that open it served fetch the files as a browser does
  python3 build/carried.py whole "$PAGE" "$OUT/ingenium_whole.html" > "$OUT/whole.txt" 2>&1 && PAGE="$OUT/ingenium_whole.html" || { echo "carried.py could not make the page whole: $(tail -1 "$OUT/whole.txt")" >> "$R"; }
  run t_736_security "$U/ingenium.html" "$OUT/sec"   # alone: it measures the sign-in's timing
  run t_878_lib_parts "$U/ingenium.html" --carried   # 8.78: alone too (it keeps pages of 110 MB): apps over 96 MB kept in parts
  run t_888_rest_wakes "$U/ingenium.html" "$OUT/wakes"   # 8.88: alone too (it counts the page's wakes at rest): one rest rule for every timer
  for t in "${EXTRA[@]}"; do run "$t" "$U/ingenium.html" "$OUT/$t"; done
  pair run t_770_ask "$ROOT" "$OUT/ask"; run t_771_carried_folders "$U/ingenium.html"; wait
  pair run t_769_stage_kit "$PAGE"; run t_768_readable "$PAGE"; wait
  pair run t_767_scramble "$PAGE" --apps "$ROOT/source/build/apps/builtin" --cd; run t_760_app_sign "$U/ingenium.html" "$OUT/sign"; wait
  pair run t_762_sign_check "$U/ingenium.html" master; run t_763_owner_door "$U/ingenium.html" master; wait
  pair run t_626_guide "$U/ingenium.html" "$OUT/guide" master; run t_755_record "$U/ingenium.html"; wait
  pair run t_680_old_webview "$U/ingenium.html" "$OUT/old"; run t_765_clavis "$U/ingenium.html" "$OUT/clavis"; wait
  run t_891_words "$U/ingenium.html" --allow-740   # 8.91: nothing left in English in the seven languages (What is new, Home, Lector, Troubleshoot)
  run t_893_page "$U/ingenium.html" "$OUT/page893"   # 8.93: The page, the Author Studio's room for the page itself, by Day, by Night and in French
  run t_894_web "$U/ingenium.html" master   # 8.94: The web, its group of the side bar: the Browser and Clavis's key, just under Studio
  run t_895_opes_pace "$U/ingenium.html"   # 8.95: Opes's astrolabe draws in fewer frames while only seen, in its full share under the pointer
  run t_914_balls "$U/ingenium.html"   # 9.14: Mentes's turret holds a ball in each port with a model, in its colour; the heads' instruments come back whole
  run t_918_metal "$U/ingenium.html" "$OUT/metal" master   # 9.18: every instrument in one gold, and the key on each head that turns them all to silver
  TAG=_guest run t_918_metal "$U/ingenium.html" "$OUT/metal_guest" master guest   # 9.18: the same in another person's profile
else
  E="$ROOT/editions"; EU="$U/editions"
  pair run t_627_editions "$OUT/ed" master="$U/ingenium.html" full="$EU/ingenium_full.html" gift="$EU/ingenium_gift.html" demo="$EU/ingenium_demo.html"
  run t_745_owner_free full="$E/ingenium_full.html" gift="$E/ingenium_gift.html" demo="$E/ingenium_demo.html"; wait
  TAG=_full pair run t_746_no_apps "$EU/ingenium_full.html" "$OUT/na_full"; TAG=_gift run t_746_no_apps "$EU/ingenium_gift.html" "$OUT/na_gift"; wait
  TAG=_demo pair run t_746_no_apps "$EU/ingenium_demo.html" "$OUT/na_demo"; TAG=_guest run t_746_no_apps "$U/ingenium.html" "$OUT/na_guest" guest; wait
  TAG=_full pair run t_763_owner_door "$EU/ingenium_full.html" full; TAG=_gift run t_763_owner_door "$EU/ingenium_gift.html" gift; wait
  # t_767_scramble serves on port 8765: one at a time
  TAG=_full pair run t_767_scramble "$E/ingenium_full.html"; TAG=_gift run t_768_readable "$E/ingenium_gift.html" gift; wait
  TAG=_gift run t_767_scramble "$E/ingenium_gift.html"; TAG=_demo run t_767_scramble "$E/ingenium_demo.html"
  TAG=_gift pair run t_769_stage_kit "$E/ingenium_gift.html"; TAG=_gift run t_626_guide "$EU/ingenium_gift.html" "$OUT/guide_gift" gift; wait
  TAG=_gift pair run t_771_carried_folders "$U/ingenium.html" "$EU/ingenium_gift.html"; wait
  run t_783_full_trouble full="$EU/ingenium_full.html" master="$U/ingenium.html" "$OUT/full_trouble"   # 7.83: Troubleshoot in the full edition
  TAG=_gift run t_888_rest_wakes "$EU/ingenium_gift.html" "$OUT/wakes_gift"   # 8.88: alone; the edition Phaistos is made from
  TAG=_full pair run t_891_words "$EU/ingenium_full.html"; TAG=_gift run t_891_words "$EU/ingenium_gift.html"; wait   # 8.91
  TAG=_demo run t_891_words "$EU/ingenium_demo.html"
  TAG=_full pair run t_893_page "$EU/ingenium_full.html" "$OUT/page_full" absent; TAG=_gift run t_893_page "$EU/ingenium_gift.html" "$OUT/page_gift" absent; wait   # 8.93: the master's alone
  TAG=_demo run t_893_page "$EU/ingenium_demo.html" "$OUT/page_demo" absent
  TAG=_full pair run t_894_web "$EU/ingenium_full.html" master; TAG=_gift run t_894_web "$EU/ingenium_gift.html" noclavis; wait   # 8.94: the full
  TAG=_demo run t_894_web "$EU/ingenium_demo.html" noclavis   # edition's browser carries Clavis (8.24); the gift and the demo hold the Browser alone
  # 9.18: every instrument in one gold and the gold and silver key on each head, in every edition (her words: "FULL PARITY ACROSS THE
  # BUILDS AND EDITIONS"); each draws the heads, so one at a time
  TAG=_full run t_918_metal "$EU/ingenium_full.html" "$OUT/metal_full" full; TAG=_gift run t_918_metal "$EU/ingenium_gift.html" "$OUT/metal_gift" gift
  TAG=_demo run t_918_metal "$EU/ingenium_demo.html" "$OUT/metal_demo" demo
fi
cat "$R"
