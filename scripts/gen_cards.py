"""Project card in the banner-v6 palette: blue wash, red ink accent."""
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


P = {'bg': '#DCE9F5', 'ink': '#2E5C9E', 'disc': '#C4DBF0', 'accent': '#B8413A'}

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="200" viewBox="0 0 560 200" role="img" aria-label="NixOS-tarball">
  <title>NixOS-tarball</title>
  <defs><clipPath id="c"><rect width="560" height="200" rx="28"/></clipPath></defs>
  <g clip-path="url(#c)">
    <rect width="560" height="200" fill="{P['bg']}"/>
    <circle cx="86" cy="100" r="47" fill="{P['disc']}"/>
    {snowflake(86, 100, P['ink'])}
    {star(506, 44, 11, P['accent'], .5)}
    {star(536, 150, 7, P['ink'], .18)}
    <text x="154" y="80" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="30" font-weight="700" fill="{P['ink']}">NixOS-tarball</text>
    <text x="154" y="114" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="18" font-weight="400" fill="{P['ink']}" opacity=".8">Minimal aarch64 NixOS rootfs.</text>
    <text x="154" y="140" font-family="'Trebuchet MS', 'Segoe UI', system-ui, sans-serif"
      font-size="18" font-weight="400" fill="{P['ink']}" opacity=".8">Built by GitHub Actions.</text>
  </g>
</svg>'''

open(f'{OUT}/project-nix.svg', 'w').write(svg)
print('wrote project-nix.svg')
