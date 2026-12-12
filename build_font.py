#!/usr/bin/env python3
"""Build Rosetta Hieroglyph Supplement (TTF + WOFF2) from the original SVG outlines in svg/.

Reproducible: same inputs -> byte-identical outputs (fixed head.created/modified, no timestamps).
Coordinate convention of the SVGs: units = font units, UPM 1000, font_y = 1000 - svg_y
(baseline at svg y = 1000; ink below the baseline lies at svg y > 1000).

Usage:  python3 build_font.py [--svg svg] [--out fonts] [--glyphs glyphs.json]
Needs:  fontTools >= 4.40, brotli (for WOFF2).
"""
import argparse
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FAMILY = 'Rosetta Hieroglyph Supplement'
PS_NAME = 'RosettaHieroglyphSupplement-Regular'
VERSION = '0.1'
FIXED_TIME = 0x00000000E5A1F000   # fixed head timestamps for reproducible builds (2026-12-12)

# Vertical metrics copied from Noto Sans Egyptian Hieroglyphs v2.002 so mixed runs share line boxes.
UPM, ASC, DESC = 1000, 1324, -326

OFL_NOTICE = ('This Font Software is licensed under the SIL Open Font License, Version 1.1. '
              'This license is available with a FAQ at: https://openfontlicense.org')
COPYRIGHT = 'Copyright 2026 The Rosetta Hieroglyph Supplement Project Authors (https://github.com/crimsonflower420/rosetta-hieroglyphic-supplement)'
DESCRIPTION = ('A Noto-weight companion for Egyptian hieroglyphs: 18 signs of the Rosetta Stone hieroglyphic text that '
               'Noto Sans Egyptian Hieroglyphs v2.002 does not draw (15 Unicode Extended-A, 3 unencoded in Private Use). '
               'Not affiliated with or endorsed by Google or the Noto project.')


def svg_glyphs(svg_dir):
    out = []
    for p in sorted(svg_dir.glob('*.svg')):
        root = ET.parse(p).getroot()
        a = {k[5:]: v for k, v in root.attrib.items() if k.startswith('data-')}
        cp = int(a['codepoint'].replace('U+', ''), 16)
        paths = [el.attrib['d'] for el in root.iter() if el.tag.endswith('path')]
        for el in root.iter():
            if el.tag.endswith('path') and el.attrib.get('fill-rule', 'nonzero') != 'nonzero':
                sys.exit(f'{p.name}: only nonzero fill is supported')
        out.append({'code': a['code'], 'cp': cp, 'adv': int(a['advance']), 'paths': paths, 'file': p.name})
    return out


def signed_area(contour):
    pts = [pt for op, args in contour for pt in args]
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) / 2


def draw_glyph(g, glyphset_stub=None):
    """SVG cubic paths -> y-flipped recording -> clockwise-outer TrueType quadratic glyph."""
    rec = RecordingPen()
    tp = TransformPen(rec, (1, 0, 0, -1, 0, 1000))       # font_y = 1000 - svg_y
    for d in g['paths']:
        parse_path(d, tp)
    # split into contours and check orientation of the largest one (the outer ink)
    contours, cur = [], []
    for op, args in rec.value:
        cur.append((op, args))
        if op in ('closePath', 'endPath'):
            contours.append(cur); cur = []
    if cur:
        sys.exit(f"{g['code']}: open contour")
    biggest = max(contours, key=lambda c: abs(signed_area(c)))
    # TrueType wants outer contours clockwise (negative signed area in y-up coordinates)
    reverse = signed_area(biggest) > 0
    ttpen = TTGlyphPen(None)
    target = ReverseContourPen(ttpen) if reverse else ttpen
    q = Cu2QuPen(target, max_err=0.5, reverse_direction=False, all_quadratic=True)
    rec.replay(q)
    return ttpen.glyph(), len(contours)


def notdef():
    pen = TTGlyphPen(None)
    # hollow box, Noto's advance 600
    for (x0, y0, x1, y1), cw in (((50, 0, 550, 900), True), ((100, 50, 500, 850), False)):
        pts = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)] if cw else [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()
    return pen.glyph()


def glyph_name(cp):
    return f'uni{cp:04X}' if cp <= 0xFFFF else f'u{cp:05X}'


def build(svg_dir, out_dir, glyphs_json):
    gl = svg_glyphs(svg_dir)
    meta = json.loads(glyphs_json.read_text()) if glyphs_json and glyphs_json.exists() else None
    if meta:
        want = {m['code']: int(m['codepoint'].replace('U+', ''), 16) for m in meta['glyphs']}
        have = {g['code']: g['cp'] for g in gl}
        if want != have:
            sys.exit(f'glyphs.json and svg/ disagree: {sorted(set(want.items()) ^ set(have.items()))}')
    order = ['.notdef', 'space'] + [glyph_name(g['cp']) for g in gl]
    glyf = {'.notdef': notdef(), 'space': TTGlyphPen(None).glyph()}
    hm = {'.notdef': (600, 50), 'space': (244, 0)}
    cmap = {0x20: 'space'}
    for g in gl:
        n = glyph_name(g['cp'])
        glyf[n], _ = draw_glyph(g)
        cmap[g['cp']] = n
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyf)
    gt = fb.font['glyf']
    for g in gl:
        n = glyph_name(g['cp'])
        gt[n].recalcBounds(gt)
        hm[n] = (g['adv'], gt[n].xMin)
    fb.setupHorizontalMetrics(hm)
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC, lineGap=0)
    fb.setupNameTable({
        'copyright': COPYRIGHT,
        'familyName': FAMILY,
        'styleName': 'Regular',
        'uniqueFontIdentifier': f'{VERSION};NONE;{PS_NAME}',
        'fullName': f'{FAMILY} Regular',
        'version': f'Version {VERSION}',
        'psName': PS_NAME,
        'manufacturer': 'Rosetta Hieroglyph Supplement Project Authors',
        'designer': 'Rosetta Hieroglyph Supplement Project Authors',
        'description': DESCRIPTION,
        'vendorURL': 'https://github.com/crimsonflower420/rosetta-hieroglyphic-supplement',
        'licenseDescription': OFL_NOTICE,
        'licenseInfoURL': 'https://openfontlicense.org',
    }, mac=False)
    fb.setupOS2(
        version=4, usWeightClass=400, usWidthClass=5, fsType=0, achVendID='NONE',
        sTypoAscender=ASC, sTypoDescender=DESC, sTypoLineGap=0,
        usWinAscent=ASC, usWinDescent=-DESC,
        fsSelection=(1 << 6) | (1 << 7),           # REGULAR | USE_TYPO_METRICS
        sxHeight=536, sCapHeight=900, usDefaultChar=0, usBreakChar=32,
        ulUnicodeRange1=(1 << 0) | (1 << 31), ulUnicodeRange2=(1 << 25) | (1 << 28),  # bits 0/31 Basic Latin; 57 non-Plane-0; 60 Private Use
        ulCodePageRange1=1,
        yStrikeoutSize=50, yStrikeoutPosition=322,
    )
    fb.setupPost(underlinePosition=-100, underlineThickness=50, keepGlyphNames=True)
    f = fb.font
    f['head'].fontRevision = float(VERSION)
    f['head'].created = f['head'].modified = FIXED_TIME
    f['head'].flags |= (1 << 3)                       # integer ppem scaling, as Noto
    f['OS/2'].recalcAvgCharWidth(f)
    out_dir.mkdir(parents=True, exist_ok=True)
    ttf = out_dir / 'RosettaHieroglyphSupplement-Regular.ttf'
    f.save(ttf)
    w = TTFont(ttf, recalcTimestamp=False); w.flavor = 'woff2'
    w2 = out_dir / 'RosettaHieroglyphSupplement-Regular.woff2'
    w.save(w2)
    return ttf, w2, gl


def verify(ttf_path, gl):
    errs = []
    for path in ttf_path:
        f = TTFont(path)
        cm = f.getBestCmap(); gs = f.getGlyphSet()
        tabs = {(t.platformID, t.platEncID, t.format) for t in f['cmap'].tables}
        if (3, 1, 4) not in tabs or (3, 10, 12) not in tabs:
            errs.append(f'{path.name}: cmap needs (3,1,4) and (3,10,12), has {sorted(tabs)}')
        h, o = f['hhea'], f['OS/2']
        exp = dict(upm=1000, hasc=ASC, hdesc=DESC, hgap=0, tasc=ASC, tdesc=DESC, tgap=0, wasc=ASC, wdesc=-DESC, typo=True)
        got = dict(upm=f['head'].unitsPerEm, hasc=h.ascent, hdesc=h.descent, hgap=h.lineGap, tasc=o.sTypoAscender,
                   tdesc=o.sTypoDescender, tgap=o.sTypoLineGap, wasc=o.usWinAscent, wdesc=o.usWinDescent,
                   typo=bool(o.fsSelection & (1 << 7)))
        if exp != got:
            errs.append(f'{path.name}: metrics {got} != {exp}')
        for g in gl:
            n = cm.get(g['cp'])
            if n is None:
                errs.append(f"{path.name}: U+{g['cp']:04X} ({g['code']}) not in cmap"); continue
            glyph = f['glyf'][n]
            if glyph.numberOfContours <= 0:
                errs.append(f"{path.name}: {g['code']} has no contours"); continue
            bp = BoundsPen(gs); gs[n].draw(bp)
            x0, y0, x1, y1 = bp.bounds
            if not (0 < x0 < x1 <= g['adv'] and y0 < y1):
                errs.append(f"{path.name}: {g['code']} bad bounds {bp.bounds} adv {g['adv']}")
            if gs[n].width != g['adv']:
                errs.append(f"{path.name}: {g['code']} advance {gs[n].width} != {g['adv']}")
    return errs


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--svg', default=str(HERE / 'svg'))
    ap.add_argument('--out', default=str(HERE / 'fonts'))
    ap.add_argument('--glyphs', default=str(HERE / 'glyphs.json'))
    a = ap.parse_args()
    ttf, w2, gl = build(Path(a.svg), Path(a.out), Path(a.glyphs))
    errs = verify([ttf, w2], gl)
    for e in errs:
        print('FAIL', e)
    print(f'{ttf.name} {ttf.stat().st_size} B, {w2.name} {w2.stat().st_size} B, {len(gl)} signs + .notdef + space;',
          'verify OK' if not errs else f'{len(errs)} errors')
    sys.exit(1 if errs else 0)
