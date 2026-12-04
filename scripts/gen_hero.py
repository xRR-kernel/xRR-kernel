import math

import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')

# chibi palette (shared by both themes)
SKIN = '#FFE3CC'
SKIN_SH = '#EFC4A8'
HAIR = '#C9BCE8'
HAIR_SH = '#A996D6'
HOOD = '#4FC3D9'
HOOD_D = '#3AAFC6'
HOOD_L = '#8FE3EF'
PINK = '#FF9CB6'
EYE = '#56D6E6'
PUPIL = '#1E2A38'
LINE = '#2C2030'


def scallop(cx, cy, r, lobes=12, amp=0.06, rot=0.0, n=240):
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / n
        rr = r * (1 - amp + amp * math.cos(lobes * th + rot))
        pts.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z'
    return d


def star(cx, cy, r, fill, op=1.0):
    k = 0.24
    return (f'<path d="M {cx} {cy-r} L {cx+r*k:.1f} {cy-r*k:.1f} L {cx+r} {cy} '
            f'L {cx+r*k:.1f} {cy+r*k:.1f} L {cx} {cy+r} L {cx-r*k:.1f} {cy+r*k:.1f} '
            f'L {cx-r} {cy} L {cx-r*k:.1f} {cy-r*k:.1f} Z" fill="{fill}" opacity="{op}"/>')


def eye(cx, cy, blink_begin):
    return f'''<g transform="translate({cx} {cy})"><g>
      <animateTransform attributeName="transform" type="scale" values="1 1;1 1;1 0.08;1 1"
        keyTimes="0;0.93;0.965;1" dur="6.4s" begin="{blink_begin}s" repeatCount="indefinite"/>
      <ellipse rx="17" ry="22" fill="{LINE}"/>
      <ellipse rx="13" ry="18" fill="{EYE}"/>
      <ellipse rx="6" ry="10" fill="{PUPIL}"/>
      <circle cx="-5" cy="-8" r="5.5" fill="#FFFFFF"/>
      <circle cx="4" cy="7" r="2.6" fill="#FFFFFF" opacity=".85"/>
    </g></g>'''


def chibi():
    ears = f'''
      <path d="M -64 -50 L -54 -106 Q -52 -114 -44 -108 L -18 -76 Q -44 -64 -64 -50 Z" fill="{HAIR}"/>
      <path d="M -56 -60 L -51 -94 L -32 -74 Q -46 -68 -56 -60 Z" fill="{PINK}"/>
      <path d="M 64 -50 L 54 -106 Q 52 -114 44 -108 L 18 -76 Q 44 -64 64 -50 Z" fill="{HAIR}"/>
      <path d="M 56 -60 L 51 -94 L 32 -74 Q 46 -68 56 -60 Z" fill="{PINK}"/>'''
    return f'''<g transform="translate(220 178) scale(1.15)">
      <!-- hoodie -->
      <path d="M -122 180 L -110 112 Q -102 76 -66 66 L -48 60 Q 0 47 48 60 L 66 66 Q 102 76 110 112 L 122 180 Z" fill="{HOOD}"/>
      <path d="M -42 62 Q 0 46 42 62 Q 36 82 0 88 Q -36 82 -42 62 Z" fill="{HOOD_D}"/>
      <path d="M -13 86 V 112 M 13 86 V 112" stroke="{HOOD_L}" stroke-width="4" stroke-linecap="round"/>
      <!-- hair + head -->
      <ellipse cx="0" cy="-6" rx="88" ry="86" fill="{HAIR}"/>
      <circle cx="0" cy="0" r="80" fill="{SKIN}"/>
      {ears}
      <path d="M -76 3 A 76 76 0 0 1 76 3 Q 54 -21 36 -5 Q 18 -25 0 -5 Q -18 -25 -36 -5 Q -54 -21 -76 3 Z" fill="{HAIR_SH}" opacity=".85"/>
      <path d="M -76 -2 A 76 76 0 0 1 76 -2 Q 54 -26 36 -10 Q 18 -30 0 -10 Q -18 -30 -36 -10 Q -54 -26 -76 -2 Z" fill="{HAIR}"/>
      <path d="M -48 -56 A 50 50 0 0 1 6 -70" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" fill="none" opacity=".32"/>
      <!-- face -->
      {eye(-32, 12, 1.4)}
      {eye(32, 12, 1.4)}
      <circle cx="0" cy="26" r="2" fill="#E5B69C" opacity=".9"/>
      <path d="M -9 40 Q -4.5 45 0 40 Q 4.5 45 9 40" stroke="{LINE}" stroke-width="4" stroke-linecap="round" fill="none"/>
      <ellipse cx="-50" cy="28" rx="14" ry="8" fill="{PINK}" opacity=".55"/>
      <ellipse cx="50" cy="28" rx="14" ry="8" fill="{PINK}" opacity=".55"/>
      <!-- side locks in front of cheeks -->
      <ellipse cx="-72" cy="30" rx="15" ry="48" fill="{HAIR}"/>
      <ellipse cx="72" cy="30" rx="15" ry="48" fill="{HAIR}"/>
      <path d="M -70 34 Q -72 50 -68 66" stroke="{HAIR_SH}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
      <path d="M 70 34 Q 72 50 68 66" stroke="{HAIR_SH}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
    </g>'''


def typing_text(text, x, y, size, fill):
    n = len(text)
    dur = 12.0
    type_start, type_step = 0.7, 0.055
    erase_start, erase_step = 9.2, 0.03
    spans = []
    for i, ch in enumerate(text):
        if ch == ' ':
            spans.append('<tspan> </tspan>')
            continue
        t_on = (type_start + i * type_step) / dur
        t_off = (erase_start + (n - 1 - i) * erase_step) / dur
        spans.append(
            f'<tspan opacity="1"><animate attributeName="opacity" values="0;1;0" '
            f'keyTimes="0;{t_on:.4f};{t_off:.4f}" dur="{dur}s" repeatCount="indefinite" '
            f'calcMode="discrete"/>{ch}</tspan>')
    return (f'<text x="{x}" y="{y}" font-family="ui-monospace, \'JetBrains Mono\', '
            f'\'DejaVu Sans Mono\', monospace" font-size="{size}" fill="{fill}" '
            f'font-weight="500" letter-spacing="0" textLength="360" lengthAdjust="spacing">{"".join(spans)}</text>')


def chip(x, y, label, bg, fg, size=23):
    w = len(label) * size * 0.60 + 44
    h = 54
    return (f'<g><rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" fill="{bg}"/>'
            f'<text x="{x + w/2:.0f}" y="{y + h/2 + 8:.0f}" text-anchor="middle" '
            f'font-family="\'Trebuchet MS\', \'Segoe UI\', system-ui, sans-serif" '
            f'font-size="{size}" font-weight="600" fill="{fg}">{label}</text></g>'), w


def hero(p):
    med = scallop(220, 180, 152, lobes=12, amp=0.062, rot=0.26)
    blobs = (
        f'<path d="{scallop(1150, -10, 185, 7, 0.22, 0.4)}" fill="{p["decor"]}"/>'
        f'<path d="{scallop(1170, 255, 58, 8, 0.12, 0.1)}" fill="{p["decor3"]}"/>'
        f'<path d="{scallop(15, 405, 120, 6, 0.18, 1.1)}" fill="{p["decor2"]}"/>'
        f'<path d="{scallop(60, 48, 26, 9, 0.1, 0)}" fill="{p["decor3"]}" opacity=".9"/>'
    )

    name = f'''<g transform="translate(432 152)" fill="none" stroke="{p["ink"]}"
      stroke-width="26" stroke-linecap="round" stroke-linejoin="round">
      <path d="M 2 -68 L 74 -2 M 74 -68 L 2 -2"/>
      <g transform="translate(100 0)">
        <path d="M 10 -100 V -10"/><path d="M 10 -100 H 52"/>
        <path d="M 52 -100 A 33 33 0 0 1 52 -34"/><path d="M 10 -34 H 52"/>
        <path d="M 40 -34 L 76 -15"/>
      </g>
      <g transform="translate(212 0)">
        <path d="M 10 -100 V -10"/><path d="M 10 -100 H 52"/>
        <path d="M 52 -100 A 33 33 0 0 1 52 -34"/><path d="M 10 -34 H 52"/>
        <path d="M 40 -34 L 76 -15"/>
      </g>
    </g>'''

    tag = typing_text('trying to do better', 436, 216, 32, p['ink_soft'])
    caret_x = 436 + 360 + 8
    caret = (f'<rect x="{caret_x:.0f}" y="190" width="4" height="28" rx="2" fill="{p["ink"]}">'
             f'<animate attributeName="opacity" values="1;0" keyTimes="0;0.5" dur="1.1s" '
             f'repeatCount="indefinite" calcMode="discrete"/></rect>')

    x = 436
    chips = []
    for label, (bg, fg) in zip(['NixOS', 'Termux', 'aarch64'], p['chips']):
        c, w = chip(x, 250, label, bg, fg)
        chips.append(c)
        x += w + 14

    sparkles = (star(1150, 90, 16, p['ink'], .25) + star(395, 60, 12, p['ink'], .3)
                + star(1180, 200, 9, p['ink'], .2))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="xRR — trying to do better">
  <title>xRR — trying to do better</title>
  <defs>
    <linearGradient id="med" x1="0" y1="0" x2="0.7" y2="1">
      <stop offset="0" stop-color="{p['med_a']}"/>
      <stop offset="1" stop-color="{p['med_b']}"/>
    </linearGradient>
    <clipPath id="card"><rect width="1200" height="360" rx="36"/></clipPath>
    <clipPath id="avatar"><path d="{med}"/></clipPath>
  </defs>
  <g clip-path="url(#card)">
    <rect width="1200" height="360" fill="{p['surface']}"/>
    {blobs}
    {sparkles}
    <path d="{med}" fill="url(#med)"/>
    <g clip-path="url(#avatar)">
      {star(330, 100, 13, '#FFFFFF', .55)}
      {star(120, 250, 9, '#FFFFFF', .45)}
      {chibi()}
    </g>
    <path d="{med}" fill="none" stroke="{p['med_stroke']}" stroke-width="9" stroke-linejoin="round"/>
    {name}
    {tag}
    {caret}
    {''.join(chips)}
  </g>
</svg>'''


LIGHT = {
    'surface': '#FBF2F6', 'ink': '#2E1F2B', 'ink_soft': '#5A4560',
    'decor': '#4A3442', 'decor2': '#DFD3DB', 'decor3': '#EBDEE5',
    'med_a': '#FFDCE9', 'med_b': '#E3D8FF', 'med_stroke': '#2E1F2B',
    'chips': [('#FFD2E3', '#5A0A2C'), ('#C9F1F4', '#063B42'), ('#FFE7B3', '#4A3400')],
}
DARK = {
    'surface': '#1B1218', 'ink': '#F6EBF2', 'ink_soft': '#CDBACE',
    'decor': '#3A2431', 'decor2': '#2A1C24', 'decor3': '#33232C',
    'med_a': '#4A2440', 'med_b': '#2B2148', 'med_stroke': '#F0E3EA',
    'chips': [('#5C2442', '#FFD2E3'), ('#17464E', '#BFF2F5'), ('#4A3812', '#FFE7B3')],
}

open(f'{OUT}/hero-light.svg', 'w').write(hero(LIGHT))
open(f'{OUT}/hero-dark.svg', 'w').write(hero(DARK))
print('wrote hero-light.svg, hero-dark.svg')
