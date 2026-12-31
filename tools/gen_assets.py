"""Regenerate every SVG in ../assets for the profile README.

Edit the CONTENT section below, then run (from the repository root):

    python tools/gen_assets.py

Setup and details: tools/README.md
"""
import base64
import html
import io
import os
import re

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
NM = os.path.join(HERE, "node_modules")

# =====================================================================
# CONTENT: edit here
# =====================================================================
HERO = dict(
    name="이현정",
    en="Hyunjung Lee",
    line="누가 무엇에 접근할 수 있는지부터 설계합니다.",
    sub="권한 설계부터 CI까지, 안전하게 굴러가는 서비스를 만듭니다.",
    # Phone version: lines broken by hand so they stay large.
    line_m=["누가 무엇에 접근할 수 있는지부터", "설계합니다."],
    sub_m=["권한 설계부터 CI까지,", "안전하게 굴러가는 서비스를 만듭니다."],
)

EMAIL = "lhj020731@gmail.com"

TIMELINE = [
    ("2021", ["동아리 운영진", "SW 교육 봉사"]),
    ("2022", ["동아리 공동회장", "ACK 최우수상"]),
    ("2023", ["ISMS-P 모의 컨설팅", "해커톤 장려상"]),
    ("2024", ["CISC-S 논문", "정보처리기사"]),
    ("2025", ["학부 졸업", "WEARUP", "DreamLens"]),
    ("2026", ["SKALA 4기", "TAKI"]),
]

# Project names, drawn in the accent colour (README text cannot be coloured).
# The description, team info and stack live in README.md.
PROJECTS = ["TAKI", "DreamLens", "WEARUP"]

# TAKI: how a change reached main. (title, note); the last step is highlighted.
TAKI_FLOW = [
    ("Pull Request", "기능 브랜치에서 작성"),
    ("GitHub Actions CI", "자동 검사"),
    ("CODEOWNERS", "담당자 리뷰"),
    ("main 병합", "브랜치 보호 룰셋 6개"),
]

# Colours follow GitHub's light and dark themes; backgrounds are translucent tints.
THEMES = {
    "light": dict(bg="#1f2328", op=".04", line="#d1d9e0", text="#1f2328", sub="#59636e", muted="#8c959f",
                  acc="#1a7f37", on_acc="#ffffff"),
    "dark": dict(bg="#ffffff", op=".045", line="#3d444d", text="#f0f6fc", sub="#9198a1", muted="#6e7681",
                 acc="#3fb950", on_acc="#0d1117"),
}

# =====================================================================
# Fonts: only the glyphs each SVG uses are embedded, so it looks the same everywhere.
# =====================================================================
PD = {w: os.path.join(NM, "pretendard/dist/public/static", f"Pretendard-{n}.otf")
      for w, n in {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold"}.items()}
JB = {w: os.path.join(NM, "@fontsource/jetbrains-mono/files", f"jetbrains-mono-latin-{w}-normal.woff2")
      for w in (400, 500, 700)}
E = html.escape


def subset_b64(path, chars):
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga"]
    opts.name_IDs = []
    opts.notdef_outline = True
    font = TTFont(path)
    s = subset.Subsetter(opts)
    s.populate(text="".join(sorted(chars)))
    s.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def svg(w, h, body, label):
    """Wrap body in an <svg>, embedding the font weights and glyphs it uses."""
    def weight(toks, default):
        return next((int(t[1:]) for t in toks if re.fullmatch(r"w\d00", t)), default)

    need = {"PD": {}, "JB": {}}
    for cls, inner in re.findall(r'<text[^>]*class="([^"]*)"[^>]*>(.*?)</text>', body, re.S):
        toks = cls.split()
        fam = "PD" if "PD" in toks else "JB"
        pw = weight(toks, 400)
        need[fam].setdefault(pw, set()).update(html.unescape(re.sub(r"<[^>]+>", "", inner)))
        for tcls, ttxt in re.findall(r'<tspan[^>]*class="([^"]*)"[^>]*>([^<]*)', inner):
            need[fam].setdefault(weight(tcls.split(), pw), set()).update(html.unescape(ttxt))
    faces = []
    for fam, table in (("PD", PD), ("JB", JB)):
        for wt, chars in sorted(need[fam].items()):
            chars = {c for c in chars if not c.isspace()} | {" "}
            src = table.get(wt) or table[min(table, key=lambda k: abs(k - wt))]
            faces.append(f"@font-face{{font-family:{fam};font-weight:{wt};"
                         f"src:url(data:font/woff2;base64,{subset_b64(src, chars)}) format('woff2')}}")
    weights = sorted({int(m) for m in re.findall(r'\bw(\d00)\b', body)})
    css = "".join(faces) + ".PD{font-family:PD,sans-serif}.JB{font-family:JB,monospace}" + \
        "".join(f".w{x}{{font-weight:{x}}}" for x in weights)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{html.escape(label)}"><style>{css}</style>{body}</svg>')


_PD_MED = TTFont(PD[500])
_CMAP, _HMTX, _UPM = _PD_MED.getBestCmap(), _PD_MED["hmtx"], _PD_MED["head"].unitsPerEm


def text_w(s, size):
    return sum(_HMTX[_CMAP[ord(c)]][0] if ord(c) in _CMAP else _UPM * .5 for c in s) * size / _UPM


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def write(name, theme, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
        f.write(content)


# =====================================================================
# Banner (hero)
# =====================================================================
def hero(t):
    body = f'''<rect width="1280" height="412" rx="16" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="68" y="194" class="PD w800" font-size="136" fill="{t['text']}" letter-spacing="-4">{E(HERO['name'])}<tspan class="w400" font-size="44" fill="{t['sub']}" dx="30" letter-spacing="0">{E(HERO['en'])}</tspan></text>
<line x1="76" y1="242" x2="1204" y2="242" stroke="{t['line']}" stroke-width="2"/>
<text x="76" y="310" class="PD w700" font-size="42" fill="{t['text']}" letter-spacing="-.5">{E(HERO['line'])}</text>
<text x="77" y="358" class="PD w500" font-size="28" fill="{t['sub']}">{E(HERO['sub'])}</text>'''
    return svg(1280, 412, body, f"{HERO['name']} {HERO['en']}. {HERO['line']} {HERO['sub']}")


def hero_mobile(t):
    lines = "".join(f'<text x="44" y="{322 + i * 52}" class="PD w700" font-size="38" fill="{t["text"]}" letter-spacing="-.5">{E(s)}</text>'
                    for i, s in enumerate(HERO["line_m"]))
    y_sub = 322 + len(HERO["line_m"]) * 52 + 10
    subs = "".join(f'<text x="45" y="{y_sub + i * 40}" class="PD w500" font-size="28" fill="{t["sub"]}">{E(s)}</text>'
                   for i, s in enumerate(HERO["sub_m"]))
    H = y_sub + (len(HERO["sub_m"]) - 1) * 40 + 52
    body = f'''<rect width="720" height="{H}" rx="16" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="38" y="160" class="PD w800" font-size="118" fill="{t['text']}" letter-spacing="-3">{E(HERO['name'])}</text>
<text x="44" y="218" class="PD w400" font-size="40" fill="{t['sub']}">{E(HERO['en'])}</text>
<line x1="44" y1="258" x2="676" y2="258" stroke="{t['line']}" stroke-width="2"/>
{lines}{subs}'''
    return svg(720, H, body, f"{HERO['name']} {HERO['en']}. {HERO['line']} {HERO['sub']}")


# =====================================================================
# Contact button
# =====================================================================
def contact(t, fs=22, h=46):
    ic = fs * 1.05
    pad = fs * .75
    w = pad + ic + fs * .5 + text_w(EMAIL, fs) + pad
    ix, iy = pad, (h - ic * .74) / 2
    env_w, env_h = ic, ic * .74
    body = (f'<rect x="1" y="1" width="{w:.1f}" height="{h}" rx="{h / 2:.1f}" fill="{t["acc"]}"/>'
            f'<rect x="{ix + 1:.1f}" y="{iy + 1:.1f}" width="{env_w:.1f}" height="{env_h:.1f}" rx="2.5" fill="none" stroke="{t["on_acc"]}" stroke-width="2"/>'
            f'<path d="M{ix + 2:.1f} {iy + 3:.1f} L{ix + 1 + env_w / 2:.1f} {iy + 1 + env_h * .6:.1f} L{ix + env_w:.1f} {iy + 3:.1f}" fill="none" stroke="{t["on_acc"]}" stroke-width="2" stroke-linejoin="round"/>'
            f'<text x="{ix + ic + fs * .5 + 1:.1f}" y="{1 + h / 2 + fs * .36:.1f}" class="PD w600" font-size="{fs}" fill="{t["on_acc"]}">{E(EMAIL)}</text>')
    return svg(int(w + 2), h + 2, body, f"Email {EMAIL}")


# =====================================================================
# Timeline
# =====================================================================
def _timeline(t, W, pad, cols, top, row_h, year_fs, item_fs, item_gap, dot_r):
    colw = (W - 2 * pad) / cols
    rows = [TIMELINE[i:i + cols] for i in range(0, len(TIMELINE), cols)]
    H = top + row_h * len(rows)
    parts = [f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}" fill-opacity="{t["op"]}"/>']
    for r, row in enumerate(rows):
        y0 = top + r * row_h
        ly = y0 + year_fs * 1.8
        parts.append(f'<line x1="{pad}" y1="{ly:.0f}" x2="{W - pad}" y2="{ly:.0f}" stroke="{t["line"]}" stroke-width="3"/>')
        for c, (year, items) in enumerate(row):
            x = pad + colw * c + 10
            last = (r, c) == (len(rows) - 1, len(row) - 1)
            parts.append(f'<text x="{x - 2:.0f}" y="{y0 + year_fs * 1.05:.0f}" class="PD w800" font-size="{year_fs}" fill="{t["acc"] if last else t["text"]}">{year}</text>')
            if last:
                parts.append(f'<circle cx="{x + 7:.0f}" cy="{ly:.0f}" r="{dot_r * 1.8:.0f}" fill="{t["acc"]}" fill-opacity=".25"/>')
            parts.append(f'<circle cx="{x + 7:.0f}" cy="{ly:.0f}" r="{dot_r}" fill="{t["acc"] if last else t["muted"]}"/>')
            for j, item in enumerate(items):
                if text_w(item, item_fs) > colw - 16:
                    raise ValueError(f"timeline item too wide: {item!r}")
                parts.append(f'<text x="{x:.0f}" y="{ly + item_fs * 2.1 + j * item_gap:.0f}" class="PD w500" font-size="{item_fs}" fill="{t["sub"]}">{E(item)}</text>')
    label = "Timeline: " + "; ".join(f"{y} " + ", ".join(it) for y, it in TIMELINE)
    return svg(W, H, "".join(parts), label)


def timeline(t):  # desktop: one row
    return _timeline(t, W=1280, pad=44, cols=len(TIMELINE), top=34, row_h=216,
                     year_fs=30, item_fs=22, item_gap=34, dot_r=6)


def timeline_mobile(t):  # phone: rows of two
    return _timeline(t, W=720, pad=28, cols=2, top=26, row_h=232,
                     year_fs=34, item_fs=29, item_gap=42, dot_r=7)


# =====================================================================
# Project names
# =====================================================================
def project_title(t, title, fs=34):
    w = int(text_w(title, fs) * 1.04 + 4)
    body = f'<text x="1" y="{fs * .95:.0f}" class="PD w700" font-size="{fs}" fill="{t["acc"]}">{E(title)}</text>'
    return svg(w, round(fs * 1.25), body, title)


# =====================================================================
# TAKI flow
# =====================================================================
def _flow_box(t, x, y, w, h, title, note, last, title_fs, note_fs):
    for s, fs in ((title, title_fs), (note, note_fs)):
        if text_w(s, fs) > w - 40:
            raise ValueError(f"flow text too wide: {s!r}")
    stroke = t["acc"] if last else t["line"]
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="12" fill="{t["bg"]}" fill-opacity="{t["op"]}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + w / 2:.1f}" y="{y + h * .44:.1f}" text-anchor="middle" class="PD w700" font-size="{title_fs}" fill="{t["acc"] if last else t["text"]}">{E(title)}</text>'
            f'<text x="{x + w / 2:.1f}" y="{y + h * .44 + note_fs * 1.5:.1f}" text-anchor="middle" class="PD w500" font-size="{note_fs}" fill="{t["sub"]}">{E(note)}</text>')


def _flow_label():
    return "TAKI 작업 흐름: " + " → ".join(f"{a} ({b})" for a, b in TAKI_FLOW)


def taki_flow(t):  # desktop: left to right
    W, H, gap, n = 1280, 132, 56, len(TAKI_FLOW)
    bw = (W - 4 - gap * (n - 1)) / n
    parts = []
    for i, (title, note) in enumerate(TAKI_FLOW):
        x = 2 + i * (bw + gap)
        parts.append(_flow_box(t, x, 2, bw, H - 4, title, note, i == n - 1, 26, 20))
        if i < n - 1:
            ax, ay = x + bw + 12, H / 2
            parts.append(f'<path d="M{ax:.1f} {ay:.1f} H{ax + gap - 26:.1f}" stroke="{t["muted"]}" stroke-width="2.5"/>'
                         f'<path d="M{ax + gap - 34:.1f} {ay - 7:.1f} L{ax + gap - 24:.1f} {ay:.1f} L{ax + gap - 34:.1f} {ay + 7:.1f}" fill="none" stroke="{t["muted"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    return svg(W, H, "".join(parts), _flow_label())


def taki_flow_mobile(t):  # phone: top to bottom
    W, bh, gap, n = 640, 96, 36, len(TAKI_FLOW)
    parts = []
    for i, (title, note) in enumerate(TAKI_FLOW):
        y = 2 + i * (bh + gap)
        parts.append(_flow_box(t, 2, y, W - 4, bh, title, note, i == n - 1, 29, 23))
        if i < n - 1:
            ax, ay = W / 2, y + bh + 8
            parts.append(f'<path d="M{ax} {ay:.1f} V{ay + gap - 18:.1f}" stroke="{t["muted"]}" stroke-width="3"/>'
                         f'<path d="M{ax - 8} {ay + gap - 26:.1f} L{ax} {ay + gap - 16:.1f} L{ax + 8} {ay + gap - 26:.1f}" fill="none" stroke="{t["muted"]}" stroke-width="3" stroke-linejoin="round"/>')
    H = 4 + n * bh + (n - 1) * gap
    return svg(W, H, "".join(parts), _flow_label())


# =====================================================================
def main():
    for theme, t in THEMES.items():
        write("hero", theme, hero(t))
        write("hero-m", theme, hero_mobile(t))
        write("contact", theme, contact(t))
        write("timeline", theme, timeline(t))
        write("timeline-m", theme, timeline_mobile(t))
        for title in PROJECTS:
            write(f"project-{slug(title)}", theme, project_title(t, title))
        write("taki-flow", theme, taki_flow(t))
        write("taki-flow-m", theme, taki_flow_mobile(t))
    print(f"wrote SVGs to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main()
