# The Moving Bluff · Chapter 3, A century of retreat (Variant A2 "Solstice")

Interpretive website prototype for the Block Island Southeast Lighthouse (BISE), for South Fork Wind / Ørsted, prepared with AECOM.
This build is Chapter 3 in design Variant A2, taken from the Figma "Redo" file (frames **Variant A2d** for desktop and **Variant A2m** for phone).

## What's here
- `index.html`: the chapter. Desktop and tablet get one long page; phones (760 px wide and under) get 15 screens, one per swipe.
- `styles.css`, `app.js`: no build step and no dependencies.
- `images/`: hero and phone-cover backgrounds (sunset-tinted c.1890 photo), HAER photos 24 and 25, and five crops of HAER sheet 3 for the survey stepper.

## How it behaves
- **Hero:** as you scroll through the first screen, the sunset tints toward night. It stops once you're past the hero.
- **Survey by survey:** tabs for 1875, 1909, 1950, 1988 and All edges. The plan crossfades in 200 ms. Arrow keys, Home and End move between tabs.
- **Phone:** one screen per swipe. The ← → buttons and the keyboard arrows move one screen, and the counter, section name and progress bar update. With large text, a screen scrolls down inside itself and shows "More below ↓".
- **Motion:** one easing everywhere, cubic-bezier(0.22, 1, 0.36, 1). Buttons scale to 0.97 when pressed.
- **Reduced motion:** the scroll tint is dropped. Crossfades and press feedback stay.

## Run it
Open `index.html` through any static server, for example `python3 -m http.server`, or publish with GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root.
Fonts (Space Grotesk, Inter, JetBrains Mono, Atkinson Hyperlegible) load from Google Fonts.

## Known gaps
- The HAER sheet 3 crops are soft. They need the high-resolution LOC scan (record ri0392, sheet 00003a).
- Check the rights notes for HAER photos 24 and 25 (Mansfield Collection copies) before public use.
- "Continue to chapter 04" and "← Chapter 02" point to placeholders until those chapters exist.
- The phone screens repeat the desktop copy in shorter form, so copy edits need to be made in both places in `index.html`.
