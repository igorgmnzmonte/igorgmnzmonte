"""Gera os SVGs do README (hero e trajetória) em versões clara e escura.

Todo texto é convertido em vetor com a fonte Bricolage Grotesque (OFL),
então os SVGs renderizam igual em qualquer navegador, sem depender de fontes.

Uso:  python3 assets/src/build.py
Requer: fontTools (pip install fonttools)
"""

from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

SRC = Path(__file__).parent
OUT = SRC.parent

THEMES = {
    "dark": dict(
        sky_top="#0E1A30", sky_low="#1F3A5C", sea_top="#123C4C", sea_low="#0B2431",
        text="#EEF3F8", muted="#93A7BC", sun="#F5B841", glow="#F59E3D",
        teal="#4FB3AA", line="#2C4560", star="#DCE6F2",
    ),
    "light": dict(
        sky_top="#EAF2F8", sky_low="#FBE9C8", sea_top="#BFDCDD", sea_low="#9FCBCB",
        text="#12223A", muted="#4E6378", sun="#E8970F", glow="#F7B54A",
        teal="#1C7472", line="#C5D3DF", star="#FFFFFF",
    ),
}


class Face:
    """Converte texto em <path> usando os glifos da fonte, com kerning do GPOS."""

    def __init__(self, path):
        self.font = TTFont(path)
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]
        self._pairs = self._load_kerning()

    def _load_kerning(self):
        subtables = []
        if "GPOS" not in self.font:
            return subtables
        gpos = self.font["GPOS"].table
        indices = {
            i
            for fr in gpos.FeatureList.FeatureRecord
            if fr.FeatureTag == "kern"
            for i in fr.Feature.LookupListIndex
        }
        for i in sorted(indices):
            lookup = gpos.LookupList.Lookup[i]
            for st in lookup.SubTable:
                if lookup.LookupType == 9:
                    st = st.ExtSubTable
                if getattr(st, "LookupType", 2) == 2:
                    subtables.append(st)
        return subtables

    def kern(self, a, b):
        for st in self._pairs:
            cov = st.Coverage.glyphs
            if a not in cov:
                continue
            if st.Format == 1:
                for rec in st.PairSet[cov.index(a)].PairValueRecord:
                    if rec.SecondGlyph == b:
                        return getattr(rec.Value1, "XAdvance", 0) or 0
            elif st.Format == 2:
                c1 = st.ClassDef1.classDefs.get(a, 0)
                c2 = st.ClassDef2.classDefs.get(b, 0)
                v = st.Class1Record[c1].Class2Record[c2].Value1
                adv = getattr(v, "XAdvance", 0) if v else 0
                if adv:
                    return adv
        return 0

    def _names(self, text):
        return [self.cmap.get(ord(ch), ".notdef") for ch in text]

    def width(self, text, size, tracking=0):
        names = self._names(text)
        units = 0
        for i, g in enumerate(names):
            units += self.hmtx[g][0]
            if i + 1 < len(names):
                units += self.kern(g, names[i + 1])
        return units * size / self.upm + tracking * max(len(names) - 1, 0)

    def path(self, text, size, x, y, fill, anchor="start", tracking=0, extra=""):
        if anchor == "end":
            x -= self.width(text, size, tracking)
        elif anchor == "middle":
            x -= self.width(text, size, tracking) / 2
        s = size / self.upm
        pen = SVGPathPen(self.glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        names = self._names(text)
        cursor = x
        for i, g in enumerate(names):
            self.glyphs[g].draw(TransformPen(pen, (s, 0, 0, -s, cursor, y)))
            cursor += self.hmtx[g][0] * s + tracking
            if i + 1 < len(names):
                cursor += self.kern(g, names[i + 1]) * s
        d = pen.getCommands()
        return f'<path d="{d}" fill="{fill}"{extra}/>'


BOLD = Face(SRC / "brico-bold.ttf")
MED = Face(SRC / "brico-med.ttf")
REG = Face(SRC / "brico-reg.ttf")


# --------------------------------------------------------------------------- hero

def hero(t, name):
    W, H, HORIZON = 1200, 440, 316
    SUN_X, SUN_R = 940, 66
    stars = [(118, 52), (402, 38), (566, 96), (688, 44), (812, 120), (1012, 58),
             (1118, 150), (760, 210), (1080, 236), (640, 170)]
    reflections = [(332, 120), (346, 92), (360, 132), (376, 70), (393, 98), (412, 52)]

    is_dark = name == "dark"
    star_svg = "".join(
        f'<circle class="star" cx="{x}" cy="{y}" r="{1.4 if i % 3 else 2}" fill="{t["star"]}"/>'
        for i, (x, y) in enumerate(stars)
    ) if is_dark else ""
    refl_svg = "".join(
        f'<rect class="refl" x="{SUN_X - w / 2:.0f}" y="{y}" width="{w}" height="3" rx="1.5" '
        f'fill="{t["sun"]}" style="animation-delay:{1.4 + i * 0.12:.2f}s"/>'
        for i, (y, w) in enumerate(reflections)
    )
    waves = "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="2" rx="1" fill="{t["teal"]}" opacity="{o}"/>'
        for x, y, w, o in [(70, 344, 60, .35), (220, 366, 90, .25), (520, 338, 44, .3),
                           (640, 402, 70, .22), (1090, 352, 64, .3), (1120, 396, 40, .25)]
    )

    text = "".join([
        BOLD.path("Igor Monte", 104, 72, 150, t["text"], tracking=-2),
        MED.path("Estudante de Engenharia de Software no IFPB", 27, 76, 204, t["text"]),
        REG.path("Em busca de estágio em front-end, back-end, full stack ou QA", 21, 76, 242, t["muted"]),
        REG.path("João Pessoa, PB. A cidade onde o sol nasce primeiro nas Américas.",
                 17, 76, 404, t["text"], extra=' opacity="0.8"'),
    ])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Igor Monte</title>
<desc id="d">Estudante de Engenharia de Software no IFPB, em busca de estágio em front-end, back-end, full stack ou QA. João Pessoa, PB.</desc>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t["sky_top"]}"/><stop offset="1" stop-color="{t["sky_low"]}"/>
  </linearGradient>
  <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t["sea_top"]}"/><stop offset="1" stop-color="{t["sea_low"]}"/>
  </linearGradient>
  <radialGradient id="glow" cx="{SUN_X}" cy="{HORIZON}" r="420" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{t["glow"]}" stop-opacity=".55"/>
    <stop offset=".45" stop-color="{t["glow"]}" stop-opacity=".12"/>
    <stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <clipPath id="above"><rect width="{W}" height="{HORIZON}"/></clipPath>
</defs>
<style>
  .sun {{ animation: rise 3.2s cubic-bezier(.16,.84,.3,1) .2s both; }}
  .glow {{ animation: fade 3.4s ease-out .2s both; }}
  .star {{ animation: dim 3.2s ease-in .4s both; }}
  .refl {{ animation: shimmer .9s ease-out both; }}
  @keyframes rise {{ from {{ transform: translateY(150px); }} to {{ transform: translateY(0); }} }}
  @keyframes fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  @keyframes dim {{ from {{ opacity: .9; }} to {{ opacity: .25; }} }}
  @keyframes shimmer {{ from {{ opacity: 0; transform: scaleX(.3); transform-origin: {SUN_X}px 0; }} to {{ opacity: .85; transform: scaleX(1); transform-origin: {SUN_X}px 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .sun, .glow, .star, .refl {{ animation: none; }}
    .refl {{ opacity: .85; }}
  }}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  {star_svg}
  <rect class="glow" width="{W}" height="{HORIZON}" fill="url(#glow)"/>
  <g clip-path="url(#above)">
    <circle class="sun" cx="{SUN_X}" cy="{HORIZON - 34}" r="{SUN_R}" fill="{t["sun"]}"/>
  </g>
  <rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="url(#sea)"/>
  <rect y="{HORIZON}" width="{W}" height="1.5" fill="{t["sun"]}" opacity=".7"/>
  {waves}
  {refl_svg}
  {text}
</g>
</svg>
'''


# ------------------------------------------------------------------- trajetória

# Eixo do tempo: meses contados a partir de 06/2024.
def month(m, y):
    return (y - 2024) * 12 + (m - 6)


TIMELINE = [
    # (início, fim, atual?, lado, alinhamento, período, cargo, organização)
    (month(8, 2024), month(12, 2024), False, "up", "start",
     "08/2024 a 12/2024", "Estagiário de atendimento", "Dimex Distribuição (Casatudo)"),
    (month(12, 2024), month(12, 2024), False, "down", "start",
     "2024", "Técnico em Comércio", "ECIT João Roberto Borges de Souza"),
    (month(4, 2025), month(9, 2025), False, "up", "start",
     "04/2025 a 09/2025", "Jovem aprendiz, suporte operacional", "AeC, operação Mercado Livre"),
    (month(7, 2026), month(11, 2026), True, "up", "end",
     "07/2026 até hoje", "Equipe de projetos", "UniSigma Consultoria, EJ do IFPB"),
    (month(11, 2026), month(11, 2026), True, "down", "end",
     "11/2026 até hoje", "Pesquisador extensionista em QA", "InovaAF, IFPB e FEESC"),
]


def trajetoria(t):
    W, H, AXIS = 1200, 330, 165
    X0, X1, MONTHS = 64, 1136, month(11, 2026)
    px = lambda m: X0 + (X1 - X0) * m / MONTHS  # noqa: E731

    parts = [f'<rect x="{X0}" y="{AXIS - 1}" width="{X1 - X0}" height="2" rx="1" fill="{t["line"]}"/>']

    for label, m in (("2025", month(1, 2025)), ("2026", month(1, 2026))):
        x = px(m)
        parts.append(f'<rect x="{x - .75:.1f}" y="{AXIS - 7}" width="1.5" height="14" fill="{t["muted"]}" opacity=".6"/>')
        parts.append(REG.path(label, 13, x + 6, AXIS + 20, t["muted"]))

    for start, end, now, side, align, period, role, org in TIMELINE:
        x0, x1 = px(start), px(end)
        color = t["sun"] if now else t["teal"]
        if x1 - x0 > 2:
            parts.append(f'<rect x="{x0:.1f}" y="{AXIS - 4}" width="{x1 - x0:.1f}" height="8" rx="4" fill="{color}"/>')
        dot_x = x1 if align == "end" else x0
        parts.append(f'<circle cx="{dot_x:.1f}" cy="{AXIS}" r="7" fill="{color}"/>')
        if now and align == "end" and side == "down":
            parts.append(f'<circle cx="{dot_x:.1f}" cy="{AXIS}" r="13" fill="none" stroke="{color}" stroke-width="2" opacity=".45"/>')

        anchor_x = dot_x
        if side == "up":
            parts.append(f'<rect x="{anchor_x - .75:.1f}" y="{AXIS - 52}" width="1.5" height="40" fill="{color}" opacity=".7"/>')
            ys = (AXIS - 122, AXIS - 94, AXIS - 70)
        else:
            parts.append(f'<rect x="{anchor_x - .75:.1f}" y="{AXIS + 12}" width="1.5" height="40" fill="{color}" opacity=".7"/>')
            ys = (AXIS + 76, AXIS + 104, AXIS + 128)
        parts.append(REG.path(period, 14, anchor_x, ys[0], t["muted"], anchor=align))
        parts.append(MED.path(role, 20, anchor_x, ys[1], t["text"], anchor=align))
        parts.append(REG.path(org, 16, anchor_x, ys[2], t["muted"], anchor=align))

    body = "\n".join(parts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Trajetória: Dimex (2024), Técnico em Comércio (2024), AeC (2025), UniSigma Consultoria (2026, atual) e InovaAF (2026, atual)</title>
{body}
</svg>
'''


def report_overlaps():
    """Mostra a extensão horizontal de cada rótulo, para conferir colisões."""
    X0, X1, MONTHS = 64, 1136, month(11, 2026)
    for start, end, _, side, align, period, role, org in TIMELINE:
        x = X0 + (X1 - X0) * (end if align == "end" else start) / MONTHS
        w = max(MED.width(role, 20), REG.width(org, 16), REG.width(period, 14))
        lo, hi = (x - w, x) if align == "end" else (x, x + w)
        print(f"  {side:4} {lo:7.1f} → {hi:7.1f}  {role}")


if __name__ == "__main__":
    for name, theme in THEMES.items():
        (OUT / f"hero-{name}.svg").write_text(hero(theme, name), encoding="utf-8")
        (OUT / f"trajetoria-{name}.svg").write_text(trajetoria(theme), encoding="utf-8")
    report_overlaps()
    print("SVGs gerados em", OUT)
