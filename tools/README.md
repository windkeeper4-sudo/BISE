# Tools

Paths inside the scripts point at the working folders used when they were written
(`/home/claude/...`); change them at the top of each script before running.

## watercolour/ — the painted scene layers
Uses the code-drawing skill's `watercolor` library (numpy + Pillow).
- `paint.py` — Var1 landform layers (bluffs, dusk and night hills) painted from the vector paths, as WebP.
- `swap.py` — swaps the paintings into Var1's SVG scene, keeping ids and the nested lighthouse groups.
  Running `build_scene.py` again regenerates the vector scene and undoes this; run `paint.py` and `swap.py` after it.
- `lh.py` — Var1's two lighthouses in watercolour (lamp windows, glow and beam stay vector).
- `var3_watercolour.py` — Var3 ridgeline strata (desktop and phone), dark ground, cover strip, headland rock and lighthouse.

## figma-sync/ — keeping the Redo Figma variants in step with the live sites
1. Serve the repo locally: `python3 -m http.server 8765 --bind 127.0.0.1`.
2. Fonts: the pages load Google Fonts, which headless Chrome may not reach. Put the TTFs from the
   google/fonts repo (ofl/inter, spacegrotesk, jetbrainsmono, atkinsonhyperlegible, gabarito,
   instrumentsans, caveat, librecaslondisplay, sourceserif4) next to `fonts.css`; `cap.py` serves them.
3. `python3 cap.py Var1 both` (and Var2, Var3): for each desktop section and phone screen, a render with
   the text hidden plus every text block's position and styles. `story.py` adds Var1's scroll-story frames.
4. `python3 gen.py <Var> desktop|phone-screens|phone-chrome …` writes a Figma plugin script that rebuilds
   the frame: a locked render rectangle with editable text on top (see the usage line in the script).
5. Upload the renders into the render rectangles with Figma's upload_assets, posting each file with `up.sh`.
