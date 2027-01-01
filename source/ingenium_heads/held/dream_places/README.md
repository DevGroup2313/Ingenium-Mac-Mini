# The dream places behind the page heads (held, not in the app)

Made 27 December 2026 for Ingenium 8.96, never built into a page. Kept here so that the work is not lost (the owner's words, 31
December 2026: "I want you to merge your held builds with the other session's latest works so that I don't lose that work as well").

## What it was

The owner's words (27 December 2026): "The Mentes page and the rest of Ingenium's other pages' 3D header cards also needs its own
background landscapes", and of the directions offered: "I want to see them all as options for me to choose from the same as Phaistos."
The first direction was the dream places of the Quiet Screen: Velaris, the elven valley, Numenor and La Citadelle, each behind a head
by Day and by Night. `preview_27_december.jpg` is the preview she approved that day ("I approve of the previews, please build them into
the app"): by Night the Quiet Screen's own night over each place; by Day each place's daylight picture under Ingenium's pearl and
lavender sky, softened very slightly behind the words (as Phaistos's heads are), with a close shadow to each letter, white by Day and
navy by Night, and no veil.

The plan for the page: each head's landscape in a layer behind its words and its instrument; the water below the waterline moving a
little (drawn ten times a second, only while the head is seen, never at rest or with Minimal motion); the scene leaning a little away
from the pointer; a key in the head's top right corner, in the well that already holds the instrument's key (as on Phaistos's heads),
opening the list of places and None; the choice kept for each page in the app's state. Vesta was to keep its pool and stand a place
on its far shore.

## Why it is held

Two days later (29 December 2026) another session gave each page head a place of its own from the Quiet Screen (9.05), and the
owner's words were: "The Memoria page looks bad ... The backgrounds for Ingenium look hideous and only somewhat palatable on Night
mode." 9.07 took them away; since then each head has had a scene made for it and shown to her first (Concordia before the Roman
Forum, Mentes before Alexandria, Lector before Ephesus, Vocatio before Delphi in preparation), and her list of 29 December reads "own
3D landscape for every page head except Opes, Vesta, Home, Adamas". So these places go into the app only if she asks for them again,
for example as further choices beside each page's own scene.

## How to make the pictures again

    python3 compose_day.py ../../../build/thoughts/quiet_v3/lands OUT      (the four places by Day, 2160 by 996 points)

The Night pictures were taken from the Quiet Screen itself, at the head's proportions (1440 by 664 at one and a half times the points),
each place chosen in turn, the screen's keys and lamp hidden. Numenor has its own daylight picture since 9.05 (rendered on GitHub's
machines with the other ancient cities), which `compose_day.py` reads like the others.
