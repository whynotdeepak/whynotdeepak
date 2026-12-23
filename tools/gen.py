#!/usr/bin/env python3
# Header card for Deepak's GitHub profile. SMIL typewriter (reveal + caret in
# sync), REC top-left, audio-equalizer on the right. Monochrome + REC-red.
import math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

import base64
FONTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
def font_face(family, fname, weight=None):
    b64 = base64.b64encode(open(os.path.join(FONTDIR, fname), "rb").read()).decode()
    w = f"font-weight:{weight};" if weight else ""
    return (f"@font-face{{font-family:'{family}';{w}font-style:normal;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
FACES = (font_face("InterEmbed", "inter-700.subset.woff2", 700)
         + font_face("GeistMonoEmbed", "geist-mono-500.subset.woff2"))
SANS = "'InterEmbed',ui-sans-serif,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif"
MONO = "'GeistMonoEmbed',ui-monospace,SFMono-Regular,Menlo,monospace"

BG="#0b0b0c"; BORDER="#1c1c1f"; WHITE="#f5f5f3"; GREY="#6e6e73"; DIM="#9a9aa0"; RED="#ff453a"
W,H = 1000,220
SX,SY,FS = 44,164,20
CW = FS*0.60
CYCLE = 16.0
N = 4

lines = [
    "i film the founders you don't know yet.",
    "i build my own tools with ai. not a dev.",
    "2x cafe founder. one cloud kitchen.",
    "trying to learn what vibe coding is all about.",
]

def nums(vals):  # join numbers compactly
    return ";".join(f"{v:.4g}" for v in vals)

# ---- SMIL typewriter ----
clipdefs=[]; textels=[]; caretels=[]
for i,txt in enumerate(lines):
    n=len(txt); full=n*CW
    s=i*0.25
    r=s+1.3/CYCLE        # reveal end
    hd=s+3.5/CYCLE       # hold end
    e=s+4.0/CYCLE        # window end
    # width keytimes/values
    if i==0:
        kt=[0, r, hd, e, 1];           wv=[full,full,full,0,0]; xv=[SX+full,SX+full,SX+full,SX,SX]; gt=[0,hd,e,1]; gv=[1,1,0,0]
        # width starts revealing from 0 at t0 -> use reveal from 0
        kt=[0, r, hd, e, 1];           wv=[0,full,full,0,0];     xv=[SX,SX+full,SX+full,SX,SX]
        gt=[0, hd, e, 1];              gv=[1,1,0,0]
    else:
        kt=[0, s, r, hd, e, 1];        wv=[0,0,full,full,0,0];   xv=[SX,SX,SX+full,SX+full,SX,SX]
        gt=[0, s, s+0.001, hd, e, 1];  gv=[0,0,1,1,0,0]
    clipdefs.append(
        f'<clipPath id="c{i}"><rect x="{SX}" y="{SY-FS+2}" width="0" height="{FS+4}">'
        f'<animate attributeName="width" dur="{CYCLE}s" repeatCount="indefinite" '
        f'keyTimes="{nums(kt)}" values="{nums(wv)}"/></rect></clipPath>')
    textels.append(
        f'<text x="{SX}" y="{SY}" clip-path="url(#c{i})" font-family="{MONO}" '
        f'font-size="{FS}" fill="{DIM}">{esc(txt)}</text>')
    caretels.append(
        f'<g><animate attributeName="opacity" dur="{CYCLE}s" repeatCount="indefinite" '
        f'keyTimes="{nums(gt)}" values="{nums(gv)}"/>'
        f'<rect x="{SX}" y="{SY-FS+2}" width="2.5" height="{FS}" fill="{RED}">'
        f'<animate attributeName="x" dur="{CYCLE}s" repeatCount="indefinite" '
        f'keyTimes="{nums(kt)}" values="{nums(xv)}"/>'
        f'<animate attributeName="fill-opacity" dur="0.9s" repeatCount="indefinite" '
        f'values="1;1;0;0" keyTimes="0;0.5;0.5;1" calcMode="discrete"/></rect></g>')

# ---- audio equalizer (right side, the "crazy" animation) ----
EX0, EXW, pitch = 636, 6, 11
cyeq = 120  # vertical centre
bars=[]; css_eq=[]
x=EX0; i=0
while x < 958:
    env = abs(math.sin(i*1.7)) * 0.75 + abs(math.sin(i*0.6+1)) * 0.25
    bh = 16 + env*120
    dur = 0.85 + (i % 7)*0.07
    delay = -(i*0.05)
    y = cyeq - bh/2
    op = 0.55 + 0.45*env
    bars.append(
        f'<rect x="{x}" y="{y:.1f}" width="{EXW}" height="{bh:.1f}" rx="2" fill="{WHITE}" '
        f'opacity="{op:.2f}" style="transform-box:fill-box;transform-origin:center;'
        f'animation:eq {dur:.2f}s ease-in-out infinite {delay:.2f}s"/>')
    x += pitch; i += 1

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-sans-serif,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif" role="img" aria-label="hey, i'm deepak">
<style>
{FACES}
@keyframes eq{{0%,100%{{transform:scaleY(.18)}}50%{{transform:scaleY(1)}}}}
@keyframes fade{{0%{{opacity:0}}100%{{opacity:1}}}}
@keyframes sweep{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(1320px)}}}}
</style>
<defs>{''.join(clipdefs)}
<clipPath id="card"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>
<filter id="grain" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n">
<animate attributeName="seed" values="1;3;5;7;9;11;13;15" dur="0.8s" repeatCount="indefinite" calcMode="discrete"/></feTurbulence>
<feColorMatrix in="n" type="saturate" values="0"/></filter>
<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.05"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{BG}" stroke="{BORDER}"/>
<!-- film grain + sheen sweep -->
<g clip-path="url(#card)">
<rect x="1" y="1" width="{W-2}" height="{H-2}" filter="url(#grain)" opacity="0.08"/>
<rect x="-260" y="1" width="260" height="{H-2}" fill="url(#sheen)" style="animation:sweep 9s linear infinite"/>
</g>
<!-- equalizer -->
<g>{''.join(bars)}</g>
<!-- REC top-left -->
<g style="opacity:0;animation:fade .5s ease forwards .1s">
<circle cx="52" cy="40" r="6" fill="{RED}"><animate attributeName="opacity" values="1;1;.18;.18" keyTimes="0;0.5;0.52;1" dur="1.4s" repeatCount="indefinite" calcMode="discrete"/></circle>
<text x="66" y="45" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{GREY}">REC</text>
</g>
<!-- heading -->
<text x="44" y="112" font-family="{SANS}" font-size="52" font-weight="700" fill="{WHITE}" style="opacity:0;animation:fade .7s ease forwards .15s">hey, i'm deepak.</text>
<!-- typewriter -->
{''.join(textels)}
{''.join(caretels)}
</svg>'''

with open(os.path.join(OUT,"header-v6.svg"),"w") as f:
    f.write(svg)
print("wrote header-v6.svg", len(svg), "bytes")
