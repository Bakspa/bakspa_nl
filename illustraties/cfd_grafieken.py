"""Grafieken voor het artikel 'Waar loopt het vast? Zes patronen in je Cumulative Flow Diagram'.

Maakt met een kleine simulatie van een teambord (verzonnen getallen) de CFD's per patroon,
schrijft ze als HTML naar illustraties/cfd/ en rendert ze als PNG naar static/img/blog/cfd-lezen/.
Ook de kopillustratie (illustraties/cfd-lezen.html, 1200x627) wordt hier gemaakt en gerenderd.

Gebruik:  python3 illustraties/cfd_grafieken.py
"""
import math
from pathlib import Path
from playwright.sync_api import sync_playwright

HIER = Path(__file__).resolve().parent
UIT_HTML = HIER / "cfd"
UIT_PNG = HIER.parent / "static" / "img" / "blog" / "cfd-lezen"
ORANJE = "#f28c28"

# Kolommen van het bord, van links naar rechts. In de grafiek liggen ze andersom: Klaar onderop.
KOLOMMEN = ["Te doen", "In bouw", "Klaar voor test", "In test", "Klaar voor acceptatie", "Klaar"]
WACHTEN = {"Klaar voor test", "Klaar voor acceptatie"}
KLEUR = {
    "Te doen": "#2e3034",
    "In bouw": "#8d9096",
    "Klaar voor test": "#5d6066",
    "In test": "#a9acb1",
    "Klaar voor acceptatie": "#5d6066",
    "Klaar": "rgba(242,140,40,.20)",
}
DAGEN = 30  # drie iteraties van tien werkdagen


def ruis(dag, k):
    """Kleine, vaste schommeling, zodat de lijnen niet kunstmatig recht zijn."""
    return 1 + 0.18 * math.sin(dag * 1.7 + k * 2.3) + 0.08 * math.sin(dag * 0.6 + k)


def simuleer(p):
    """Simuleer het bord dag voor dag. Geeft per dag het aantal kaarten per kolom."""
    n = dict(p["start"])
    reeks = [dict(n)]
    for d in range(1, DAGEN + 1):
        b = dict(n)  # stand aan het begin van de dag
        # van rechts naar links verwerken, met de stand van het begin van de dag
        acc = p["accepteer"](d)
        m5 = min(b["Klaar voor acceptatie"], acc)
        m4 = min(b["In test"], p["test"](d) * ruis(d, 4))
        m3 = min(b["Klaar voor test"], max(0, p["test_wip"] - (b["In test"] - m4)))
        m2 = min(b["In bouw"], p["bouw"](d) * ruis(d, 2))
        m1 = min(b["Te doen"], p["starten"](d) * ruis(d, 1))
        n["Klaar"] += m5
        n["Klaar voor acceptatie"] += m4 - m5
        n["In test"] += m3 - m4
        n["Klaar voor test"] += m2 - m3
        n["In bouw"] += m1 - m2
        n["Te doen"] += p["instroom"](d) - m1
        reeks.append(dict(n))
    if "bevries" in p:  # bord niet bijgewerkt: de stand blijft staan, daarna inhalen
        a, z = p["bevries"]
        for d in range(a, z + 1):
            reeks[d] = dict(reeks[a - 1])
    return reeks


def gezond():
    return dict(
        start={"Te doen": 18, "In bouw": 6, "Klaar voor test": 2, "In test": 3, "Klaar voor acceptatie": 1.5, "Klaar": 0},
        instroom=lambda d: 1.6, starten=lambda d: 1.6, bouw=lambda d: 1.6, test=lambda d: 1.6,
        test_wip=3, accepteer=lambda d: 1.6,
    )


def patroon(**aanpassing):
    p = gezond()
    p.update(aanpassing)
    return p


SCENARIO = {
    "gezond": gezond(),
    "breder": patroon(test=lambda d: 1.6 if d < 7 else 0.85),
    "lucht": patroon(bouw=lambda d: 1.6 if d < 8 else 0.75),
    "meer-starten": patroon(starten=lambda d: 2.6, bouw=lambda d: 1.75, test=lambda d: 1.3, test_wip=5,
                            accepteer=lambda d: 1.15, instroom=lambda d: 2.4),
    "trapjes": patroon(accepteer=lambda d: 99 if d % 10 == 0 else 0, start={
        "Te doen": 18, "In bouw": 6, "Klaar voor test": 2, "In test": 3, "Klaar voor acceptatie": 0, "Klaar": 0}),
    "plat": dict(patroon(), bevries=(13, 18)),
    "scope": patroon(instroom=lambda d: 1.6 + (26 if d == 11 else 0) + (14 if d == 21 else 0)),
}


# ---------- tekenen ----------

W, H = 1000, 560
L, R, T, B = 70, 250, 92, 482  # plotgebied: links, rechts (ruimte voor legenda), boven, onder
PW, PH = W - L - R, B - T


def grafiek_svg(reeks, focus=(), extra="", titel="", eyebrow="", ymax=None, focus_alles=False, accent_band=None):
    tot = [sum(s.values()) for s in reeks]
    ymax = ymax or (math.ceil(max(tot) / 10) * 10 + 5)
    x = lambda d: L + PW * d / DAGEN
    y = lambda v: B - PH * v / ymax

    # cumulatieve lijnen, van onder (Klaar) naar boven (Te doen)
    volgorde = list(reversed(KOLOMMEN))
    onder = [0.0] * len(reeks)
    lagen = []
    for k in volgorde:
        boven = [onder[i] + reeks[i][k] for i in range(len(reeks))]
        lagen.append((k, list(onder), boven))
        onder = boven

    s = []
    s.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#1d1e21"/>')
    s.append('<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<rect width="7" height="7" fill="#45474c"/><line x1="0" y1="0" x2="0" y2="7" stroke="#6d7076" stroke-width="2.6"/></pattern>'
             '<pattern id="hatch-o" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<rect width="7" height="7" fill="#b8651c"/><line x1="0" y1="0" x2="0" y2="7" stroke="{ORANJE}" stroke-width="3.4"/></pattern></defs>')
    # titel
    if eyebrow:
        s.append(f'<text x="{L}" y="38" class="eb">{eyebrow}</text>')
    if titel:
        s.append(f'<text x="{L}" y="66" class="tt">{titel}</text>')
    # rasterlijnen y
    stap = 10 if ymax <= 80 else 20
    for v in range(0, int(ymax) + 1, stap):
        s.append(f'<line x1="{L}" x2="{L+PW}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#2c2e32" stroke-width="1"/>')
        s.append(f'<text x="{L-12}" y="{y(v)+5:.1f}" class="ax" text-anchor="end">{v}</text>')
    # vlakken
    for k, lo, hi in lagen:
        pts = [f"{x(i):.1f},{y(hi[i]):.1f}" for i in range(len(reeks))] + \
              [f"{x(i):.1f},{y(lo[i]):.1f}" for i in reversed(range(len(reeks)))]
        if focus_alles and k not in ("Te doen", "Klaar"):
            fill = "url(#hatch-o)" if k in WACHTEN else ORANJE
            op = ' fill-opacity="0.92"'
        elif k in focus:
            fill = "url(#hatch-o)" if k in WACHTEN else ORANJE
            op = ""
        else:
            fill = "url(#hatch)" if k in WACHTEN else KLEUR[k]
            op = ""
        s.append(f'<polygon points="{" ".join(pts)}" fill="{fill}"{op}/>')
    # lijn bovenop Klaar (uitstroom) en bovenop In bouw (gestart)
    for k, lo, hi in lagen:
        if k == "Klaar":
            s.append('<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (
                ORANJE, " ".join(f"{x(i):.1f},{y(hi[i]):.1f}" for i in range(len(reeks)))))
        if k == "Te doen":
            s.append('<polyline fill="none" stroke="#9b9b9b" stroke-width="1.5" points="%s"/>' % (
                " ".join(f"{x(i):.1f},{y(hi[i]):.1f}" for i in range(len(reeks)))))
    # iteraties
    for it in (10, 20):
        s.append(f'<line x1="{x(it):.1f}" x2="{x(it):.1f}" y1="{T-4}" y2="{B}" stroke="#c9c9c9" stroke-opacity=".35" stroke-dasharray="4 5"/>')
    for i, mid in enumerate((5, 15, 25)):
        s.append(f'<text x="{x(mid):.1f}" y="{B+30}" class="ax" text-anchor="middle">Iteratie {i+1}</text>')
    s.append(f'<line x1="{L}" x2="{L+PW}" y1="{B}" y2="{B}" stroke="#55575c"/>')
    s.append(f'<text x="{L-12}" y="{T-20}" class="ax" text-anchor="end">stories</text>')
    s.append(f'<text x="{L+PW}" y="{B+30}" class="ax" text-anchor="end">dagen →</text>')
    # legenda (boven = links op het bord)
    lx, ly = L + PW + 30, T + 6
    s.append(f'<text x="{lx}" y="{ly}" class="lg-k">Kolom op het bord</text>')
    for j, k in enumerate(KOLOMMEN):
        yy = ly + 22 + j * 30
        if focus_alles and k not in ("Te doen", "Klaar"):
            fill = "url(#hatch-o)" if k in WACHTEN else ORANJE
        elif k in focus:
            fill = "url(#hatch-o)" if k in WACHTEN else ORANJE
        else:
            fill = "url(#hatch)" if k in WACHTEN else KLEUR[k]
        stroke = ' stroke="#55575c"' if k == "Te doen" else (f' stroke="{ORANJE}"' if k == "Klaar" else "")
        s.append(f'<rect x="{lx}" y="{yy-13}" width="18" height="18" rx="4" fill="{fill}"{stroke}/>')
        s.append(f'<text x="{lx+28}" y="{yy+1}" class="lg">{k}</text>')
    yy = ly + 22 + len(KOLOMMEN) * 30 + 10
    s.append(f'<rect x="{lx}" y="{yy-13}" width="18" height="18" rx="4" fill="url(#hatch)"/>')
    s.append(f'<text x="{lx+28}" y="{yy+1}" class="lg-m">= wachtkolom</text>')
    s.append(extra)
    ctx = dict(x=x, y=y, lagen={k: (lo, hi) for k, lo, hi in lagen}, ymax=ymax)
    return s, ctx


CSS = f"""
* {{ margin:0; box-sizing:border-box; }}
body {{ background:#1d1e21; width:{W}px; height:{H}px; overflow:hidden; }}
svg text {{ font-family: Inter, sans-serif; }}
.eb {{ fill:{ORANJE}; font-size:15px; font-weight:600; letter-spacing:.12em; text-transform:uppercase; }}
.tt {{ fill:#fff; font-size:25px; font-weight:700; letter-spacing:-.015em; }}
.ax {{ fill:#9b9b9b; font-size:14px; }}
.lg-k {{ fill:#9b9b9b; font-size:13px; font-weight:600; letter-spacing:.08em; text-transform:uppercase; }}
.lg {{ fill:#d6d6d6; font-size:15px; }}
.lg-m {{ fill:#9b9b9b; font-size:14px; }}
.an {{ fill:#fff; font-size:16px; font-weight:600; }}
.an-o {{ fill:{ORANJE}; font-size:16px; font-weight:700; }}
.an-s {{ fill:#d6d6d6; font-size:14.5px; }}
.an-d {{ fill:#18191b; font-size:16px; font-weight:700; }}
.an-ds {{ fill:#18191b; font-size:14.5px; font-weight:500; }}
"""


def pagina(svg_delen):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + "".join(svg_delen) + "</svg></body></html>")


def label(x0, y0, x1, y1, regels, anker="start", kleur=ORANJE):
    """Callout: dunne lijn met stip naar het punt (x0,y0), tekst bij (x1,y1)."""
    out = [f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{kleur}" stroke-width="1.6"/>',
           f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4.5" fill="{kleur}" stroke="#1d1e21" stroke-width="2"/>']
    dy = -6
    for i, (cls, tekst) in enumerate(regels):
        out.append(f'<text x="{x1 + (8 if anker=="start" else -8):.1f}" y="{y1 + dy + i*20:.1f}" class="{cls}" text-anchor="{anker}">{tekst}</text>')
    return "".join(out)


def tekstblok(x1, y1, regels, anker="start"):
    out = []
    for i, (cls, tekst) in enumerate(regels):
        out.append(f'<text x="{x1:.1f}" y="{y1 + i*20:.1f}" class="{cls}" text-anchor="{anker}">{tekst}</text>')
    return "".join(out)


def pijl(x0, y0, x1, y1, kleur="#fff"):
    ang = math.atan2(y1 - y0, x1 - x0)
    def kop(xa, ya, a):
        p1 = (xa - 10 * math.cos(a - 0.45), ya - 10 * math.sin(a - 0.45))
        p2 = (xa - 10 * math.cos(a + 0.45), ya - 10 * math.sin(a + 0.45))
        return f'<polygon points="{xa:.1f},{ya:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{kleur}"/>'
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{kleur}" stroke-width="2.4"/>'
            + kop(x1, y1, ang) + kop(x0, y0, ang + math.pi))


def maak_alle():
    UIT_HTML.mkdir(exist_ok=True)
    UIT_PNG.mkdir(parents=True, exist_ok=True)
    banen = {}

    # 0. Zo lees je hem
    r = simuleer(SCENARIO["gezond"])
    s, c = grafiek_svg(r, eyebrow="Zo lees je hem", titel="Verticaal is werk dat loopt, horizontaal de doorlooptijd")
    x, y, lg = c["x"], c["y"], c["lagen"]
    d = 20
    top_bouw = lg["In bouw"][1][d]
    klaar = lg["Klaar"][1][d]
    d = 8
    top_bouw = lg["In bouw"][1][d]
    klaar = lg["Klaar"][1][d]
    extra = pijl(x(d), y(top_bouw) + 3, x(d), y(klaar) - 3)
    extra += label(x(d), y(top_bouw) - 4, x(1.5), y(55), [("an", "Onderhanden werk (flow load)"), ("an-s", "= de verticale afstand")])
    v = lg["Klaar"][1][22]
    gestart = lg["In bouw"][1]
    d0 = next(i + (v - gestart[i]) / (gestart[i + 1] - gestart[i]) for i in range(DAGEN) if gestart[i] <= v <= gestart[i + 1])
    extra += pijl(x(d0) + 3, y(v), x(22) - 3, y(v))
    extra += tekstblok(x(29.6), y(22), [("an", "Doorlooptijd (flow time)"), ("an-s", "= de horizontale afstand")], anker="end")
    extra += label(x(14), y(lg["Klaar"][1][14]), x(13), y(7), [("an-o", "Klaar: wat er af is")])
    extra += label(x(25), y(lg["Te doen"][1][25]), x(19), y(80), [("an-s", "Bovenste lijn: alles wat er op het bord kwam")], anker="end")
    s.append(extra)
    banen["0-zo-lees-je-hem"] = s

    # 1. Een band wordt breder
    r = simuleer(SCENARIO["breder"])
    s, c = grafiek_svg(r, focus={"Klaar voor test"}, eyebrow="Patroon 1", titel="Een band wordt breder")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["Klaar voor test"]
    s.append(label(x(25), y((lo[25] + hi[25]) / 2), x(23), y(10),
                   [("an-o", "Hier stapelt het werk zich op"), ("an-s", "De stap erna (test) is de flessenhals")], anker="end"))
    banen["1-band-breder"] = s

    # 2. Een band wordt dunner
    r = simuleer(SCENARIO["lucht"])
    s, c = grafiek_svg(r, focus={"Klaar voor test", "In bouw"}, eyebrow="Patroon 2", titel="Een band wordt dunner of verdwijnt")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["In bouw"]
    s.append(tekstblok(x(29), y((lo[27] + hi[27]) / 2) - 4, [("an-d", "Bouw is de flessenhals"), ("an-ds", "hier groeit de stapel")], anker="end"))
    lo, hi = lg["Klaar voor test"]
    s.append(label(x(17), y(hi[17]) + 1, x(17) + 40, y(hi[17]) + 70,
                   [("an-o", "Lege wachtkolom: lucht"), ("an-s", "De tester heeft straks niets te doen")]))
    banen["2-band-dunner"] = s

    # 3. Meer starten dan afmaken
    r = simuleer(SCENARIO["meer-starten"])
    s, c = grafiek_svg(r, focus_alles=True, eyebrow="Patroon 3", titel="Meer starten dan afmaken")
    x, y, lg = c["x"], c["y"], c["lagen"]
    hb = lg["In bouw"][1]
    kl = lg["Klaar"][1]
    s.append(label(x(8), y(hb[8]), x(1), y(64), [("an-s", "Gestart: loopt steil omhoog")]))
    s.append(label(x(27), y(kl[27]), x(25), y(12), [("an-s", "Klaar: loopt vlakker")], anker="end"))
    s.append(pijl(x(28), y(hb[28]) + 3, x(28), y(kl[28]) - 3))
    s.append(tekstblok(x(28) - 12, y((hb[28] + kl[28]) / 2) - 4, [("an-d", "Onderhanden werk groeit"), ("an-ds", "dus de doorlooptijd ook")], anker="end"))
    banen["3-meer-starten"] = s

    # 4. Trapjes
    r = simuleer(SCENARIO["trapjes"])
    s, c = grafiek_svg(r, focus={"Klaar voor acceptatie"}, eyebrow="Patroon 4", titel="Klaar loopt in trapjes")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["Klaar voor acceptatie"]
    s.append(label(x(27), y((lo[27] + hi[27]) / 2), x(26.4), y(21),
                   [("an-o", "Getest, wacht op de PO"), ("an-s", "accepteren pas bij de review")], anker="end"))
    kl = lg["Klaar"][1]
    s.append(label(x(10), y(kl[10] - 4), x(11), y(5), [("an-s", "Een sprong per iteratie")]))
    banen["4-trapjes"] = s

    # 5. Alles plat
    r = simuleer(SCENARIO["plat"])
    s, c = grafiek_svg(r, eyebrow="Patroon 5", titel="Alle lijnen lopen plat")
    x, y, lg = c["x"], c["y"], c["lagen"]
    s.append(f'<rect x="{x(12):.1f}" y="{T-4}" width="{x(18)-x(12):.1f}" height="{B-T+4}" fill="{ORANJE}" fill-opacity=".10" stroke="{ORANJE}" stroke-opacity=".6" stroke-dasharray="4 4"/>')
    s.append(tekstblok(x(15), T + 18, [("an-o", "Zes dagen niets"), ("an-s", "veranderd")], anker="middle"))
    kl = lg["Klaar"][1]
    s.append(label(x(19), y(kl[19]), x(21), y(12), [("an-s", "Daarna een sprong: inhalen")]))
    banen["5-alles-plat"] = s

    # 6. Scope erbij
    r = simuleer(SCENARIO["scope"])
    s, c = grafiek_svg(r, focus={"Te doen"}, eyebrow="Patroon 6", titel="Te doen schiet omhoog")
    x, y, lg = c["x"], c["y"], c["lagen"]
    td = lg["Te doen"][1]
    s.append(label(x(11), y(td[11]), x(11) - 30, y(td[11]) - 30, [("an-o", "Werk erbij gezet"), ("an-s", "zonder dat er iets af is")], anker="end"))
    kl = lg["Klaar"][1]
    s.append(label(x(26), y(kl[26]), x(24), y(12), [("an-s", "Klaar loopt gewoon door")], anker="end"))
    banen["6-te-doen-omhoog"] = s

    for naam, delen in banen.items():
        (UIT_HTML / f"{naam}.html").write_text(pagina(delen), encoding="utf-8")
    return list(banen)


# ---------- overzicht (1200x627) en kopillustratie ----------

def mini(reeks, focus=(), focus_alles=False, w=330, h=150, markeer=None):
    tot = max(sum(s.values()) for s in reeks)
    ymax = tot * 1.05
    x = lambda d: w * d / DAGEN
    y = lambda v: h - h * v / ymax
    onder = [0.0] * len(reeks)
    out = []
    for k in reversed(KOLOMMEN):
        boven = [onder[i] + reeks[i][k] for i in range(len(reeks))]
        pts = [f"{x(i):.1f},{y(boven[i]):.1f}" for i in range(len(reeks))] + [f"{x(i):.1f},{y(onder[i]):.1f}" for i in reversed(range(len(reeks)))]
        if (focus_alles and k not in ("Te doen", "Klaar")) or k in focus:
            fill = "url(#hatch-o)" if k in WACHTEN else ORANJE
        else:
            fill = "url(#hatch)" if k in WACHTEN else KLEUR[k]
        out.append(f'<polygon points="{" ".join(pts)}" fill="{fill}"/>')
        if k == "Klaar":
            out.append('<polyline fill="none" stroke="%s" stroke-width="2.2" points="%s"/>' % (ORANJE, " ".join(f"{x(i):.1f},{y(boven[i]):.1f}" for i in range(len(reeks)))))
        onder = boven
    if markeer:
        a, z = markeer
        out.append(f'<rect x="{x(a-1):.1f}" y="0" width="{x(z)-x(a-1):.1f}" height="{h}" fill="{ORANJE}" fill-opacity=".12" stroke="{ORANJE}" stroke-opacity=".7" stroke-dasharray="3 3"/>')
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(out) + "</svg>"


DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#45474c"/><line x1="0" y1="0" x2="0" y2="6" stroke="#6d7076" stroke-width="2.2"/></pattern>'
        f'<pattern id="hatch-o" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#b8651c"/><line x1="0" y1="0" x2="0" y2="6" stroke="{ORANJE}" stroke-width="3"/></pattern>'
        '</defs></svg>')


def overzicht():
    items = [
        ("1", "Een band wordt breder", "De stap erna is de flessenhals", mini(simuleer(SCENARIO["breder"]), {"Klaar voor test"})),
        ("2", "Een band wordt dunner", "Lucht, net na de flessenhals", mini(simuleer(SCENARIO["lucht"]), {"Klaar voor test", "In bouw"})),
        ("3", "Meer starten dan afmaken", "Doorlooptijd gaat oplopen", mini(simuleer(SCENARIO["meer-starten"]), focus_alles=True)),
        ("4", "Klaar loopt in trapjes", "Accepteren in één batch", mini(simuleer(SCENARIO["trapjes"]), {"Klaar voor acceptatie"})),
        ("5", "Alles loopt plat", "Blokkade, of bord niet bijgewerkt", mini(simuleer(SCENARIO["plat"]), markeer=(13, 18))),
        ("6", "Te doen schiet omhoog", "Werk erbij, niets eruit", mini(simuleer(SCENARIO["scope"]), {"Te doen"})),
    ]
    kaarten = "".join(
        f'<div class="k"><div class="kh"><span class="nr">{nr}</span><span class="kt">{t}</span></div>{svg}<div class="ks">{sub}</div></div>'
        for nr, t, sub, svg in items)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; }}
body {{ width:1200px; height:627px; background:#18191b; font-family:Inter,sans-serif; color:#c9c9c9; overflow:hidden; position:relative; }}
.eb {{ position:absolute; left:56px; top:34px; color:{ORANJE}; font-weight:600; font-size:15px; letter-spacing:.14em; text-transform:uppercase; }}
h1 {{ position:absolute; left:56px; top:58px; color:#fff; font-size:32px; letter-spacing:-.02em; }}
h1 span {{ color:{ORANJE}; }}
.grid {{ position:absolute; left:56px; top:118px; display:grid; grid-template-columns:repeat(3, 352px); gap:18px 20px; }}
.k {{ background:#202124; border:1px solid #303236; border-radius:14px; padding:12px 11px 10px; height:232px; }}
.kh {{ display:flex; align-items:center; gap:9px; margin-bottom:9px; }}
.nr {{ width:24px; height:24px; border-radius:50%; background:{ORANJE}; color:#18191b; font-weight:700; font-size:14px; display:flex; align-items:center; justify-content:center; }}
.kt {{ color:#fff; font-weight:600; font-size:17px; }}
.k svg {{ display:block; border-radius:6px; }}
.ks {{ margin-top:8px; font-size:14.5px; color:#b5b5b5; }}
.bar {{ position:absolute; left:0; right:0; bottom:0; height:8px; background:{ORANJE}; }}
</style></head><body>{DEFS}
<div class="eb">Spiekbriefje · Cumulative Flow Diagram (CFD)</div>
<h1>Waar loopt het vast? <span>Zes patronen om te herkennen</span></h1>
<div class="grid">{kaarten}</div><div class="bar"></div></body></html>"""


def kop():
    r = simuleer(SCENARIO["breder"])
    svg = mini(r, {"Klaar voor test"}, w=520, h=330)
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; }}
  body {{ width: 1200px; height: 627px; background: #18191b; font-family: Inter, sans-serif; color: #c9c9c9; overflow: hidden; position: relative; }}
  .glow {{ position: absolute; left: 640px; top: 80px; width: 620px; height: 620px; border-radius: 50%; background: radial-gradient(circle, rgba(242,140,40,.15), transparent 62%); }}
  .bar {{ position: absolute; left: 0; right: 0; bottom: 0; height: 10px; background: {ORANJE}; }}
  .logo {{ position: absolute; left: 64px; top: 48px; height: 46px; }}
  .eyebrow {{ position: absolute; left: 64px; top: 136px; color: {ORANJE}; font-weight: 600; font-size: 17px; letter-spacing: .14em; text-transform: uppercase; }}
  h1 {{ position: absolute; left: 64px; top: 168px; width: 520px; color: #fff; font-size: 46px; line-height: 1.08; letter-spacing: -.025em; font-weight: 700; }}
  h1 span {{ color: {ORANJE}; }}
  .sub {{ position: absolute; left: 64px; top: 404px; width: 500px; font-size: 20px; line-height: 1.45; color: #b5b5b5; }}
  .sub b {{ color: #e2e2e2; font-weight: 600; }}
  .panel {{ position: absolute; left: 616px; top: 120px; width: 552px; height: 410px; border-radius: 16px; background: #202124; border: 1px solid rgba(242,140,40,.55); padding: 18px 16px; }}
  .ptitle {{ font-size: 14px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {ORANJE}; margin-bottom: 12px; }}
  .panel svg {{ display:block; border-radius: 8px; }}
  .call {{ position: absolute; left: 700px; top: 222px; background: #18191b; border: 1px solid {ORANJE}; border-radius: 10px; padding: 8px 12px; font-size: 16px; color: #fff; font-weight: 600; }}
  .call small {{ display:block; color:#b5b5b5; font-weight:400; font-size:14px; }}
  .leg {{ margin-top: 12px; display:flex; gap:18px; font-size: 14px; color:#b5b5b5; }}
  .leg i {{ display:inline-block; width:13px; height:13px; border-radius:3px; margin-right:6px; vertical-align:-2px; }}
</style></head>
<body>{DEFS}
  <div class="glow"></div>
  <img class="logo" src="bakspa-logo-light.png">
  <div class="eyebrow">Flow zichtbaar maken · deel 1</div>
  <h1>Waar loopt het vast?<br><span>Zes patronen in je Cumulative Flow Diagram</span></h1>
  <div class="sub">Je bord laat zien hoe het er vandaag voor staat. <b>De CFD laat de film zien.</b></div>
  <div class="panel">
    <div class="ptitle">Een band wordt breder</div>
    {svg}
    <div class="leg"><span><i style="background:{ORANJE}"></i>Klaar voor test</span><span><i style="background:rgba(242,140,40,.25);border:1px solid {ORANJE}"></i>Klaar</span><span><i style="background:#8d9096"></i>Werk</span><span><i style="background:#45474c"></i>Wachten</span></div>
  </div>
  <div class="call">Hier stapelt het werk zich op<small>de stap erna is de flessenhals</small></div>
  <div class="bar"></div>
</body></html>"""


def render(namen):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for naam in namen:
            pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
            pg.goto((UIT_HTML / f"{naam}.html").as_uri(), wait_until="load")
            pg.wait_for_timeout(200)
            pg.screenshot(path=str(UIT_PNG / f"{naam}.png"))
            print(naam)
        for bron, doel, schaal in (("cfd/zes-patronen.html", UIT_PNG / "zes-patronen.png", 1),
                                   ("cfd-lezen.html", UIT_PNG.parent / "cfd-lezen-zes-patronen.png", 1)):
            pg = b.new_page(viewport={"width": 1200, "height": 627}, device_scale_factor=schaal)
            pg.goto((HIER / bron).as_uri(), wait_until="load")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(doel))
            print(doel.name)
        b.close()


if __name__ == "__main__":
    namen = maak_alle()
    (UIT_HTML / "zes-patronen.html").write_text(overzicht(), encoding="utf-8")
    (HIER / "cfd-lezen.html").write_text(kop(), encoding="utf-8")
    render(namen)
