# Rosetta Hieroglyph Supplement

Rosetta Hieroglyph Supplement is an open-source (SIL OFL 1.1) companion font for the 18 rare Rosetta Stone hieroglyphic signs missing from Noto Sans Egyptian Hieroglyphs (v2.002). It is not a full standalone font of all 1,071 Gardiner signs; it is drawn at the stroke weight and metrics of Noto Sans Egyptian Hieroglyphs so the two can be mixed in running text.

- **15 signs** from Unicode's *Egyptian Hieroglyphs Extended-A* block (U+13460–143FF), at their standard code points.
- **3 signs** that no Unicode version encodes (A310, A6H, I42), in the Private Use Area at U+E000–E002. **That assignment is this project's own and is not a standard.** Text that uses them is only meaningful together with this font.

This is **not** an official Google or Noto font, and the Noto project has not reviewed or endorsed it. "Noto-weight" describes what it was built to match; the family name is *Rosetta Hieroglyph Supplement*.

Licence: [SIL Open Font License 1.1](OFL.txt), no Reserved Font Name.

## Use

Put the supplement after Noto in your font stack, limited to its 18 code points:

```css
@font-face {
  font-family: "Rosetta Hieroglyph Supplement";
  src: url("RosettaHieroglyphSupplement-Regular.woff2") format("woff2");
  unicode-range: U+13641, U+13643, U+1364C, U+136D4, U+13C82, U+13D26, U+13E24, U+13E7D,
                 U+13EE0, U+13F9D, U+13FA5, U+14095, U+140B5, U+140C6, U+140FF, U+E000-E002;
}
.hiero { font-family: "Noto Sans Egyptian Hieroglyphs", "Rosetta Hieroglyph Supplement"; }
```

Live use: [hieroglyph-operators.pages.dev](https://hieroglyph-operators.pages.dev/) (Rosetta reading pages, quadrat pages and Larson-shell figures).

The font has no OpenType layout (no GSUB/GPOS); quadrat composition with the Unicode format controls (U+13430–1345F) is left to the renderer, as with Noto.

## Signs

Descriptions are Unikemet `kEH_Desc` (Unicode 18.0; code points are identical in 16.0 and 17.0). "TEI refs" counts `<g ref>` in the Rosetta Stone Online TEI/EpiDoc v1.1, with stone lines (x+n). "Werning 2017" is the frequency and include decision in D. A. Werning, *Non-Unicode Characters on the Rosetta Stone* (2017). "Form checked against" is the drawing the outline was compared with; no outline was traced from it.

| code | code point | block | Unicode description | TEI refs | Werning 2017 | form checked against |
|---|---|---|---|---|---|---|
| A50A | U+1364C | Ext-A | Man, without beard, short hair/wig, seated on a block throne, no arms visible. | 1 (x+8) | 1x, yes | Unicode 18.0 chart |
| A51A | U+13641 | Ext-A | God, with long-curved beard and long wig, seated on a block throne, both arms extended forwards, forearms horizontal, one above another, holding a flagellum (S45). | 1 (x+8) | 1x, yes | Unicode 18.0 chart |
| A51B | U+13643 | Ext-A | Man, with short straight beard, seated on a block throne, without visible arms, with a flagellum (S45) and crook, opening inwards (S38) on his knee. | 1 (x+8) | 1x, optional | Unicode 18.0 chart |
| Aa5A | U+14095 | Ext-A | A part of the steering gear of ships, with the lines horizontal and vertical. | 3 (x+4 ×2, x+9) | 2x, yes | Unicode 18.0 chart |
| B1A | U+136D4 | Ext-A | Woman, seated, both knees up, with covered legs and arms, with long hair, holding a payrus stem (M013) or flower vertically. | 3 (x+5, x+7 ×2) | 2x or 3x, shape always unclear: no, B1A(?) | Unicode 18.0 chart |
| G7D | U+13C82 | Ext-A | A falcon (G5) with a flagellum (S45) on its shoulder, on top of a standard used for the carrying of religious symbols with the vertical stick at the far side (R92A). | 1 (x+10) | 1x, yes | Unicode 18.0 chart |
| H31 | U+13D26 | Ext-A | The leg of a bird, as if drawn towards the body. | 3 (x+10, x+11, x+12) | 3x, yes | Unicode 18.0 chart |
| M138 | U+13E7D | Ext-A | A clump of three papyrus stems with flowering details (M138B), with two buds bent down. | 1 (x+5) | 1x, yes | Unicode 18.0 chart |
| M64 | U+13E24 | Ext-A | no Unicode description | 1 (x+7) | unidentified (cf. M64, M64A) | Unicode 18.0 chart |
| N8A | U+13EE0 | Ext-A | The sun, with three beams of sunlight coming from it, resembling lines of triangles. | 2 (x+9, x+10) | 2x, yes | Unicode 18.0 chart |
| O153C | U+13FA5 | Ext-A | A shrine, seen from the side, with a downward sloping roof, with an uraeus at the front of the roof (O18A), with a horizontal line over it. | 6 (x+8 ×3, x+9 ×2, x+13) | 8x, yes | Unicode 18.0 chart |
| O18A | U+13F9D | Ext-A | A shrine, seen from the side, with a downward sloping roof, with an uraeus at the front of the roof. | 1 (x+3) | 1x, yes | Unicode 18.0 chart |
| Q28A | U+140B5 | Ext-A | A wide cup (W10), with three feathers (H6) inside it, angling forwards. | 1 (x+7) | 1x, yes | Unicode 18.0 chart |
| Q7A | U+140C6 | Ext-A | A brazier resembling a wide cup (W10), with a flame rising from it, flame angling towards the front. | 1 (x+11) | 1x, yes | Unicode 18.0 chart |
| R45 | U+140FF | Ext-A | A cobra (Naja haje), standing up, with expanded hood (uraeus) (I64), connected at the base of a cloth wound on a pole, an emblem of divinity (R8). | 3 (x+5) | 3x, yes | Unicode 18.0 chart |
| A310 | U+E000 | PUA | unencoded | 2 (x+6, x+7) | 2x, yes | Werning 2017 table (JSesh/Hieroglyphica drawing) |
| A6H | U+E001 | PUA | unencoded | 1 (x+5) | 1x, optional | Werning 2017 table (JSesh/Hieroglyphica drawing) |
| I42 | U+E002 | PUA | unencoded | 2 (x+9, adjacent) | 2x, yes | Werning 2017 table (JSesh/Hieroglyphica drawing) |

Full per-glyph data (Hieroglyphica / IFAO numbers, UCD function, notes): [`glyphs.json`](glyphs.json).

## Metrics

Copied from Noto Sans Egyptian Hieroglyphs v2.002 so mixed runs share line boxes and a baseline:

| | value |
|---|---|
| unitsPerEm | 1000 |
| hhea ascent / descent / lineGap | 1324 / −326 / 0 |
| OS/2 typo ascender / descender / lineGap | 1324 / −326 / 0 |
| OS/2 win ascent / descent | 1324 / 326 |
| fsSelection USE_TYPO_METRICS | set |
| side bearings | 49 ± 1 |
| outline stroke | 20 units (H31 19.9) |

Signs that sit below the baseline in Noto's equivalents sit there here too (floors −19 to −260, e.g. O18A and O153C at −260 like Noto O18).

## Caveats (please read before citing)

- **M64 (U+13E24)** is the weakest identification. Unicode gives it no description or function, Werning 2017 classes the stone sign as "unidentified (cf. M64, M64A)", and NewGardiner has no glyph for it. The outline follows the Unicode chart glyph only.
- **B1A**: the RSO TEI uses it three times, but Werning 2017 notes the stone shape is always unclear. UCD and RSO also differ on its function (ṯ vs kꜣ / sḫm); the form is unaffected.
- **M138**: UCD says Upper Egypt (šmꜥ.w); RSO reads Lower Egypt (mḥ.w). Unicode 18.0's description cites a variant M138B.
- **A310, A6H, I42** rest on a single drawing tradition: the JSesh/Hieroglyphica drawing as reproduced in Werning 2017. That is one source, not independent confirmation. *Hieroglyphica* (Grimal, Hallof, van der Plas, 2nd ed. 2000) was **not** consulted in print, and **no sign was matched to a photograph of the stone**. Corrections from anyone who has checked the stone or the print sign list are welcome.
- **N8A** keeps Noto N8's inner dot in the sun disc for consistency in running text; the Unicode chart disc is plain.
- The RSO TEI spells one Aa5A reference `#Aa5a` and declares O153C with `xml:id="O153B"`; both are the signs encoded here (U+14095 and U+13FA5). JSesh's O153B is a different sign.
- Not included, though they occur in the RSO TEI: A296B (U+13666), M8A (U+13E30), M36A (U+13EA8), and the unencoded R2B and U49.

## Provenance and licence hygiene

- Every outline is original, drawn from scratch as code and exported as closed, filled Bézier paths (`svg/`), then compiled by `build_font.py`.
- Reference images (Unicode chart cells, Werning 2017 crops, JSesh renders) were used only to check forms side by side. **None of them is in this repository**, and no JSesh SVG was traced or copied.
- Sources for the sign data: The Unicode Standard 18.0, Egyptian Hieroglyphs Extended-A chart and Unikemet.txt; WG2 N5240 / L2/23-181 (Suignard ed., with Anderson, Dils, Grotenhuis, Gülden, Nederhof, Polis, Richmond, Rosmorduc, Werning); D. A. Werning et al., *The Rosetta Stone*, TEI/EpiDoc v1.1 (Rosetta Stone Online, CC BY-SA 4.0); D. A. Werning, *Non-Unicode Characters on the Rosetta Stone* (OSF, 2017).

## Build

```sh
python3 -m pip install fonttools brotli
python3 build_font.py          # writes fonts/*.ttf and fonts/*.woff2 and verifies them
```

The build is reproducible (fixed `head` timestamps): the same `svg/` gives byte-identical fonts. `build_font.py` checks that all 18 code points are in the cmap (format 4 and format 12), that every glyph has contours, sane bounds inside its advance, and the Noto metrics above.

## Version

0.1 (2026-12-12): first release, 18 signs.
