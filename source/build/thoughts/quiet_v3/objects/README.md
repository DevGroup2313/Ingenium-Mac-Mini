# What floats in the middle of the water (Quiet Screen 4.5)

Her words (18 December 2026): "I would like to see another object instead of the lantern in the middle of the water, I even
want to see it without anything in the middle as well on the Quiet Screen page, the lantern sometimes just feels in the way."

The panel's Water section now asks what is in the middle: the Lantern, a Water lily, a Glass float, a Paper boat, or Nothing.
Each thing was modelled here in Blender 4.5 LTS from nothing (no outside model), and drawn by Day and by Night with its
reflection. None of them glows: the breathing guide is then a ring spreading over the water at each out breath, drawn a
little deeper than with the lantern, and by Night catching a little of the sky's light on its crest.

* Water lily: four pads with a thin red rim; one flower open by Day and closed by Night, and a bud.
* Glass float: a hand blown green glass ball with a wobble in its shape and a seal, in a net of rope.
* Paper boat: a folded paper boat with its creases, a little crumpled, wet along its waterline, a little translucent.

## Making them

    blender -b -P make_objects.py -- <render_dir> lily,float,boat 128 768
    python3 -I embed_objects.py <render_dir> ../quiet_screen.html

`make_objects.py` renders each thing by Day and by Night from the screen's eye, above and below the water (the part below the
water is drawn as the reflection's source), and finds its waterline: 64 heights across the picture. `embed_objects.py` puts
the pictures, as WebP with their transparency, into the screen's block `qsc-ob-data`, with each thing's own measures: its
size against the lantern (s), how it rocks, dips when pressed, sinks under the pointer and how the water laps at it, and how
bright it is drawn by Day, by Night and at the blue hour.

The files here (`*_d.webp`, `*_n.webp`, `*_dr.webp`, `*_nr.webp` and `*.json`) are exactly what the screen carries;
`python3 -I embed_objects.py . ../quiet_screen.html` puts them back byte for byte. `composite.py` lays a thing and its
reflection together as the screen does, for a check without the screen.
