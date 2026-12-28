# Design direction

## Visual thesis

The site tells a fable. The logo is a place: two stone Fs at first light, an
elder and a child in the doorway, a seam of light. The rest of the page follows
the form of a book: seven chapters, the last carrying a line of Tamil wisdom, a moral, and an
unwritten next chapter. It opens at night and ends by day. Green-black and ivory,
with gold for one thing at a time; each business picture then returns to its own colours.

## Audience and emotional objective

Prospective founders, leadership teams and collaborators who value strategic
clarity but reject interchangeable agency language. The site should feel
confident, thoughtful, intelligent and slightly unexpected.

## Layout and responsive behavior

One continuous editorial page. Desktop uses wide asymmetry and oversized type;
mobile preserves the reading order and transforms the visual motif into a
smaller atmospheric composition.

## Typography

System Bodoni 72 on Apple devices; self-hosted Bodoni Moda (12 KB, OFL)
elsewhere. System sans-serif for text. Seven sizes, all named in `:root`
(`--t-small` to `--t-monument`), and one spacing scale (`--s1` to `--s8`).
Labels are in sentence case, not capitals.

## Color

- Green-black `#08130d`, ivory `#f3eee2`, white `#f7f3ea`, muted `#a9b0a2`
- Gold `#dda94f` and the metal gradient `--metal`: one thing per scene, on dark only
- Leaf `#1f5238`: the accent on ivory, where gold is hard to read
- The foundation's photograph is never recoloured

## Motion

One idea carries all motion: light through a seam.

- Prologue (`prologue.js`): the stone mark lit like a doorway, scrolled frame by frame
  (`assets/film/wide`, 119 frames, 2.3 MB; one picture in `assets/film/tall` for phones).
  One WebGL shader blends frames and keeps rays, water and mist alive.
- Gold mark (`gold.js`): scroll locks the two halves; a slider moves the light. 60 pictures, loaded on approach.
- Page changes: a seam of gold light crosses the screen.
  The elder and child stand for the fable: a story handed from old to young.
  Scroll carries the visitor through the seam into the page.
- Chapters open from a horizontal seam, then turn from grey to full colour.
- Avvaiyar's line is lit word by word.
- Reduced motion, data saver, no WebGL and no script all show a still of the same scene and
  every line of text. Slow graphics get a lower resolution, not fewer frames.
- No cursor effects.

## Logo

"The lock" (source: `brand/v16`). On this site it is ivory or black, never
champagne, so the site keeps its own palette. It is the setting of the prologue,
the symbol in the header and the full lockup in the footer.

## Chapters

One behaviour, seven compositions: film (Enkanter), a typed line becoming a bill
(FableERP), horizon (Open Horizon), notebook page (OpenClass), one figure turning
from grey to orange (Afield), clay meeting metal (Kota Jewels), and the verse with
the photograph it explains (the foundation). The foundation stays last: its line
leads into the moral.

## Draft mode

Anything invented carries `data-sample` and a visible "Sample" tag. It exists
only while `<html data-draft>` is set on a page. Remove `data-draft` from all six
pages before going live and every sample disappears.

## Anti-patterns

No stock metrics, testimonials, decorative gradients, rounded card grids,
generic agency claims, or repeated feature tiles.

## Evidence and approvals

This is a rapid concept implementation. Client facts, services, email, links,
portfolio, and positioning require confirmation before production use.
