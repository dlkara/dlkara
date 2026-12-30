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
    roles="Backend · DevOps · Security",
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
    ("2023", ["ISMS-P 컨설팅", "포렌식 스터디", "해커톤 장려상", "KISA 리버싱"]),
    ("2024", ["CISC-S 논문", "KISA 중급 훈련", "정보처리기사"]),
    ("2025", ["학부 졸업", "WEARUP", "DreamLens", "SQLD"]),
    ("2026", ["SKALA 4기", "TAKI", "리눅스마스터"]),
]

# (file name, number, title, team info, stack). The one-line description lives in README.md.
PROJECTS = [
    ("project-taki", "01", "TAKI", "SKALA 최종 프로젝트 · 5인 팀 · 비공개", "Python  FastAPI  LangGraph  Docker  K8s"),
    ("project-dreamlens", "02", "DreamLens", "3인 팀 · 팀장 · 약 1개월", "Django  MySQL  OpenAI API  FAISS"),
    ("project-wearup", "03", "WEARUP", "3인 팀 · PM · 약 5주", "Spring Boot  Spring Security  MySQL  AWS"),
]

# Smaller bands inside "More projects". Same fields as PROJECTS.
PROJECTS_MORE = [
    ("project-guess-the-country", "04", "Guess The Country", "1인 개발 · 약 1주", "JavaScript  jQuery  Vercel Functions"),
    ("project-weathernow", "05", "WeatherNow", "1인 개발 · SKALA 과제 확장", "Vue 3  Pinia  Leaflet  Vite"),
]

# Tech chips: (label, simple-icons slug or None for a letter tile). Links live in README.md.
STACK = [
    ("Backend", [("Java", "openjdk"), ("Spring Boot", "springboot"), ("Spring Security", "springsecurity"),
                 ("Python", "python"), ("Django", "django"), ("FastAPI", "fastapi")]),
    ("DevOps", [("Docker", "docker"), ("Kubernetes", "kubernetes"), ("GitHub Actions", "githubactions"),
                ("AWS", "amazonaws"), ("Linux", "linux")]),
    ("Data", [("MySQL", "mysql"), ("PostgreSQL", "postgresql")]),
    ("AI", [("OpenAI API", "openai"), ("LangGraph", None), ("FAISS", "meta")]),
    ("Security", [("Wireshark", "wireshark"), ("GDB", "gnu"), ("IDA", None), ("x64dbg", None),
                  ("The Sleuth Kit", None)]),
    ("Frontend", [("Vue.js", "vuedotjs"), ("JavaScript", "javascript")]),
]

# Certifications, newest first: (file key, name, acquired, link). Links live in README.md.
CERTS = [
    ("linux-master", "리눅스마스터 2급", "2026.07", "https://www.ihd.or.kr"),
    ("sqld", "SQLD", "2025.06", "https://www.dataq.or.kr"),
    ("engineer-ip", "정보처리기사", "2024.06", "https://www.q-net.or.kr"),
    ("sc-900", "Microsoft SC-900", "2023.10", "https://learn.microsoft.com/credentials/certifications/security-compliance-and-identity-fundamentals/"),
]

# Skill map: filled dot for project columns, ring for practice/training columns.
MATRIX_COLS = ["TAKI", "DreamLens", "WEARUP", "SKALA 실습", "보안 활동"]
PROJECT_COLS = {"TAKI", "DreamLens", "WEARUP"}
MATRIX_ROWS = [
    ("Java · Spring Boot", {"WEARUP", "SKALA 실습"}),
    ("Spring Security", {"WEARUP"}),
    ("Python", {"DreamLens", "SKALA 실습"}),
    ("Django", {"DreamLens"}),
    ("MySQL", {"DreamLens", "WEARUP"}),
    ("Docker", {"TAKI", "SKALA 실습"}),
    ("Kubernetes", {"TAKI", "SKALA 실습"}),
    ("GitHub Actions", {"TAKI"}),
    ("AWS", {"WEARUP"}),
    ("OpenAI API", {"DreamLens"}),
    ("Wireshark · Sleuth Kit", {"보안 활동"}),
    ("GDB · IDA · x64dbg", {"보안 활동"}),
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


def icon_path(slug):
    if not slug:
        return None
    p = os.path.join(NM, "simple-icons/icons", f"{slug}.svg")
    if not os.path.exists(p):
        return None
    return re.search(r' d="([^"]+)"', open(p, encoding="utf-8").read()).group(1)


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
<text x="1204" y="76" text-anchor="end" class="PD w500" font-size="24" fill="{t['muted']}">{E(HERO['roles'])}</text>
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
    y_roles = y_sub + len(HERO["sub_m"]) * 40 + 34
    H = y_roles + 50
    body = f'''<rect width="720" height="{H}" rx="16" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="38" y="160" class="PD w800" font-size="118" fill="{t['text']}" letter-spacing="-3">{E(HERO['name'])}</text>
<text x="44" y="218" class="PD w400" font-size="40" fill="{t['sub']}">{E(HERO['en'])}</text>
<line x1="44" y1="258" x2="676" y2="258" stroke="{t['line']}" stroke-width="2"/>
{lines}{subs}
<text x="45" y="{y_roles}" class="PD w500" font-size="24" fill="{t['muted']}">{E(HERO['roles'])}</text>'''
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
                parts.append(f'<text x="{x:.0f}" y="{ly + item_fs * 2.1 + j * item_gap:.0f}" class="PD w500" font-size="{item_fs}" fill="{t["sub"]}">{E(item)}</text>')
    label = "Timeline: " + "; ".join(f"{y} " + ", ".join(it) for y, it in TIMELINE)
    return svg(W, H, "".join(parts), label)


def timeline(t):  # desktop: one row
    return _timeline(t, W=1280, pad=56, cols=len(TIMELINE), top=34, row_h=284,
                     year_fs=40, item_fs=24, item_gap=38, dot_r=6.5)


def timeline_mobile(t):  # phone: rows of three
    return _timeline(t, W=720, pad=28, cols=3, top=26, row_h=296,
                     year_fs=40, item_fs=28, item_gap=40, dot_r=7)


# =====================================================================
# Project bands
# =====================================================================
def band(t, num, title, meta, stack):  # desktop: team info top-right
    body = f'''<rect width="1280" height="136" rx="14" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="48" y="90" class="PD w800" font-size="56" fill="{t['acc']}">{num}</text>
<text x="160" y="66" class="PD w700" font-size="44" fill="{t['text']}" letter-spacing="-.5">{E(title)}</text>
<text x="162" y="106" class="JB w400" font-size="21" fill="{t['muted']}" xml:space="preserve">{E(stack)}</text>
<text x="1232" y="62" text-anchor="end" class="PD w500" font-size="24" fill="{t['sub']}">{E(meta)}</text>'''
    return svg(1280, 136, body, f"{num} {title}. {meta}. {stack}")


def band_mobile(t, num, title, meta, stack):  # phone: narrow and taller
    body = f'''<rect width="640" height="206" rx="14" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="30" y="70" class="PD w800" font-size="46" fill="{t['acc']}">{num}</text>
<text x="104" y="70" class="PD w700" font-size="46" fill="{t['text']}" letter-spacing="-.5">{E(title)}</text>
<text x="32" y="126" class="PD w500" font-size="29" fill="{t['sub']}">{E(meta)}</text>
<text x="32" y="174" class="JB w400" font-size="23" fill="{t['muted']}" xml:space="preserve">{E(stack)}</text>'''
    return svg(640, 206, body, f"{num} {title}. {meta}. {stack}")


def band_mini(t, num, title, meta, stack):  # desktop, for "More projects"
    body = f'''<rect width="1280" height="112" rx="14" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="48" y="74" class="PD w800" font-size="44" fill="{t['acc']}">{num}</text>
<text x="140" y="54" class="PD w700" font-size="34" fill="{t['text']}" letter-spacing="-.3">{E(title)}</text>
<text x="142" y="88" class="JB w400" font-size="19" fill="{t['muted']}" xml:space="preserve">{E(stack)}</text>
<text x="1232" y="52" text-anchor="end" class="PD w500" font-size="21" fill="{t['sub']}">{E(meta)}</text>'''
    return svg(1280, 112, body, f"{num} {title}. {meta}. {stack}")


def band_mini_mobile(t, num, title, meta, stack):  # phone, for "More projects"
    body = f'''<rect width="640" height="178" rx="14" fill="{t['bg']}" fill-opacity="{t['op']}"/>
<text x="30" y="62" class="PD w800" font-size="38" fill="{t['acc']}">{num}</text>
<text x="94" y="62" class="PD w700" font-size="38" fill="{t['text']}" letter-spacing="-.3">{E(title)}</text>
<text x="32" y="112" class="PD w500" font-size="26" fill="{t['sub']}">{E(meta)}</text>
<text x="32" y="152" class="JB w400" font-size="21" fill="{t['muted']}" xml:space="preserve">{E(stack)}</text>'''
    return svg(640, 178, body, f"{num} {title}. {meta}. {stack}")


# =====================================================================
# Tech stack chips and category labels (one image each so README can link them)
# =====================================================================
def _chip(t, x, y, label, icon, fs, h):
    ic = fs * 1.05
    pad = fs * .62
    w = pad + ic + fs * .45 + text_w(label, fs) + pad
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2:.1f}" fill="{t["bg"]}" fill-opacity="{float(t["op"]) * 1.6:.3f}" stroke="{t["line"]}" stroke-width="1.5"/>']
    ix, iy = x + pad, y + (h - ic) / 2
    path = icon_path(icon)
    if path:
        out.append(f'<svg x="{ix:.1f}" y="{iy:.1f}" width="{ic:.1f}" height="{ic:.1f}" viewBox="0 0 24 24"><path d="{path}" fill="{t["sub"]}"/></svg>')
    else:  # letter tile for tools without a public icon
        out.append(f'<rect x="{ix:.1f}" y="{iy:.1f}" width="{ic:.1f}" height="{ic:.1f}" rx="{ic * .22:.1f}" fill="{t["sub"]}"/>'
                   f'<text x="{ix + ic / 2:.1f}" y="{iy + ic * .72:.1f}" text-anchor="middle" class="PD w700" font-size="{fs * .62:.1f}" fill="{t["on_acc"]}">{E(label[0].upper())}</text>')
    out.append(f'<text x="{ix + ic + fs * .45:.1f}" y="{y + h / 2 + fs * .36:.1f}" class="PD w500" font-size="{fs}" fill="{t["text"]}">{E(label)}</text>')
    return "".join(out), w


def chip(t, label, icon, fs=22, h=46):
    _, w = _chip(t, 0, 0, label, icon, fs, h)
    body, _ = _chip(t, 2, 2, label, icon, fs, h)
    return svg(int(w + 4), h + 4, body, label)


def category_label(t, cat, fs=19):
    w = int(text_w(cat.upper(), fs) + len(cat) * 1.2 + 4)
    body = f'<text x="1" y="{fs + 3}" class="PD w700" font-size="{fs}" fill="{t["acc"]}" letter-spacing="1">{E(cat.upper())}</text>'
    return svg(w, fs + 8, body, cat)


def cert_chip(t, name, date, fs=22, h=46):
    """Badge icon, certificate name, acquired date."""
    ic = fs * 1.05
    pad = fs * .62
    gap = fs * .45
    nw, dw = text_w(name, fs), text_w(date, fs * .86)
    w = pad + ic + gap + nw + fs * .55 + dw + pad
    x, y = 2, 2
    ix, iy = x + pad, y + (h - ic) / 2
    cx, cy, r = ix + ic / 2, iy + ic * .4, ic * .3
    body = (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2:.1f}" fill="{t["bg"]}" fill-opacity="{float(t["op"]) * 1.6:.3f}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<path d="M{cx - r * .75:.1f} {cy + r * .6:.1f} L{cx - r * .95:.1f} {iy + ic:.1f} L{cx:.1f} {iy + ic * .86:.1f} L{cx + r * .95:.1f} {iy + ic:.1f} L{cx + r * .75:.1f} {cy + r * .6:.1f}" fill="{t["acc"]}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{t["acc"]}"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * .45:.1f}" fill="none" stroke="{t["on_acc"]}" stroke-width="1.6"/>'
            f'<text x="{ix + ic + gap:.1f}" y="{y + h / 2 + fs * .36:.1f}" class="PD w600" font-size="{fs}" fill="{t["text"]}">{E(name)}</text>'
            f'<text x="{ix + ic + gap + nw + fs * .55:.1f}" y="{y + h / 2 + fs * .32:.1f}" class="PD w500" font-size="{fs * .86:.1f}" fill="{t["muted"]}">{E(date)}</text>')
    return svg(int(w + 4), h + 4, body, f"{name} ({date})")


# =====================================================================
# Skill map
# =====================================================================
def _matrix(t, W, pad, label_w, fs, row_h, head_fs, head_h, rotate, dot_r):
    colw = (W - 2 * pad - label_w) / len(MATRIX_COLS)
    top = pad + head_h
    legend_y = top + row_h * len(MATRIX_ROWS) + fs * 1.9
    H = legend_y + fs * .9 + pad * .6
    parts = [f'<rect width="{W}" height="{H:.0f}" rx="16" fill="{t["bg"]}" fill-opacity="{t["op"]}"/>']
    for c, name in enumerate(MATRIX_COLS):
        cx = pad + label_w + colw * c + colw / 2
        if rotate:
            parts.append(f'<text transform="translate({cx + 4:.1f},{top - 14:.1f}) rotate(-40)" class="PD w600" font-size="{head_fs}" fill="{t["sub"]}">{E(name)}</text>')
        else:
            parts.append(f'<text x="{cx:.1f}" y="{top - 22:.1f}" text-anchor="middle" class="PD w600" font-size="{head_fs}" fill="{t["sub"]}">{E(name)}</text>')
    for r, (label, used) in enumerate(MATRIX_ROWS):
        y = top + r * row_h
        if r % 2 == 0:
            parts.append(f'<rect x="{pad - 10}" y="{y:.1f}" width="{W - 2 * pad + 20}" height="{row_h}" rx="8" fill="{t["bg"]}" fill-opacity="{float(t["op"]) * 1.4:.3f}"/>')
        parts.append(f'<text x="{pad}" y="{y + row_h / 2 + fs * .36:.1f}" class="PD w500" font-size="{fs}" fill="{t["text"]}">{E(label)}</text>')
        for c, name in enumerate(MATRIX_COLS):
            cx, cy = pad + label_w + colw * c + colw / 2, y + row_h / 2
            if name in used and name in PROJECT_COLS:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_r}" fill="{t["acc"]}"/>')
            elif name in used:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_r - 1.5}" fill="none" stroke="{t["acc"]}" stroke-width="3"/>')
            else:
                parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_r * .32:.1f}" fill="{t["line"]}"/>')
    lx = pad
    t1 = "프로젝트에서 직접 사용"
    parts.append(f'<circle cx="{lx + dot_r:.1f}" cy="{legend_y - fs * .3:.1f}" r="{dot_r}" fill="{t["acc"]}"/>')
    parts.append(f'<text x="{lx + dot_r * 2 + 10:.1f}" y="{legend_y:.1f}" class="PD w500" font-size="{fs * .85:.1f}" fill="{t["sub"]}">{t1}</text>')
    lx2 = lx + dot_r * 2 + 10 + text_w(t1, fs * .85) + 36
    parts.append(f'<circle cx="{lx2 + dot_r:.1f}" cy="{legend_y - fs * .3:.1f}" r="{dot_r - 1.5}" fill="none" stroke="{t["acc"]}" stroke-width="3"/>')
    parts.append(f'<text x="{lx2 + dot_r * 2 + 10:.1f}" y="{legend_y:.1f}" class="PD w500" font-size="{fs * .85:.1f}" fill="{t["sub"]}">실습·교육</text>')
    label = "Skill map (filled: project, ring: practice/training): " + \
        "; ".join(f"{l}: " + ", ".join(c for c in MATRIX_COLS if c in u) for l, u in MATRIX_ROWS)
    return svg(W, round(H), "".join(parts), label)


def skillmap(t):
    return _matrix(t, W=1280, pad=40, label_w=380, fs=24, row_h=50, head_fs=22, head_h=52, rotate=False, dot_r=10)


def skillmap_mobile(t):
    return _matrix(t, W=720, pad=26, label_w=300, fs=26, row_h=56, head_fs=22, head_h=118, rotate=True, dot_r=11)


# =====================================================================
def main():
    for theme, t in THEMES.items():
        write("hero", theme, hero(t))
        write("hero-m", theme, hero_mobile(t))
        write("contact", theme, contact(t))
        write("timeline", theme, timeline(t))
        write("timeline-m", theme, timeline_mobile(t))
        for name, num, title, meta, stack in PROJECTS:
            write(name, theme, band(t, num, title, meta, stack))
            write(name + "-m", theme, band_mobile(t, num, title, meta, stack))
        for name, num, title, meta, stack in PROJECTS_MORE:
            write(name, theme, band_mini(t, num, title, meta, stack))
            write(name + "-m", theme, band_mini_mobile(t, num, title, meta, stack))
        for cat, items in STACK:
            write(f"label-{slug(cat)}", theme, category_label(t, cat))
            for label, icon in items:
                write(f"chip-{slug(label)}", theme, chip(t, label, icon))
        for key, name, date, _ in CERTS:
            write(f"cert-{key}", theme, cert_chip(t, name, date))
        write("skillmap", theme, skillmap(t))
        write("skillmap-m", theme, skillmap_mobile(t))
    print(f"wrote SVGs to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main()
