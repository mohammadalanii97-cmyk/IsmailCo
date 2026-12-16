"""Build the redrawn Ismailco logo as SVG (text converted to paths).
Usage: python3 build_logo.py FONT_TTF OUT_DIR
Font: Questrial (SIL Open Font License), close to the original lettering."""
import sys, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

font = TTFont(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
gs = font.getGlyphSet(); cmap = font.getBestCmap()
cap = font["OS/2"].sCapHeight or 700

def text_path(s, x, baseline, cap_h, width, track):
    """Glyphs scaled to cap_h tall, then narrowed or widened to fill width with a fixed gap."""
    k = cap_h / cap
    adv = [gs[cmap[ord(c)]].width * k for c in s]
    kx = (width - track * (len(s) - 1)) / sum(adv)
    pen = SVGPathPen(gs); cx = x
    for c, a in zip(s, adv):
        gs[cmap[ord(c)]].draw(TransformPen(pen, (k * kx, 0, 0, -k, cx, baseline)))
        cx += a * kx + track
    return pen.getCommands()

ismail = text_path("ISMAIL", 53, 47, 21, 81, 1.2)
co = text_path("CO", 135.5, 47, 21, 42.5, 1.2)
medical = text_path("MEDICAL CO.", 53.5, 60.5, 8, 81, 0.9)

S_PATH = ("M44.5,23 C42.5,16.5 37.5,14.5 31.5,14.5 C24,14.5 19.5,19.5 19.5,26 "
          "C19.5,34 26,37 32,39.8 C38.5,42.8 43.2,46.5 43.2,53.5 "
          "C43.2,61 37,65 28.5,65 C19,65 11.5,61.5 7.5,54")

def svg(mode):
    white = mode == "white"
    red1, red2 = ("#FFFFFF", "#FFFFFF") if white else ("#E8212E", "#A8161D")
    text_fill = "#FFFFFF" if white else "url(#steel)"
    red_text = "#FFFFFF" if white else "#C8202A"
    icon_only = mode == "icon"
    vb = "0 0 52 75" if icon_only else "0 0 180 75"
    glass = "#D4555B" if white else "url(#glass)"
    liquid = "rgba(255,255,255,0.55)" if white else "url(#liquid)"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">',
      '<defs>',
      f'<linearGradient id="red" gradientUnits="userSpaceOnUse" x1="5" y1="5" x2="48" y2="68"><stop offset="0" stop-color="{red1}"/><stop offset="1" stop-color="{red2}"/></linearGradient>',
      '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4B4D52"/><stop offset=".55" stop-color="#1D1E21"/><stop offset="1" stop-color="#45474C"/></linearGradient>',
      '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9C9CB"/><stop offset=".45" stop-color="#FFFFFF"/><stop offset="1" stop-color="#B5B5B8"/></linearGradient>',
      '<linearGradient id="liquid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8212E" stop-opacity=".55"/><stop offset="1" stop-color="#B3161F" stop-opacity=".85"/></linearGradient>',
      '</defs>',
      # the S first: its tail runs behind the tube, as in the original logo
      f'<path d="{S_PATH}" fill="none" stroke="url(#red)" stroke-width="7.4"/>',
      '<circle cx="7.5" cy="54" r="3.7" fill="url(#red)"/>',
      # test tube (the I) in front of the S: glass body, red liquid in the upper part, rim
      f'<path d="M4.6,12.5 H11.4 V53 A3.4,3.4 0 0 1 4.6,53 Z" fill="{glass}" stroke="{"#FFFFFF" if white else "#A9A9AC"}" stroke-width=".45"/>',
      f'<rect x="4.6" y="12.5" width="6.8" height="17.5" fill="{liquid}"/>',
      f'<rect x="1" y="10.6" width="14.2" height="2.1" rx=".5" fill="url(#red)"/>',
      # bubbles rising from the tube
      f'<circle cx="9.6" cy="4.6" r="1.9" fill="url(#red)"/>',
      f'<circle cx="6.4" cy="9" r=".8" fill="url(#red)"/>',
      f'<circle cx="8.4" cy="16.5" r=".9" fill="{"#FFFFFF" if white else "#FFFFFF"}" fill-opacity=".8"/>',
      f'<circle cx="7.3" cy="22" r=".7" fill="#FFFFFF" fill-opacity=".7"/>',
    ]
    if not icon_only:
        parts += [
          f'<path d="{ismail}" fill="{text_fill}" stroke="{text_fill}" stroke-width=".55" stroke-linejoin="round"/>',
          f'<path d="{co}" fill="{red_text}" stroke="{red_text}" stroke-width=".55" stroke-linejoin="round"/>',
          f'<path d="{medical}" fill="{red_text}" stroke="{red_text}" stroke-width=".25"/>',
        ]
    parts.append('</svg>')
    return "\n".join(parts)

for mode, name in [("color", "ismailco-logo.svg"), ("white", "ismailco-logo-white.svg"), ("icon", "ismailco-icon.svg")]:
    (out / name).write_text(svg(mode))
    print(out / name)
