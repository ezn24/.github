"""Render the profile README artwork. Text becomes paths, so it looks the same everywhere.
Needs: pip install fonttools; Inter and Noto Sans CJK installed."""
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
    "mono": TTFont("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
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
    b, lw = text(n, 0, y, 14, c["accent"], "mono", 1)
    return (b + T(left, lw + 16, y, 14, c["muted"], "mono", 1)
            + T(right, w, y, 14, c["muted"], "mono", 1, "end")
            + f'<path d="M0 {y+17}H{w}" stroke="{c["line"]}"/>')

def hero(c):
    b = label(c, "01", "/ HELLO, WORLD", "OPEN SOURCE · LOCALIZATION")
    size, y = 148, 196
    _, w1 = text("Just a", 0, y, size, "", "display", -6)
    _, w2 = text("user.", 0, y, size, "", "display", -2)
    x = (900 - w1 - 38 - w2) / 2
    b += T("Just a", x, y, size, c["ink"], "display", -6)
    b += T("user.", x + w1 + 38, y, size, c["accent"], "display", -2,
           attrs=f'fill-opacity="0" stroke="{c["accent"]}" stroke-width="2.6" stroke-linejoin="round" class="u" pathLength="1000"')
    b += T("讓日常用的軟體，更順手一點。", 450, 272, 31, c["ink"], "semi", 1, "middle")
    b += T("Making everyday software feel a little better.", 450, 314, 23, c["muted"], "text", 0, "middle")
    b += f'<path d="M0 362H900" stroke="{c["line"]}"/>'
    for i in range(0, 46):
        b += f'<path d="M{i*20} 362v{12 if i%5==0 else 6}" stroke="{c["accent"] if i%5==0 else c["line"]}"/>'
    css = ("@media(prefers-reduced-motion:no-preference){.u{stroke-dasharray:1000;animation:d 2.4s ease-out both}}"
           "@keyframes d{from{stroke-dashoffset:1000}to{stroke-dashoffset:0}}")
    return wrap(900, 384, "Just a user. 讓日常用的軟體，更順手一點。", b, css)

def droidcar(c):
    b = label(c, "03", "/ NOW BUILDING", "KOTLIN · ANDROID")
    b += ('<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop stop-color="#101B3D"/><stop offset="1" stop-color="#0B7A86"/></linearGradient>'
          '<clipPath id="m"><rect x="508" y="80" width="236" height="176" rx="12"/></clipPath></defs>')
    b += T("DroidCar", -3, 128, 66, c["ink"], "display", -2)
    b += T("Android 手機，直接連上", 0, 180, 27, c["ink"], "semi")
    b += T("CarPlay 車機。免 root。", 0, 216, 27, c["ink"], "semi")
    b += T("CarPlay head units, from Android. No root.", 0, 259, 20, c["muted"])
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

def focus(c):
    items = [
        ("globe", "開源項目的翻譯與本地化", "Open source localization"),
        ("spark", "改善使用體驗的小修改", "Small UX improvements"),
        ("flask", "自己想到的實驗性功能", "Experimental ideas"),
        ("sliders", "把「感覺哪裡怪怪的」變得更順手", "Tiny tweaks that make apps feel better"),
    ]
    b = T("我主要會參與", 0, 22, 19, c["ink"], "semi") + T("Most of my contributions are related to", 900, 22, 17, c["muted"], anchor="end")
    for i, (icon, zh, en) in enumerate(items):
        x, y = (i % 2) * 456, 40 + (i // 2) * 84
        b += f'<rect x="{x+.5}" y="{y+.5}" width="443" height="71" rx="12" fill="{c["panel"]}" stroke="{c["line"]}"/>'
        b += f'<g transform="translate({x+18} {y+23}) scale(1.08)" fill="none" stroke="{c["accent"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>'
        b += T(zh, x + 60, y + 31, 19, c["ink"], "semi") + T(en, x + 60, y + 55, 17, c["muted"])
    rows = [("系統 OS", ["Windows", "Linux", "Android", "iOS"]), ("語言 Languages", ["繁體中文", "廣東話", "简体中文", "English"])]
    for r, (name, vals) in enumerate(rows):
        y = 242 + r * 38
        b += T(name, 0, y, 17, c["muted"])
        for j, v in enumerate(vals):
            b += T(v, 232 + j * 178, y, 18, c["ink"], "semi")
        if r == 0:
            b += f'<path d="M0 {y+14}H900" stroke="{c["line"]}"/>'
    return wrap(900, 292, "貢獻方向、使用系統與語言", b)

def sponsor(c, title, sub, color, icon):
    b = f'<rect x=".5" y=".5" width="443" height="71" rx="12" fill="{c["panel"]}" stroke="{c["line"]}"/>'
    b += f'<g transform="translate(18 23) scale(1.08)" fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
    b += T(title, 60, 31, 19, c["ink"], "semi") + T(sub, 60, 55, 17, c["muted"])
    b += f'<path d="M408 42l12-12M410 30h10v10" fill="none" stroke="{c["muted"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return wrap(444, 72, title, b)

HEART = '<path d="M12 20.500C5 15.500 3 12 3 8.800A4.700 4.700 0 0 1 12 6.900 4.700 4.700 0 0 1 21 8.800C21 12 19 15.500 12 20.500z"/>'
CUP = '<path d="M4 9h13v7a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4zM17 11h1.500a2.500 2.500 0 0 1 0 5H17M8 3v2.500M12.500 3v2.500"/>'

for name, c in THEMES.items():
    files = {
        "hero": hero(c),
        "about": wrap(900, 42, "About", label(c, "02", "/ THE PERSON BEHIND", "A WORK IN PROGRESS")),
        "focus": focus(c),
        "droidcar": droidcar(c),
        "sponsor-github": sponsor(c, "GitHub Sponsors", "贊助 Sponsor", "#ea4aaa", HEART),
        "sponsor-kofi": sponsor(c, "Ko-fi", "請我喝杯咖啡 Buy me a coffee", "#ff5e5b", CUP),
        "translation": wrap(900, 58, "Lost? In translation", label(c, "04", "/ LOST? IN TRANSLATION", "WEBLATE · CROWDIN")),
        "play": wrap(900, 42, "Play", label(c, "05", "/ COMMITS, BUT PLAYABLE", "STILL LEARNING, STILL MAKING")),
    }
    for f, svg in files.items():
        (OUT / f"{f}-{name}.svg").write_text(svg, encoding="utf-8")
