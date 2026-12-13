"""Build the channel avatar and the host's expression set as SVG.

Run from anywhere: python3 video-engine/brand/build_mascot.py
Writes avatar.svg (with background), mascot/<expression>.svg (head only) and
mascot/full/<pose>.svg (whole body), all transparent except the avatar.
"""

import math
import random
from pathlib import Path

INK = "#1F2328"
CORAL = "#D9653B"
STRAW = "#E8C07D"
SKIN = "#FFF4E6"
PEACH = "#F1DCC9"
HOODIE = "#34495E"
JEANS = "#3D5A80"

LEFT_EYE, RIGHT_EYE, EYE_Y = 318, 482, 420

EXPRESSIONS = {
    "neutral": {"eyes": "open", "mouth": "smile"},
    "talk": {"eyes": "open", "mouth": "open"},
    "happy": {"eyes": "arc", "mouth": "grin"},
    "surprised": {"eyes": "small", "mouth": "o", "mark": "!"},
    "thinking": {"eyes": "look-up", "mouth": "flat", "mark": "?"},
    "oops": {"eyes": "squeeze", "mouth": "wavy", "mark": "sweat"},
}

SHOULDERS = ((285, 700), (515, 700))

# pose: expression, then (elbow, hand) for the left and right arm
POSES = {
    "stand": ("neutral", ((245, 840), (255, 960)), ((555, 840), (545, 960))),
    "wave": ("happy", ((245, 840), (255, 960)), ((650, 640), (700, 520))),
    "point": ("talk", ((200, 735), (120, 700)), ((555, 840), (545, 960))),
    "think": ("thinking", ((245, 840), (255, 960)), ((600, 860), (500, 690))),
    "cheer": ("happy", ((170, 620), (110, 500)), ((630, 620), (690, 500))),
    "shrug": ("oops", ((180, 800), (120, 700)), ((620, 800), (680, 700))),
}


def main():
    out = Path(__file__).parent
    (out / "mascot").mkdir(exist_ok=True)
    (out / "avatar.svg").write_text(svg(background() + head(**EXPRESSIONS["neutral"]) + sparkles()))
    for name, parts in EXPRESSIONS.items():
        (out / "mascot" / f"{name}.svg").write_text(svg(head(**parts)))
    (out / "mascot" / "full").mkdir(exist_ok=True)
    for name, (expression, left, right) in POSES.items():
        body = legs() + torso() + head(**EXPRESSIONS[expression]) + arm(SHOULDERS[0], *left) + arm(SHOULDERS[1], *right)
        if name == "point":
            body += finger(left[1], (-1, 0))
        (out / "mascot" / "full" / f"{name}.svg").write_text(svg(body, height=1300))


def svg(body, height=800):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" viewBox="0 0 800 {height}">{body}</svg>\n'


def head(eyes, mouth, mark=None):
    return face() + eye_pair(eyes) + glasses() + blush() + mouth_shape(mouth) + hat() + mark_shape(mark)


def background():
    rng = random.Random(7)
    lines = []
    for i in range(64):
        a = i * 2 * math.pi / 64 + rng.random() * 0.04
        r = 300 + rng.random() * 50
        lines.append(
            f'<line x1="{400 + r * math.cos(a):.0f}" y1="{420 + r * math.sin(a):.0f}" '
            f'x2="{400 + 560 * math.cos(a):.0f}" y2="{420 + 560 * math.sin(a):.0f}" '
            f'stroke-width="{2 + rng.random() * 5:.1f}"/>'
        )
    return (
        '<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse" '
        f'patternTransform="rotate(45)"><circle cx="10" cy="10" r="4.5" fill="{CORAL}"/></pattern>'
        '<radialGradient id="fade"><stop offset="0.55" stop-color="#000"/><stop offset="1" stop-color="#fff"/>'
        '</radialGradient><mask id="edge"><rect width="800" height="800" fill="url(#fade)"/></mask></defs>'
        f'<rect width="800" height="800" fill="{PEACH}"/>'
        '<rect width="800" height="800" fill="url(#dots)" opacity=".45" mask="url(#edge)"/>'
        f'<g stroke="{INK}" opacity=".18">{"".join(lines)}</g>'
    )


def face():
    return (
        f'<g fill="{SKIN}" stroke="{INK}" stroke-width="14"><ellipse cx="192" cy="440" rx="30" ry="44"/>'
        '<ellipse cx="608" cy="440" rx="30" ry="44"/></g>'
        f'<path d="M190 330 Q190 640 400 650 Q610 640 610 330 Z" fill="{SKIN}" stroke="{INK}" '
        'stroke-width="16" stroke-linejoin="round"/>'
        '<path d="M190 345 L190 270 L610 270 L610 345 L575 318 L548 372 L515 322 L470 362 L440 318 '
        'L400 356 L360 318 L330 362 L285 322 L252 372 L225 318 Z" '
        f'fill="{INK}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
    )


def eye_pair(kind):
    return "".join(eye(x, kind) for x in (LEFT_EYE, RIGHT_EYE))


def eye(x, kind):
    y = EYE_Y
    if kind == "arc":
        return f'<path d="M{x - 34} {y + 12} Q{x} {y - 34} {x + 34} {y + 12}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
    if kind == "squeeze":
        d = 1 if x == LEFT_EYE else -1
        return (
            f'<path d="M{x - 30 * d} {y - 26} L{x + 26 * d} {y} L{x - 30 * d} {y + 26}" fill="none" '
            f'stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if kind == "small":
        return (
            f'<circle cx="{x}" cy="{y}" r="30" fill="#fff" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}"/>'
        )
    dx, dy = (10, -12) if kind == "look-up" else (0, 0)
    return (
        f'<ellipse cx="{x}" cy="{y}" rx="40" ry="54" fill="{INK}"/>'
        f'<ellipse cx="{x + dx}" cy="{y + 24 + dy}" rx="27" ry="23" fill="{CORAL}" opacity=".55"/>'
        f'<circle cx="{x - 15 + dx}" cy="{y - 22 + dy}" r="14" fill="#fff"/>'
        f'<circle cx="{x + 14 + dx}" cy="{y + 28 + dy}" r="6" fill="#fff"/>'
    )


def glasses():
    frame = f'fill="#fff" fill-opacity=".12" stroke="{INK}" stroke-width="14"'
    glare = 'stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"'
    return (
        f'<rect x="246" y="354" width="144" height="132" rx="16" {frame}/>'
        f'<rect x="410" y="354" width="144" height="132" rx="16" {frame}/>'
        f'<path d="M390 396 Q400 386 410 396" fill="none" stroke="{INK}" stroke-width="12"/>'
        f'<g stroke="{INK}" stroke-width="12" stroke-linecap="round"><line x1="246" y1="392" x2="196" y2="380"/>'
        '<line x1="554" y1="392" x2="604" y2="380"/></g>'
        f'<line x1="350" y1="370" x2="372" y2="392" {glare}/><line x1="514" y1="370" x2="536" y2="392" {glare}/>'
    )


def blush():
    lines = []
    for x0 in (236, 256, 276, 506, 526, 546):
        lines.append(f'<line x1="{x0}" y1="530" x2="{x0 + 14}" y2="508"/>')
    return f'<g stroke="{CORAL}" stroke-width="8" stroke-linecap="round">{"".join(lines)}</g>'


def mouth_shape(kind):
    outline = f'stroke="{INK}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'
    shapes = {
        "smile": f'<path d="M372 545 Q400 580 428 545 Z" fill="{CORAL}" {outline}/>',
        "open": f'<ellipse cx="400" cy="560" rx="26" ry="30" fill="{CORAL}" {outline}/>',
        "grin": f'<path d="M352 540 Q400 610 448 540 Z" fill="{CORAL}" {outline}/>',
        "o": f'<ellipse cx="400" cy="565" rx="16" ry="20" fill="{CORAL}" {outline}/>',
        "flat": f'<line x1="378" y1="560" x2="424" y2="552" {outline}/>',
        "wavy": f'<path d="M366 562 Q383 545 400 562 Q417 579 434 562" fill="none" {outline}/>',
    }
    return shapes[kind]


def hat():
    return (
        f'<g stroke="{INK}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round">'
        f'<path d="M150 270 L400 70 L650 270 Q400 320 150 270 Z" fill="{STRAW}"/>'
        '<path d="M232 205 Q400 235 568 205" fill="none" stroke-width="7" opacity=".55"/>'
        '<path d="M305 146 Q400 164 495 146" fill="none" stroke-width="7" opacity=".55"/></g>'
        f'<path d="M400 70 L420 86" stroke="{CORAL}" stroke-width="10" stroke-linecap="round"/>'
        f'<text x="400" y="250" font-family="DejaVu Sans Mono" font-weight="bold" font-size="54" '
        f'fill="{INK}" text-anchor="middle">&lt;/&gt;</text>'
    )


def legs():
    leg = f'fill="{JEANS}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"'
    shoe = f'fill="{INK}" stroke="{INK}" stroke-width="8"'
    return (
        f'<path d="M300 940 L300 1190 L390 1190 L395 940 Z" {leg}/>'
        f'<path d="M405 940 L410 1190 L500 1190 L500 940 Z" {leg}/>'
        f'<ellipse cx="335" cy="1210" rx="70" ry="32" {shoe}/><ellipse cx="465" cy="1210" rx="70" ry="32" {shoe}/>'
        '<g stroke="#fff" stroke-width="8" stroke-linecap="round"><line x1="282" y1="1230" x2="388" y2="1230"/>'
        '<line x1="412" y1="1230" x2="518" y2="1230"/></g>'
    )


def torso():
    return (
        f'<path d="M300 640 Q255 655 250 720 L240 975 Q400 1000 560 975 L550 720 Q545 655 500 640 Z" '
        f'fill="{HOODIE}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>'
        f'<path d="M320 880 L480 880 L470 950 L330 950 Z" fill="none" stroke="{INK}" stroke-width="8" opacity=".5"/>'
        f'<g stroke="{CORAL}" stroke-width="8" stroke-linecap="round"><line x1="370" y1="660" x2="365" y2="740"/>'
        '<line x1="430" y1="660" x2="435" y2="740"/></g>'
    )


def arm(shoulder, elbow, hand):
    path = f'M{shoulder[0]} {shoulder[1]} L{elbow[0]} {elbow[1]} L{hand[0]} {hand[1]}'
    return (
        f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="82" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{path}" fill="none" stroke="{HOODIE}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="{hand[0]}" cy="{hand[1]}" r="38" fill="{SKIN}" stroke="{INK}" stroke-width="12"/>'
    )


def finger(hand, direction):
    x, y = hand
    dx, dy = direction
    return (
        f'<line x1="{x}" y1="{y}" x2="{x + 66 * dx}" y2="{y + 66 * dy}" stroke="{INK}" stroke-width="42" stroke-linecap="round"/>'
        f'<line x1="{x}" y1="{y}" x2="{x + 66 * dx}" y2="{y + 66 * dy}" stroke="{SKIN}" stroke-width="20" stroke-linecap="round"/>'
        f'<circle cx="{x}" cy="{y}" r="32" fill="{SKIN}"/>'
    )


def mark_shape(kind):
    if kind in ("!", "?"):
        return (
            f'<text x="690" y="250" font-family="Noto Sans" font-weight="900" font-size="170" fill="{CORAL}" '
            f'stroke="{INK}" stroke-width="8" paint-order="stroke" text-anchor="middle">{kind}</text>'
        )
    if kind == "sweat":
        return f'<path d="M640 300 Q672 350 656 372 Q640 390 624 372 Q608 350 640 300 Z" fill="#8EC5E8" stroke="{INK}" stroke-width="8"/>'
    return ""


def sparkles():
    return (
        f'<path d="M680 120 L690 155 L725 165 L690 175 L680 210 L670 175 L635 165 L670 155 Z" fill="{CORAL}"/>'
        f'<path d="M110 560 L116 580 L136 586 L116 592 L110 612 L104 592 L84 586 L104 580 Z" fill="{INK}"/>'
    )


if __name__ == "__main__":
    main()
