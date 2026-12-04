"""Project cards in the banner-v6 palette: blue wash, talisman paper, red ink."""
import math
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')


def star(cx, cy, r, fill, op=1.0):
    k = 0.24
    return (f'<path d="M {cx} {cy-r} L {cx+r*k:.1f} {cy-r*k:.1f} L {cx+r} {cy} '
            f'L {cx+r*k:.1f} {cy+r*k:.1f} L {cx} {cy+r} L {cx-r*k:.1f} {cy+r*k:.1f} '
            f'L {cx-r} {cy} L {cx-r*k:.1f} {cy-r*k:.1f} Z" fill="{fill}" opacity="{op}"/>')


def snowflake(cx, cy, color):
    parts = [f'<circle cx="{cx}" cy="{cy}" r="5" fill="{color}"/>']
    for k in range(6):
        a = math.pi / 2 + k * math.pi / 3
        x1, y1 = cx + 28 * math.cos(a), cy + 28 * math.sin(a)
        parts.append(f'<path d="M {cx:.1f} {cy:.1f} L {x1:.1f} {y1:.1f}" stroke="{color}" '
                     f'stroke-width="5" stroke-linecap="round" fill="none"/>')
        for d in (-0.6, 0.6):
            bx, by = cx + 17 * math.cos(a), cy + 17 * math.sin(a)
            ang = a + d
            ex, ey = bx + 9 * math.cos(ang), by + 9 * math.sin(ang)
            parts.append(f'<path d="M {bx:.1f} {by:.1f} L {ex:.1f} {ey:.1f}" stroke="{color}" '
                         f'stroke-width="4.5" stroke-linecap="round" fill="none"/>')
    return ''.join(parts)


def terminal(cx, cy, ink, bg):
    return f'''<g transform="translate({cx} {cy})">
      <path d="M -28 -20 L -23 -36 Q -22 -39 -19 -36 L -9 -24 Z" fill="{ink}"/>
      <path d="M 28 -20 L 23 -36 Q 22 -39 19 -36 L 9 -24 Z" fill="{ink}"/>
      <rect x="-38" y="-22" width="76" height="50" rx="11" fill="{ink}"/>
      <path d="M -30 -9 H 30" stroke="{bg}" stroke-width="3" stroke-linecap="round" opacity=".4"/>
      <path d="M -24 1 L -14 10 L -24 19" stroke="{bg}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <path d="M -4 19 H 10" stroke="{bg}" stroke-width="4.5" stroke-linecap="round"/>
    </g>'''


def card(p, icon, title, line1, line2):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="200" viewBox="0 0 560 200" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs><clipPath id="c"><rect width="560" height="200" rx="28"/></clipPath></defs>
  <g clip-path="url(#c)">
    <rect width="560" height="200" fill="{p['bg']}"/>
    <circle cx="86" cy="100" r="47" fill="{p['disc']}"/>
    {icon}
    {star(506, 44, 11, p['accent'], .5)}
    {star(536, 150, 7, p['ink'], .18)}
    <text x="154" y="80" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="30" font-weight="700" fill="{p['ink']}">{title}</text>
    <text x="154" y="114" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="18" font-weight="400" fill="{p['ink']}" opacity=".8">{line1}</text>
    <text x="154" y="140" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="18" font-weight="400" fill="{p['ink']}" opacity=".8">{line2}</text>
  </g>
</svg>'''

NIX = {'bg': '#DCE9F5', 'ink': '#2E5C9E', 'disc': '#C4DBF0', 'accent': '#B8413A'}
TERMUX = {'bg': '#F3DCCB', 'ink': '#7E3526', 'disc': '#EAC9B2', 'accent': '#B8413A'}

open(f'{OUT}/project-nix.svg', 'w').write(
    card(NIX, snowflake(86, 100, NIX['ink']), 'NixOS-tarball',
         'Minimal aarch64 NixOS rootfs.', 'Built by GitHub Actions.'))
open(f'{OUT}/project-termux.svg', 'w').write(
    card(TERMUX, terminal(86, 100, TERMUX['ink'], TERMUX['bg']), 'termux-app-RE',
         'Termux with a Material 3 UI.', 'Rust JNI libraries, bug fixes.'))
print('wrote project cards')
