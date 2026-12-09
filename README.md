# The Moving Bluff · Chapter 3, A century of retreat (Variant A2 "Solstice")

Interpretive website prototype for the Block Island Southeast Lighthouse (BISE), for South Fork Wind / Ørsted, prepared with AECOM.
This build is Chapter 3 in design Variant A2, taken from the Figma "Redo" file (frames **Variant A2d** for desktop and **Variant A2m** for phone).

## What's here
- `Var1/index.html` is the Var1 home page (paper-and-sunset look); its chapters are `chapter-1.html`, `chapter-2.html` and `chapter-3.html`. `Var1/chapter-3.html` (with `Var1/styles.css`, `Var1/app.js`, `Var1/vendor/`): Chapter 3. On desktop a pinned scene (sunset to dusk to night over the bluff, the ocean and the lighthouse) plays as you scroll, then the chapter slides up over it. Phones (760 px wide and under) get 15 screens, one per swipe, and the first five swipes bring on the night.
- `styles.css`, `app.js`: the page and its behaviour.
- `vendor/`: GSAP 3.12.5 and ScrollTrigger (GreenSock standard no-charge license), bundled so the page doesn't depend on a CDN.
- `tools/build_scene.py`: generates the scene artwork (original) and writes it into `Var1/chapter-3.html` between the `<!--SCENE-->` markers. Edit the art there, then run `python3 tools/build_scene.py`.
- `images/`: hero and phone-cover backgrounds (sunset-tinted c.1890 photo), HAER photos 24 and 25, and five crops of HAER sheet 3 for the survey stepper.

## How it behaves
- **Scroll story (desktop):** about 5,200 px of scroll drive one timeline, scrubbed with a 2-second lag. The coast sinks away in depth, a piece of the edge in front of the lighthouse slumps, gulls cross, the sun sets into the sea and swells, dark swells rise, a flock bursts out of the sun, then the night sky rises with stars, a falling star, the lighthouse beam, and in the end the light rolls back from the edge in three legs. Three captions mark 1875, the 1990s and 1993. The nav turns to glass after 140 px, and the chapter sections rise in as they arrive.
- **Phone:** the same scene sits behind the first five screens; swiping from the cover to "The average" moves it from sunset to night.
- **Run the century:** a canvas illustration in section 02 starts when it scrolls into view. The edge at the property's southwest corner retreats in slumps from 1875 to 1988 (the totals at 1909, 1950 and 1988 are the measured ones; the individual slumps are illustrative), then the lighthouse rolls back for 1993. Run again restarts it; it pauses off screen.
- **Timeline:** the year rolls like an odometer, the rail fills to a reading line 55% down the screen, and each card lights as it reaches it.
- **Survey by survey:** tabs for 1875, 1909, 1950, 1988 and All edges. The plan crossfades in 200 ms. Arrow keys, Home and End move between tabs.
- **Phone:** one screen per swipe. The ← → buttons and the keyboard arrows move one screen, and the counter, section name and progress bar update. With large text, a screen scrolls down inside itself and shows "More below ↓".
- **Motion:** one easing everywhere, cubic-bezier(0.22, 1, 0.36, 1). Buttons scale to 0.97 when pressed.
- **Reduced motion:** section rise-ins, the beam sweep, star twinkle and the gulls' flapping are off, and Run the century shows its finished frame. The scene still follows the scroll, because the reader is driving it. Crossfades and press feedback stay.

## Run it
Open `Var1/index.html` (home) through any static server, for example `python3 -m http.server`, or publish with GitHub Pages: Settings → Pages → Deploy from a branch → `main` / root.
Fonts (Space Grotesk, Inter, JetBrains Mono, Atkinson Hyperlegible) load from Google Fonts.

## Known gaps
- New caption wording to confirm: "Three hundred feet from the edge.", "Then just fifty-five.", "So the light was moved.", the timeline heading "A century, survey by survey." and its intro line, and the timeline card lines.
- Credit: the scroll choreography follows the Solstice / Dusk Valley parallax demo from instalanding.ai (after isladjan); the artwork itself is original.
- The HAER sheet 3 crops are soft. They need the high-resolution LOC scan (record ri0392, sheet 00003a).
- Check the rights notes for HAER photos 24 and 25 (Mansfield Collection copies) before public use.
- "Continue to chapter 04" and "← Chapter 02" point to placeholders until those chapters exist.
- The phone screens repeat the desktop copy in shorter form, so copy edits need to be made in both places in `Var1/chapter-3.html`.

## Layout of the site

- `/` shows a 404 page. Each design variant lives in its own folder: `Var1` (A2 "Solstice"), `Var2` (Dd), `Var3` (Fd; the earlier Bd version was removed).
- `Var3/index.html` is the Var3 home page (from Figma "Home — Desktop · Var3 · Unslop" and its phone storyboard); its chapters are `chapter-1.html`, `chapter-2.html` and `chapter-3.html`. "The Moving Bluff" in the top left of every Var3 page links back to the home page.
- `Var2/index.html` is the Var2 home page (from Figma "Home — Desktop · Var2"); its chapters are `chapter-1.html`, `chapter-2.html` and `chapter-3.html`, and the logo on every Var2 page links home. The home page has no phone screens yet, so phones get the desktop layout.
- `images/` is shared by every variant (referenced as `../images/`).
