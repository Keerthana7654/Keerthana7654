#!/usr/bin/env python3
"""
Keerthana R. - GitHub profile README cards.

Each card is a standalone animated SVG (CSS keyframes, fonts embedded as
subset WOFF data URIs) so it animates inside GitHub's <img> sandbox.

    pip install fonttools
    python profile/render.py        # writes profile/cards/*.svg
    STATIC=1 python profile/render.py  # no animation (final frame)

Edit the CONTENT block below to change any text.
"""
import base64, io, json, math, os
from pathlib import Path
from fontTools import subset as ftsubset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
OUT, FONTS = ROOT / "cards", ROOT / "fonts"
OUT.mkdir(exist_ok=True)
ICONS = json.loads((ROOT / "icons.json").read_text())  # Simple Icons (CC0) paths + brand colours

# ───────────────────────────── CONTENT ─────────────────────────────
NAME = "Keerthana R."
FIRST = "Keerthana"
ROLE = "Java Full-Stack Developer"
TAGLINE = "Secure Spring Boot APIs  ·  React front ends  ·  schema to pixel"
LOCATION = "Bengaluru, India"
STATUS = "Open to SDE & Java full-stack roles"

CHAT = [  # (question, answer) pairs for the "About me" chat card
    ("Hey! Quick intro?", "Hi, I'm Keerthana, a Java full-stack developer from Bengaluru."),
    ("What do you build?", "Secure Spring Boot REST APIs with React front ends, from database schema to the last pixel."),
    ("Where have you worked?", "Java Full Stack intern at Nex Fusion Technologies: 10 REST endpoints, 3 secured roles, 12+ tests."),
    ("Tech you reach for?", "Java · Spring Boot · Spring Security · React · MySQL · Docker"),
    ("And right now?", "Final-year MCA, shipping projects, and open to SDE and Java full-stack roles."),
]
CHAT_STATUS = "online · replies within 24 hours"

ORBITS = [  # (ring label, [simple-icons slugs from icons.json])
    ("Backend", ["openjdk", "spring", "springboot", "springsecurity", "hibernate", "jsonwebtokens", "apachemaven"]),
    ("Frontend", ["react", "javascript", "html5", "css", "tailwindcss"]),
    ("Data, testing & shipping", ["mysql", "flyway", "docker", "githubactions", "junit5", "git", "postman", "intellijidea", "linux"]),
]
ICON_COLOR = {"openjdk": "E76F00", "jsonwebtokens": "D63AFF", "intellijidea": "FE315D"}  # brand-ish overrides for black logos

EXPERIENCE = {
    "title": "Java Full Stack Developer Intern",
    "org": "Nex Fusion Technologies",
    "when": "Jun 2026 to Sep 2026  ·  4 months  ·  3-member Agile team",
    "line": "Backend of a Customer Support & Ticket Management platform",
    "stats": [("10", "REST endpoints"), ("3", "secured roles"), ("12+", "JUnit / Mockito tests"), ("4", "React.js screens")],
}

PROJECTS = [
    {"slug": "phishguard", "name": "PhishGuard", "tag": "One verdict, whichever door you knock on.",
     "what": "Phishing link analyzer for Chrome, Android & web on one API",
     "impact": ["49 URLs, identical verdicts", "31/31 bank tests"],
     "tech": ["Spring Boot", "JWT", "MySQL", "React", "Docker"]},
    {"slug": "taskflow", "name": "TaskFlow", "tag": "Every push tested, every route guarded.",
     "what": "JWT-secured task platform with CI/CD and Docker deploys",
     "impact": ["24 tests on every push", "0 auth defects"],
     "tech": ["Spring Security", "Flyway", "JPA", "React", "Actions"]},
    {"slug": "moodplay", "name": "Emotion-Adaptive UI", "tag": "An interface that reads the room.",
     "what": "React UI that adapts to mood via face-api.js, backed by Spring Boot",
     "impact": ["~40% fewer false positives", "<300ms latency"],
     "tech": ["React", "TensorFlow.js", "WebSocket", "Spring Boot"]},
]

LINKS = ["Email", "LinkedIn", "LeetCode", "Portfolio", "Google Skills"]

# ───────────────────────────── PALETTE ─────────────────────────────
BG, PANEL, LINE = "#0B1220", "#101A2E", "#1F2B45"
TEXT, MUTE, DIM = "#F4F1EA", "#9AA6BF", "#5B6785"
SKY, BLUE, PEACH, MINT, LILAC = "#8CCBFF", "#4F8DF7", "#FFB38A", "#8EE3C8", "#C3B5FF"
ACCENTS = [SKY, PEACH, MINT, LILAC]
SYNTAX = {"k": LILAC, "t": SKY, "v": TEXT, "s": MINT, "p": MUTE, "f": PEACH, "c": DIM, "n": PEACH}

FONT_FILES = {
    "serif": ("Serif", "serif-regular.ttf", 400, "normal"),
    "serifi": ("Serif", "serif-italic.ttf", 400, "italic"),
    "sans": ("Sans", "inter-500.ttf", 500, "normal"),
    "sansb": ("Sans", "inter-700.ttf", 700, "normal"),
    "mono": ("Mono", "mono-400.ttf", 400, "normal"),
    "monob": ("Mono", "mono-600.ttf", 600, "normal"),
}
_tt = {}


def tw(key, s, size):
    """Text width in px using the real font metrics."""
    if key not in _tt:
        _tt[key] = TTFont(FONTS / FONT_FILES[key][1])
    f = _tt[key]
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[32])][0] for c in s) / upm * size


class Card:
    """Collects the text used per font so each SVG embeds only the glyphs it needs."""

    def __init__(self):
        self.used = {}

    def t(self, key, s):
        self.used[key] = self.used.get(key, "") + str(s)
        return esc(s)

    def fonts(self):
        css = []
        for key, chars in self.used.items():
            fam, fn, wt, st = FONT_FILES[key]
            f = TTFont(FONTS / fn)
            o = ftsubset.Options()
            o.flavor, o.layout_features, o.name_IDs = "woff", ["kern", "liga"], []
            sub = ftsubset.Subsetter(o)
            sub.populate(text="".join(sorted(set(chars + " "))))
            sub.subset(f)
            b = io.BytesIO()
            f.flavor = "woff"
            f.save(b)
            css.append(f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};"
                       f"src:url(data:font/woff;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff')}}")
        return "".join(css)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


CSS = """
.serif{font-family:'Serif',Georgia,serif}.sans{font-family:'Sans',system-ui,sans-serif}.mono{font-family:'Mono',ui-monospace,monospace}
.rise{animation:rise 1s cubic-bezier(.16,1,.3,1) both}@keyframes rise{from{opacity:0;transform:translateY(18px)}}
.fade{animation:fade 1.2s ease both}@keyframes fade{from{opacity:0}}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.34,1.56,.64,1) both}@keyframes pop{from{opacity:0;transform:scale(.4)}}
.type{animation:type .5s steps(1) both}@keyframes type{from{opacity:0}}
.blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-out infinite}@keyframes pulse{from{opacity:.7;transform:scale(1)}to{opacity:0;transform:scale(3)}}
.drift{animation:drift 26s linear infinite}@keyframes drift{from{transform:translateX(-140px)}to{transform:translateX(1040px)}}
.twinkle{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.15}}
.float{animation:fl 6s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-6px)}}
.sweep{animation:sweep 2.4s cubic-bezier(.65,0,.35,1) both}@keyframes sweep{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
.blip{opacity:0;animation:blip .9s ease both}@keyframes blip{0%{opacity:0}12%{opacity:1}85%{opacity:1}100%{opacity:0}}
.dot{animation:dot .9s ease-in-out infinite}@keyframes dot{50%{transform:translateY(-4px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
if os.environ.get("STATIC") == "1":  # final frame only, for previews
    CSS += "*{animation:none!important}"


def svg(card, w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<defs>{defs}<style>{card.fonts()}{CSS}</style></defs>{body}</svg>')


def frame(w, h, r=22, fill=PANEL):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="{fill}" stroke="{LINE}" stroke-width="1.5"/>'


def label(c, x, y, text, color=SKY, delay=0):
    return (f'<text x="{x}" y="{y}" class="mono rise" style="animation-delay:{delay}s" font-size="12" '
            f'letter-spacing="2.5" fill="{color}">{c.t("mono", text.upper())}</text>')


def chip(c, x, y, text, color, delay, size=13, key="sans"):
    w = tw(key, text, size) + 26
    return (f'<g class="pop" style="animation-delay:{delay:.2f}s"><rect x="{x}" y="{y}" width="{w:.1f}" height="{size+17}" rx="{(size+17)/2}" '
            f'fill="{color}" fill-opacity=".1" stroke="{color}" stroke-opacity=".45"/>'
            f'<text x="{x+13}" y="{y+size+4.5}" class="{key.rstrip("b")}" font-weight="{700 if key.endswith("b") else 500}" '
            f'font-size="{size}" fill="{TEXT}">{c.t(key, text)}</text></g>'), w


# ───────────────────────────── CARDS ─────────────────────────────
def header():
    c, W, H = Card(), 900, 300
    defs = (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1530"/>'
            f'<stop offset=".6" stop-color="#1B3A72"/><stop offset="1" stop-color="#5E8FD6"/></linearGradient>'
            f'<radialGradient id="glow" cx=".78" cy="1" r=".7"><stop offset="0" stop-color="{PEACH}" stop-opacity=".55"/>'
            f'<stop offset="1" stop-color="{PEACH}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="clip"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24"/></clipPath>')
    stars = "".join(
        f'<circle cx="{(i*137)%W}" cy="{(i*53)%150+12}" r="{1+(i%3)*.4}" fill="#fff" class="twinkle" style="animation-delay:{(i%7)*.4}s" opacity=".7"/>'
        for i in range(1, 34))
    clouds = "".join(
        f'<g class="drift" style="animation-delay:-{d}s;animation-duration:{dur}s" opacity="{op}">'
        f'<ellipse cx="0" cy="{y}" rx="70" ry="14" fill="#fff"/><ellipse cx="30" cy="{y-10}" rx="40" ry="16" fill="#fff"/></g>'
        for d, dur, y, op in [(0, 30, 240, .10), (12, 38, 205, .07), (22, 46, 262, .12)])
    body = (f'<g clip-path="url(#clip)"><rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>'
            f'{stars}{clouds}'
            f'<path d="M0 {H-30} Q 225 {H-60} 450 {H-34} T 900 {H-40} V {H} H 0 Z" fill="{BG}" opacity=".55"/></g>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
            + label(c, 56, 64, "Hey, I'm", SKY, .1) +
            f'<text x="52" y="150" class="serif rise" style="animation-delay:.25s" font-size="92" fill="{TEXT}">{c.t("serif", FIRST)}'
            f'<tspan class="serif" font-style="italic" fill="{PEACH}">{c.t("serifi", " R.")}</tspan></text>'
            f'<text x="{56}" y="192" class="sans rise" style="animation-delay:.45s" font-size="22" font-weight="700" fill="{TEXT}">{c.t("sansb", ROLE)}</text>'
            f'<text x="56" y="222" class="mono rise" style="animation-delay:.6s" font-size="13.5" fill="{MUTE}">{c.t("mono", TAGLINE)}</text>'
            f'<rect x="{56+tw("mono", TAGLINE, 13.5)+6:.0f}" y="210" width="8" height="15" fill="{SKY}" class="blink"/>')
    pill = STATUS
    pw = tw("sans", pill, 13) + 44
    px = W - 40 - pw
    body += (f'<g class="rise" style="animation-delay:.8s"><rect x="{px:.0f}" y="40" width="{pw:.0f}" height="32" rx="16" fill="{BG}" fill-opacity=".55" stroke="{MINT}" stroke-opacity=".5"/>'
             f'<circle cx="{px+18:.0f}" cy="56" r="4.5" fill="{MINT}"/><circle cx="{px+18:.0f}" cy="56" r="4.5" fill="{MINT}" class="pulse"/>'
             f'<text x="{px+31:.0f}" y="60.5" class="sans" font-size="13" fill="{TEXT}">{c.t("sans", pill)}</text></g>'
             f'<text x="{W-40}" y="{H-50}" text-anchor="end" class="mono fade" style="animation-delay:1s" font-size="12" letter-spacing="2" fill="{TEXT}" opacity=".75">{c.t("mono", LOCATION.upper())}</text>')
    return svg(c, W, H, body, defs)


def wrap(key, text, size, maxw):
    lines, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if tw(key, t, size) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    return lines + [cur]


def about():
    """About me as a chat thread: questions on the left, answers on the right."""
    c, W = Card(), 900
    FS, LH, PADX, PADY, MAXW = 15, 21, 18, 12, 520
    INK = "#0B1220"
    head = (f'<rect x="1" y="1" width="{W-2}" height="74" rx="22" fill="#0E1729"/><rect x="1" y="50" width="{W-2}" height="25" fill="#0E1729"/>'
            f'<path d="M1 75 H {W-1}" stroke="{LINE}"/>'
            f'<defs><linearGradient id="av" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{SKY}"/><stop offset="1" stop-color="{PEACH}"/></linearGradient></defs>'
            f'<circle cx="52" cy="38" r="22" fill="url(#av)"/>'
            f'<text x="52" y="45" text-anchor="middle" class="serif" font-size="21" fill="{INK}">{c.t("serif", "KR")}</text>'
            f'<circle cx="68" cy="54" r="6" fill="{MINT}" stroke="#0E1729" stroke-width="3"/>'
            f'<text x="88" y="34" class="sans" font-size="16" font-weight="700" fill="{TEXT}">{c.t("sansb", NAME)}</text>'
            f'<text x="88" y="54" class="mono" font-size="12" fill="{MINT}">{c.t("mono", CHAT_STATUS)}</text>'
            f'<text x="{W-32}" y="43" text-anchor="end" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">{c.t("mono", "ABOUT ME")}</text>')
    body, y, t = "", 104, .4
    for q, ans in CHAT:
        # question bubble (left)
        qw = tw("sansb", q, FS) + PADX * 2
        h = LH + PADY * 2
        body += (f'<g class="rise" style="animation-delay:{t:.2f}s"><path d="M28 {y+h} q 8 -2 10 -10 V {y+18} a 18 18 0 0 1 18 -18 H {28+qw} a {h/2} {h/2} 0 0 1 0 {h} Z" fill="#1A2540"/>'
                 f'<text x="{38+PADX}" y="{y+PADY+16}" class="sans" font-size="{FS}" font-weight="700" fill="{TEXT}">{c.t("sansb", q)}</text></g>')
        y += h + 14
        t += .55
        # typing dots, then answer bubble (right)
        lines = wrap("sans", ans, FS, MAXW)
        aw = max(tw("sans", l, FS) for l in lines) + PADX * 2
        h = LH * len(lines) + PADY * 2
        x1 = W - 38
        x0 = x1 - aw
        body += (f'<g class="blip" style="animation-delay:{t:.2f}s"><rect x="{x1-64}" y="{y}" width="64" height="34" rx="17" fill="{SKY}" fill-opacity=".25"/>'
                 + "".join(f'<circle cx="{x1-46+k*14}" cy="{y+17}" r="4" fill="{SKY}" class="dot" style="animation-delay:{k*.15:.2f}s"/>' for k in range(3)) + '</g>')
        t += .9
        body += (f'<g class="rise" style="animation-delay:{t:.2f}s"><path d="M{x0+h/2 if len(lines)==1 else x0+18} {y} H {x1-18} a 18 18 0 0 1 18 18 V {y+h-10} q 2 8 10 10 H {x0+(h/2 if len(lines)==1 else 18)} '
                 f'{"a %s %s 0 0 1 0 -%s" % (h/2, h/2, h) if len(lines)==1 else "a 18 18 0 0 1 -18 -18 V %s a 18 18 0 0 1 18 -18" % (y+18)} Z" fill="{SKY}"/>')
        for k, l in enumerate(lines):
            body += f'<text x="{x0+PADX}" y="{y+PADY+16+k*LH}" class="sans" font-size="{FS}" fill="{INK}">{c.t("sans", l)}</text>'
        body += "</g>"
        y += h + 22
        t += .5
    H = y + 10
    return svg(c, W, H, frame(W, H) + head + body)


def stack():
    """Tech stack as rings of logo bubbles orbiting in 3D (SMIL, plays in <img>)."""
    c, W = Card(), 900
    N, CX, RX, RY = 48, 450, 365, 36
    total = sum(len(t) for _, t in ORBITS)
    body = (f'<text x="36" y="50" class="sans" font-size="20" font-weight="700" fill="{TEXT}">{c.t("sansb", "Tech Stack")}</text>'
            f'<text x="{W-36}" y="48" text-anchor="end" class="mono" font-size="11" letter-spacing="2" fill="{DIM}">{c.t("mono", f"{total} TOOLS · IN ORBIT")}</text>')
    defs = (f'<radialGradient id="core" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{PEACH}" stop-opacity=".55"/><stop offset="1" stop-color="{PEACH}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="ball" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C9D2E3"/></radialGradient>')
    y0 = 100
    for ri, (lab, slugs) in enumerate(ORBITS):
        cy = y0 + 72
        col = ACCENTS[ri % 4]
        period = 26 + ri * 6
        sign = -1 if ri % 2 else 1
        body += (f'<text x="{CX}" y="{y0}" text-anchor="middle" class="mono" font-size="11.5" letter-spacing="2.5" fill="{col}">{c.t("mono", lab.upper())}</text>'
                 f'<ellipse cx="{CX}" cy="{cy+6}" rx="150" ry="14" fill="url(#core)"/>'
                 f'<ellipse cx="{CX}" cy="{cy}" rx="{RX}" ry="{RY}" fill="none" stroke="{col}" stroke-opacity=".35" stroke-dasharray="2 6"/>')
        for k, sl in enumerate(slugs):
            ic = ICONS[sl]
            hexc = "#" + ICON_COLOR.get(sl, ic["hex"])
            th0 = 2 * math.pi * k / len(slugs)
            tr, sc, op = [], [], []
            for st in range(N + 1):
                th = th0 + sign * 2 * math.pi * st / N
                d = math.sin(th)  # +1 = front
                tr.append(f"{CX + RX*math.cos(th):.1f} {cy + RY*d:.1f}")
                sc.append(f"{.78 + .32*(d+1)/2:.3f}")
                op.append(f"{.5 + .5*(d+1)/2:.2f}")
            dur = f'dur="{period}s" repeatCount="indefinite"'
            body += (f'<g transform="translate({tr[0]})"><animateTransform attributeName="transform" type="translate" values="{";".join(tr)}" {dur}/>'
                     f'<animate attributeName="opacity" values="{";".join(op)}" {dur}/>'
                     f'<g transform="scale({sc[0]})"><animateTransform attributeName="transform" type="scale" values="{";".join(sc)}" {dur}/>'
                     f'<ellipse cx="0" cy="30" rx="18" ry="4" fill="#000" opacity=".45"/>'
                     f'<circle r="25" fill="url(#ball)" stroke="#FFFFFF" stroke-opacity=".6"/>'
                     f'<path d="{ic["path"]}" fill="{hexc}" transform="translate(-13 -13) scale({26/24:.4f})"/>'
                     f'<title>{esc(ic["name"])}</title></g></g>')
        y0 += 175
    H = y0 - 20
    return svg(c, W, H, frame(W, H) + body, defs)


def experience():
    c, W, H, e = Card(), 900, 250, EXPERIENCE
    body = frame(W, H) + label(c, 40, 52, "Experience", PEACH, 0)
    body += (f'<text x="40" y="96" class="serif rise" style="animation-delay:.15s" font-size="34" fill="{TEXT}">{c.t("serif", e["title"])}</text>'
             f'<text x="40" y="126" class="sans rise" style="animation-delay:.3s" font-size="16" font-weight="700" fill="{PEACH}">{c.t("sansb", e["org"])}'
             f'<tspan class="mono" font-weight="400" font-size="12.5" fill="{MUTE}">{c.t("mono", "   " + e["when"])}</tspan></text>')
    cw = (W - 80 - 3 * 14) / 4
    for i, (num, lab) in enumerate(e["stats"]):
        x = 40 + i * (cw + 14)
        col = ACCENTS[i]
        body += (f'<g class="rise" style="animation-delay:{.45+i*.12:.2f}s"><rect x="{x:.0f}" y="150" width="{cw:.0f}" height="72" rx="14" fill="{BG}" stroke="{LINE}"/>'
                 f'<text x="{x+18:.0f}" y="190" class="serif" font-size="34" fill="{col}">{c.t("serif", num)}</text>'
                 f'<text x="{x+18:.0f}" y="210" class="sans" font-size="12.5" fill="{MUTE}">{c.t("sans", lab)}</text></g>')
    return svg(c, W, H, body)


def project(i, p):
    c, W, H = Card(), 440, 260
    col = ACCENTS[i % 4]
    body = frame(W, H, 20)
    body += (f'<text x="28" y="44" class="mono" font-size="12" letter-spacing="2" fill="{col}">{c.t("mono", f"0{i+1} / PROJECT")}</text>'
             f'<text x="{W-28}" y="44" text-anchor="end" class="mono" font-size="12" fill="{MUTE}">{c.t("mono", "live ↗")}</text>'
             f'<text x="28" y="86" class="serif rise" font-size="32" fill="{TEXT}">{c.t("serif", p["name"])}</text>'
             f'<text x="28" y="110" class="serif rise" style="animation-delay:.1s" font-style="italic" font-size="17" fill="{col}">{c.t("serifi", p["tag"])}</text>'
             f'<text x="28" y="138" class="sans fade" style="animation-delay:.2s" font-size="12.5" fill="{MUTE}">{c.t("sans", p["what"])}</text>')
    x = 28
    for j, imp in enumerate(p["impact"]):
        g, w = chip(c, x, 156, imp, col, .35 + j * .1, 12, "sansb")
        body += g
        x += w + 8
    x = 28
    for j, t in enumerate(p["tech"]):
        w = tw("mono", t, 11.5) + 18
        body += (f'<g class="fade" style="animation-delay:{.55+j*.07:.2f}s"><rect x="{x:.0f}" y="206" width="{w:.0f}" height="24" rx="6" fill="{BG}" stroke="{LINE}"/>'
                 f'<text x="{x+9:.0f}" y="222" class="mono" font-size="11.5" fill="{TEXT}">{c.t("mono", t)}</text></g>')
        x += w + 6
    ln = W - 56
    body += f'<path d="M28 190 H {W-28}" stroke="{col}" stroke-opacity=".35" stroke-dasharray="{ln}" style="--len:{ln}" class="sweep"/>'
    return svg(c, W, H, body)


def link(i, text):
    c, W, H = Card(), 170, 56
    col = ACCENTS[i % 4]
    body = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28" fill="{PANEL}" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>'
            f'<circle cx="28" cy="28" r="5" fill="{col}"/>'
            f'<text x="{(W+20)/2}" y="33" text-anchor="middle" class="sans" font-size="15" font-weight="700" fill="{TEXT}">{c.t("sansb", text)}</text>')
    return svg(c, W, H, f'<g class="pop" style="animation-delay:{i*.1:.1f}s">{body}</g>')


def footer():
    c, W, H = Card(), 900, 150
    defs = (f'<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG}"/>'
            f'<stop offset="1" stop-color="#1B3A72"/></linearGradient><clipPath id="fc"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24"/></clipPath>')
    waves = "".join(
        f'<path class="float" style="animation-delay:-{k*1.5}s" d="M0 {110+k*12} Q 150 {95+k*12} 300 {110+k*12} T 600 {110+k*12} T 900 {110+k*12} V {H} H 0 Z" fill="{col}" opacity="{op}"/>'
        for k, (col, op) in enumerate([(SKY, .10), (PEACH, .12), (BLUE, .18)]))
    body = (f'<g clip-path="url(#fc)"><rect width="{W}" height="{H}" fill="url(#dusk)"/>{waves}</g>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
            f'<text x="{W/2}" y="70" text-anchor="middle" class="serif rise" font-size="38" fill="{TEXT}">{c.t("serif", "Thanks for stopping by")}'
            f'<tspan class="serif" font-style="italic" fill="{PEACH}">{c.t("serifi", ", let’s build.")}</tspan></text>'
            f'<text x="{W/2}" y="98" text-anchor="middle" class="mono fade" style="animation-delay:.4s" font-size="12" letter-spacing="2" fill="{MUTE}">{c.t("mono", "REPLIES WITHIN 24 HOURS")}</text>')
    return svg(c, W, H, body, defs)


def main():
    files = {"01-header": header(), "02-about": about(), "03-stack": stack(), "05-experience": experience(), "09-footer": footer()}
    for i, p in enumerate(PROJECTS):
        files[f"06-project-{i+1}"] = project(i, p)
    for i, t in enumerate(LINKS):
        files[f"08-link-{i+1}-{t.lower().replace(' ', '-')}"] = link(i, t)
    for k, v in files.items():
        (OUT / f"{k}.svg").write_text(v, encoding="utf-8")
        print(f"{k}.svg  {len(v)//1024} KB")


if __name__ == "__main__":
    main()
