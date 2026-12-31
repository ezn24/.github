"""Render the profile README artwork. Text becomes paths, so it looks the same everywhere.
Needs: pip install fonttools; Inter and Noto Sans CJK installed."""
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = Path(__file__).resolve().parent.parent / "assets"
I = "/usr/share/fonts/opentype/inter/"
FONTS = {
    "display": TTFont(I + "InterDisplay-Bold.otf"),
    "semi": TTFont(I + "Inter-SemiBold.otf"),
    "text": TTFont(I + "Inter-Medium.otf"),
    "cjk": TTFont("/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc", fontNumber=4),
    "cjkb": TTFont("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", fontNumber=4),
}
THEMES = {
    "light": dict(ink="#101014", muted="#5f6068", line="#d0d3da", accent="#577df2", panel="#f5f6f9"),
    "dark": dict(ink="#f2f1ee", muted="#a7a6a8", line="#343841", accent="#7596ff", panel="#15181f"),
}

def text(s, x, y, size, fill, font="text", track=0, anchor="start", attrs=""):
    fallback = "cjkb" if font in ("display", "semi") else "cjk"
    runs, w = [], 0
    for ch in s:
        f = FONTS[font]
        if ord(ch) not in f.getBestCmap():
            f = FONTS[fallback]
        g = f.getBestCmap()[ord(ch)]
        k = size / f["head"].unitsPerEm
        runs.append((f, g, k, w))
        w += f["hmtx"][g][0] * k + track
    w -= track
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    d = ""
    for f, g, k, off in runs:
        gs = f.getGlyphSet()
        p = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(p, (k, 0, 0, -k, x + off, y)))
        d += p.getCommands()
    return f'<path fill="{fill}" {attrs} d="{d}"/>', w

def T(*a, **k): return text(*a, **k)[0]

def wrap(w, h, title, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{"<style>"+style+"</style>" if style else ""}{body}</svg>\n')

def label(c, n, left, right, y=22, w=900):
    b, lw = text(n, 0, y, 13, c["accent"], "semi", .6)
    return (b + T(left, lw + 10, y, 13, c["muted"], "text", .9)
            + T(right, w, y, 13, c["muted"], "text", .9, "end")
            + f'<path d="M0 {y+14}H{w}" stroke="{c["line"]}"/>')

def hero(c):
    b = label(c, "01", "HELLO, WORLD", "EZN24.GITHUB.IO ↗")
    size, y = 104, 148
    _, w1 = text("Just a", 0, y, size, "", "display", -4)
    _, w2 = text("user.", 0, y, size, "", "display", -2)
    x = (900 - w1 - 28 - w2) / 2
    b += T("Just a", x, y, size, c["ink"], "display", -4)
    b += T("user.", x + w1 + 28, y, size, c["accent"], "display", -2,
           attrs=f'fill-opacity="0" stroke="{c["accent"]}" stroke-width="2.2" stroke-linejoin="round" class="u" pathLength="1000"')
    b += T("讓日常用的軟體，更順手一點。", 450, 206, 25, c["ink"], "semi", 1, "middle")
    b += T("Making everyday software feel a little better.", 450, 240, 20, c["muted"], "text", 0, "middle")
    b += f'<path d="M0 278H900" stroke="{c["line"]}"/>'
    for i in range(0, 46):
        b += f'<path d="M{i*20} 278v{12 if i%5==0 else 6}" stroke="{c["accent"] if i%5==0 else c["line"]}"/>'
    css = ("@media(prefers-reduced-motion:no-preference){.u{stroke-dasharray:1000;animation:d 2.4s ease-out both}}"
           "@keyframes d{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}")
    return wrap(900, 300, "Just a user. 讓日常用的軟體，更順手一點。", b, css)

def droidcar(c):
    b = label(c, "04", "NOW BUILDING", "KOTLIN · ANDROID")
    b += ('<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#101B3D"/><stop offset="1" stop-color="#0B7A86"/></linearGradient>'
          '<clipPath id="m"><rect x="508" y="80" width="236" height="176" rx="12"/></clipPath></defs>')
    b += T("DroidCar", -2, 126, 48, c["ink"], "display", -1.4)
    b += T("Android 手機，直接連上", 0, 174, 22, c["ink"], "semi")
    b += T("CarPlay 車機。免 root。", 0, 205, 22, c["ink"], "semi")
    b += T("CarPlay head units, from Android. No root.", 0, 245, 18, c["muted"])
    # head unit, drawn from the DroidCar icon's own palette
    b += '<rect x="440" y="64" width="460" height="208" rx="24" fill="url(#g)"/>'
    b += '<rect x="456" y="80" width="38" height="176" rx="12" fill="#fff" fill-opacity=".12"/>'
    for y, col in ((92, "#17A2B0"), (124, "#6A5CFF"), (156, "#FFC94D")):
        b += f'<rect x="463" y="{y}" width="24" height="24" rx="7" fill="{col}"/>'
    b += '<path d="M467 238v-9l8-7 8 7v9z" fill="none" stroke="#F5F8FF" stroke-width="2" stroke-linejoin="round"/>'
    b += ('<g clip-path="url(#m)"><rect x="508" y="80" width="236" height="176" fill="#17A2B0"/>'
          '<g fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="7"><path d="M500 122 750 92M500 178 750 148M500 236 750 206M560 70 584 266M632 70 656 266M704 70 728 266"/></g>'
          '<path d="M540 236C592 226 582 186 630 174S682 138 700 112" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="7" stroke-linecap="round"/>'
          '<path class="r" pathLength="100" d="M540 236C592 226 582 186 630 174S682 138 700 112" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
          '<circle cx="540" cy="236" r="8" fill="#101B3D" stroke="#fff" stroke-width="4"/><circle cx="700" cy="112" r="10" fill="#FFC94D"/></g>')
    b += '<rect x="758" y="80" width="126" height="176" rx="12" fill="#F5F8FF"/><rect x="789" y="96" width="64" height="64" rx="10" fill="#6A5CFF"/>'
    b += '<path d="M813 140v-24l18-4v24" fill="none" stroke="#fff" stroke-width="4"/><circle cx="809" cy="140" r="5" fill="#fff"/><circle cx="827" cy="136" r="5" fill="#fff"/>'
    b += '<rect x="776" y="176" width="90" height="5" rx="2.5" fill="#DCE3F0"/><rect x="776" y="176" width="38" height="5" rx="2.5" fill="#17A2B0"/>'
    b += '<path d="M814 202v30l24-15zM794 208v18l-15-9zM848 208v18l15-9z" fill="#1E2A44"/>'
    css = ("@media(prefers-reduced-motion:no-preference){.r{stroke-dasharray:100;animation:d 2.6s .4s ease-in-out both}}"
           "@keyframes d{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}")
    return wrap(900, 284, "DroidCar: connect an Android phone to a CarPlay head unit, no root", b, css)

ICONS = {
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18"/>',
    "spark": '<path d="M11 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM19 16v5M16.500 18.500h5"/>',
    "flask": '<path d="M9 3h6M10 3v6L4.500 18.500A1.700 1.700 0 0 0 6 21h12a1.700 1.700 0 0 0 1.500-2.500L14 9V3M7.500 15h9"/>',
    "sliders": '<path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="3"/><circle cx="8" cy="17" r="3"/>',
}

# Reading text in parts 1 and 2: 17 on desktop, 15 on phones.
def flow(s, width, size, font):
    """Break a line to fit: between words in English, between characters in Chinese."""
    parts = re.findall(r"[\x21-\x7e\u2014]+ ?|.", s)
    lines, cur = [], ""
    for part in parts:
        if cur and text(cur + part.rstrip(), 0, 0, size, "", font)[1] > width and part not in "，。、」":
            lines.append(cur.rstrip())
            cur = ""
        cur += part
    return lines + [cur.rstrip()]

def para(s, x, y, width, size, lead, fill, font="text", anchor="start"):
    out = ""
    for ln in flow(s, width, size, font):
        out += T(ln, x, y, size, fill, font, anchor=anchor)
        y += lead
    return out, y

ABOUT = [
    ("我並不是專業開發者，至少目前還不是。", "I'm not a professional developer — at least not yet."),
    ("比起從工程角度出發，我更常從「實際使用者」的角度去思考問題。", "Rather than approaching things purely from engineering, I usually think from the perspective of someone actually using the app."),
    ("我也正在學習開發，所以很多東西可能還不夠成熟、簡單，甚至有點粗糙。", "I'm still learning development, so some of my projects may be simple, rough around the edges, or experimental."),
    ("但幾乎所有靈感，都來自我真的在使用這些東西。", "But almost every idea comes from actually using the software myself."),
]
FOCUS = [
    ("globe", "開源項目的翻譯與本地化", "Open source localization"),
    ("spark", "改善使用體驗的小修改", "Small UX improvements"),
    ("flask", "自己想到的實驗性功能", "Experimental ideas"),
    ("sliders", "把「感覺哪裡怪怪的」變得更順手", "Tiny tweaks that make apps feel better"),
]
ROWS = [("系統 OS", ["Windows", "Linux", "Android", "iOS"]), ("語言 Languages", ["繁體中文", "廣東話", "简体中文", "English"])]
SPONSOR = ("如果我的項目或翻譯有幫到你，歡迎贊助一些 token，支持我繼續做下去。", "If my projects or translations have helped you, sponsor some tokens to keep them going.")

# Flat two- or three-colour prints: no glows, shadows or colour blobs. Generic devices, no brand logos.
def art(name, W, H):
    cx, cy = W / 2, H / 2
    R = lambda x, y, w, h, f, rx=0, more="": f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {more}/>'
    L = lambda d, col, w, more="": f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" {more}/>'
    G = lambda s, size, f, dy=0: T(s, cx, cy + size * .37 + dy, size, f, "display", -1 if len(s) > 1 else 0, "middle")
    if name == "Windows":
        def win(x, y, body, bar, mark):
            return (R(x, y, 48, 33, body, 2.5) + f'<path d="M{x} {y+8}V{y+2.5}a2.5 2.5 0 0 1 2.5-2.5h43a2.5 2.5 0 0 1 2.5 2.5v5.500z" fill="{bar}"/>'
                    + L(f"M{x+27.5} {y+4.2}h4M{x+41} {y+2.2}l4 4M{x+45} {y+2.2}l-4 4", mark, 1.2) + R(x + 34.5, y + 2.2, 4, 4, "none", 0, f'stroke="{mark}" stroke-width="1.2"'))
        x, y = cx - 31, cy - 23
        return (R(0, 0, W, H, "#2466B3") + win(x, y, "#5B97D9", "#93C1F0", "#2466B3") + win(x + 14, y + 13, "#FFF8EA", "#123D73", "#FFF8EA")
                + R(x + 20, y + 27, 22, 3, "#2466B3") + R(x + 20, y + 33, 34, 3, "#93C1F0") + R(x + 20, y + 39, 28, 3, "#93C1F0"))
    if name == "Linux":
        return R(0, 0, W, H, "#26252B") + L(f"M{cx-19} {cy-11}l11 11-11 11", "#F7BC2F", 5) + L(f"M{cx} {cy+11}h20", "#FFF8EA", 5)
    if name == "Android":
        x = cx - 16
        dots = "".join(f'<circle cx="{x+8+k*8}" cy="{47+j*9}" r="2.8" fill="{"#F7BC2F" if (j, k) == (0, 1) else "#FFFDF0"}"/>' for j in range(2) for k in range(3))
        return (R(0, 0, W, H, "#1E8755") + R(x, 11, 32, 70, "#0E3B26", 5) + R(x + 2.5, 13.5, 27, 70, "#B5E5A4", 3) + f'<circle cx="{cx}" cy="17.500" r="1.6" fill="#0E3B26"/>'
                + T("12", cx, 32, 11, "#0E3B26", "semi", 0, "middle") + R(x + 5.5, 36, 21, 5, "#FFFDF0", 2.5) + dots)
    if name == "iOS":
        x = cx - 16
        return (R(0, 0, W, H, "#8797B8") + R(x, 11, 32, 70, "#1F2026", 7) + R(x + 3, 14, 26, 70, "#FBFAF6", 4.5) + R(cx - 5, 17, 10, 3.4, "#1F2026", 1.7)
                + T("9:41", cx, 38, 10.5, "#1F2026", "semi", 0, "middle") + R(x + 7, 45, 18, 3, "#8797B8") + R(x + 7, 51, 12, 3, "#8797B8"))
    if name == "繁體中文":  # seal on paper
        return (R(0, 0, W, H, "#EDC586") + f'<g transform="rotate(-3 {cx} {cy})">' + R(cx - 21, cy - 21, 42, 42, "#C43A28", 2.5) + G("繁", 33, "#FFF3DE") + "</g>")
    if name == "廣東話":  # shop sign hung from a bracket
        return (R(0, 0, W, H, "#43327A") + L(f"M{cx-34} 9H{cx+34}M{cx-15} 9v7M{cx+15} 9v7", "#A99BDB", 2) + R(cx - 22, 16, 44, 41, "#F5BE41", 2)
                + R(cx - 19, 19, 38, 35, "none", 1, 'stroke="#43327A" stroke-width="1.2"') + G("粵", 29, "#A8261F", 36.5 - cy))
    if name == "简体中文":  # copybook grid
        return (R(0, 0, W, H, "#7FBF9B") + R(cx - 23, cy - 23, 46, 46, "#FFFBEF", 0, 'stroke="#CC4A38" stroke-width="1.5"')
                + L(f"M{cx} {cy-23}v46M{cx-23} {cy}h46", "#CC4A38", 1, 'stroke-dasharray="3 3" stroke-opacity=".7"') + G("简", 37, "#1C3529"))
    return (R(0, 0, W, H, "#3D6CC6") + "".join(L(f"M0 {cy+d:.1f}H{W:.1f}", col, 1.2, m) for d, col, m in ((-16, "#A9C5F7", ""), (-1, "#A9C5F7", 'stroke-dasharray="4 3"'), (15.5, "#FF9C88", "")))
            + G("En", 43, "#FFF3D6"))

def about(c, phone=False):
    """Text on the left, focus list on the right, in the same columns as part 3. No panels."""
    w, size, lead, head = (400, 15, 23, 20) if phone else (900, 17, 26, 22)
    col, rx, rw = (400, 0, 400) if phone else (424, 470, 430)
    b, top = label(c, "03", "THE PERSON BEHIND", "A WORK IN PROGRESS", w=w), 72 if phone else 84
    y = top
    for ln in ("我並不是專業開發者，", "至少目前還不是。"):
        b += T(ln, 0, y, head, c["ink"], "semi"); y += head + 9
    o, y = para(ABOUT[0][1], 0, y + 3, col, size, lead, c["muted"]); b += o
    y += 14
    for zh, en in ABOUT[1:]:
        o, y = para(zh, 0, y, col, size, lead, c["ink"]); b += o
        o, y = para(en, 0, y, col, size, lead, c["muted"]); b += o
        y += 13
    bottom = y - 13 - lead
    y = y + 28 if phone else top
    b += T("我主要會參與", rx, y, head, c["ink"], "semi")
    y += head + 9
    b += T("Most of my contributions are related to", rx, y, size, c["muted"])
    y += 22
    step = 72 if phone else (bottom + 14 - y) / len(FOCUS)
    for icon, zh, en in FOCUS:
        m = y + step / 2
        b += f'<path d="M{rx} {y:.1f}h{rw}" stroke="{c["line"]}"/>'
        b += f'<g transform="translate({rx} {m-14:.1f}) scale(1.16)" fill="none" stroke="{c["accent"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
        b += T(zh, rx + 46, m - 5, size, c["ink"], "semi") + T(en, rx + 46, m + size + 2, size, c["muted"])
        y += step
    y = y if phone else bottom + 16
    return wrap(w, round(y), "關於我 About", b)

def setup(c, phone=False):
    """OS and languages: a small flat print each, with the name underneath."""
    w, head = (400, 20) if phone else (900, 22)
    gap, th, ns = (8, 62, 13) if phone else (10, 64, 15)
    b, y = label(c, "02", "WHAT I USE, WHAT I SPEAK", "EVERY DAY", w=w), 72 if phone else 84
    for n, (name, vals) in enumerate(ROWS):
        x, cw = (0, w) if phone else ((0, 424), (470, 430))[n]
        tw, ty = (cw - gap * (len(vals) - 1)) / len(vals), y + 18
        b += T(name, x, y, head, c["ink"], "semi")
        for k, v in enumerate(vals):
            tx = x + k * (tw + gap)
            b += (f'<g transform="translate({tx:.1f} {ty:.1f})"><clipPath id="c{n}{k}"><rect width="{tw:.1f}" height="{th}" rx="8"/></clipPath>'
                  f'<g clip-path="url(#c{n}{k})">{art(v, tw, th)}</g></g>')
            b += T(v, tx + tw / 2, ty + th + 21, ns, c["ink"], "semi", anchor="middle")
        if phone:
            y += 18 + th + 60
    y += -28 if phone else 18 + th + 30
    return wrap(w, round(y), "系統與語言 OS and languages", b)

def sponsor_text(c, phone=False):
    w, size, lead = (400, 15, 23) if phone else (900, 17, 26)
    b, y = "", 24
    for s, col in zip(SPONSOR, (c["ink"], c["muted"])):
        o, y = para(s, w / 2, y, w, size, lead, col, anchor="middle"); b += o
    return wrap(w, y - lead + 12, SPONSOR[0], b)

def sponsor(c, title, sub, kind, icon, phone=False):
    """Solid button in a softened service colour: one flat colour, one oversized cropped mark, white icon tile."""
    colour, deep = {"heart": ("#C64F89", "#B23F77"), "cup": ("#CB5F47", "#B74F38")}[kind]
    w, h, size, ix = (196, 64, 15, 12) if phone else (444, 76, 17, 18)
    m, box = h / 2, 36 if phone else 44
    tx = ix + box + (10 if phone else 16)
    big = "" if phone else f'<g transform="translate({w-(168 if kind == "heart" else 138)} -26) rotate(-10 55 55) scale(4.9)" fill="{deep if kind == "heart" else "none"}" stroke="{deep}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
    b = (f'<clipPath id="k"><rect width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#k)"><rect width="{w}" height="{h}" fill="{colour}"/>{big}</g>'
         f'<rect x="{ix}" y="{m-box/2}" width="{box}" height="{box}" rx="8" fill="#fff"/>'
         f'<g transform="translate({ix+box/2-12} {m-12})" fill="{colour if kind == "heart" else "none"}" stroke="{colour}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">{icon}</g>')
    b += T(title, tx, m - 5, size, "#fff", "semi") + T(sub.split(" ")[0] if phone else sub, tx, m + size + 1, size, "#fff")
    if not phone:
        b += f'<path d="M406 {m+6}l12-12M408 {m-6}h10v10" fill="none" stroke="#fff" stroke-width="2.2"/>'
    return wrap(w, h, title, b)

HEART = '<path d="M12 20.500C5 15.500 3 12 3 8.800A4.700 4.700 0 0 1 12 6.900 4.700 4.700 0 0 1 21 8.800C21 12 19 15.500 12 20.500z"/>'
CUP = '<path d="M4 9h13v7a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4zM17 11h1.500a2.500 2.500 0 0 1 0 5H17M8 3v2.500M12.500 3v2.500"/>'

for name, c in THEMES.items():
    files = {
        "hero": hero(c),
        "about": about(c),
        "about-phone": about(c, True),
        "setup": setup(c),
        "setup-phone": setup(c, True),
        "sponsor-text": sponsor_text(c),
        "sponsor-text-phone": sponsor_text(c, True),
        "droidcar": droidcar(c),
        "sponsor-github": sponsor(c, "GitHub Sponsors", "贊助 Sponsor", "heart", HEART),
        "sponsor-github-phone": sponsor(c, "GitHub Sponsors", "贊助 Sponsor", "heart", HEART, True),
        "sponsor-kofi": sponsor(c, "Ko-fi", "請我喝杯咖啡 Buy me a coffee", "cup", CUP),
        "sponsor-kofi-phone": sponsor(c, "Ko-fi", "請我喝杯咖啡 Buy me a coffee", "cup", CUP, True),
        "translation": wrap(900, 58, "Lost? In translation", label(c, "05", "LOST? IN TRANSLATION", "WEBLATE · CROWDIN")),
        "play": wrap(900, 42, "Play", label(c, "06", "COMMITS, BUT PLAYABLE", "STILL LEARNING, STILL MAKING")),
    }
    for f, svg in files.items():
        (OUT / f"{f}-{name}.svg").write_text(svg, encoding="utf-8")
