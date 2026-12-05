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

# Kolommen van het bord, van links naar rechts. In de grafiek liggen ze andersom: Done onderop.
KOLOMMEN = ["To Do", "In Progress", "Ready for Test", "In Test", "Ready for Acceptance", "Done"]
WACHTEN = {"Ready for Test", "Ready for Acceptance"}
# Eén vaste kleur per kolom, in alle grafieken gelijk. Gecontroleerd op kleurenblindheid en
# onderscheid tussen aangrenzende banden (dataviz-validator, donker oppervlak #1d1e21).
# Wachtkolommen krijgen daarnaast een arcering, zodat ze ook zonder kleur herkenbaar zijn.
KLEUR = {
    "To Do": "#4b4f57",
    "In Progress": "#338ced",
    "Ready for Test": "#d28e05",
    "In Test": "#00a888",
    "Ready for Acceptance": "#9887ef",
    "Done": "#e76624",
}
STREEP = {"Ready for Test": "#f6c453", "Ready for Acceptance": "#c9c0ff"}
VLAK = "#1d1e21"
PATROON_ID = {"Ready for Test": "h-rft", "Ready for Acceptance": "h-rfa"}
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
        m5 = min(b["Ready for Acceptance"], acc)
        m4 = min(b["In Test"], p["test"](d) * ruis(d, 4))
        m3 = min(b["Ready for Test"], max(0, p["test_wip"] - (b["In Test"] - m4)))
        m2 = min(b["In Progress"], p["bouw"](d) * ruis(d, 2))
        m1 = min(b["To Do"], p["starten"](d) * ruis(d, 1))
        n["Done"] += m5
        n["Ready for Acceptance"] += m4 - m5
        n["In Test"] += m3 - m4
        n["Ready for Test"] += m2 - m3
        n["In Progress"] += m1 - m2
        n["To Do"] += p["instroom"](d) - m1
        reeks.append(dict(n))
    if "bevries" in p:  # bord niet bijgewerkt: de stand blijft staan, daarna inhalen
        a, z = p["bevries"]
        for d in range(a, z + 1):
            reeks[d] = dict(reeks[a - 1])
    return reeks


def gezond():
    return dict(
        start={"To Do": 9, "In Progress": 8, "Ready for Test": 5, "In Test": 5, "Ready for Acceptance": 4, "Done": 0},
        instroom=lambda d: 1.0, starten=lambda d: 1.0, bouw=lambda d: 1.0, test=lambda d: 1.0,
        test_wip=5, accepteer=lambda d: 1.0,
    )


def patroon(**aanpassing):
    p = gezond()
    p.update(aanpassing)
    return p


SCENARIO = {
    "gezond": gezond(),
    "breder": patroon(test=lambda d: 1.0 if d < 7 else 0.5),
    "lucht": patroon(bouw=lambda d: 1.0 if d < 7 else 0.4),
    "meer-starten": patroon(starten=lambda d: 1.7, bouw=lambda d: 1.15, test=lambda d: 0.85, test_wip=7,
                            accepteer=lambda d: 0.75, instroom=lambda d: 1.6),
    "trapjes": patroon(accepteer=lambda d: 99 if d % 10 == 0 else 0, start={
        "To Do": 9, "In Progress": 8, "Ready for Test": 5, "In Test": 5, "Ready for Acceptance": 0, "Done": 0}),
    "plat": dict(patroon(), bevries=(13, 18)),
    "scope": patroon(instroom=lambda d: 1.0 + (16 if d == 11 else 0) + (10 if d == 21 else 0)),
}


# ---------- tekenen ----------

def vul(k, focus=False):
    if k == "To Do" and focus:
        return "#a3a8b2"  # To Do als focus: licht, zodat hij opvalt
    return f"url(#{PATROON_ID[k]})" if k in WACHTEN else KLEUR[k]


def patronen(m):
    out = ['<defs>']
    for k, pid in PATROON_ID.items():
        out.append(f'<pattern id="{pid}" width="{m}" height="{m}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                   f'<rect width="{m}" height="{m}" fill="{KLEUR[k]}"/><line x1="0" y1="0" x2="0" y2="{m}" stroke="{STREEP[k]}" stroke-width="{m*0.32:.1f}"/></pattern>')
    out.append(f'<pattern id="h-grijs" width="{m}" height="{m}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<rect width="{m}" height="{m}" fill="#55585f"/><line x1="0" y1="0" x2="0" y2="{m}" stroke="#9a9da3" stroke-width="{m*0.32:.1f}"/></pattern>')
    out.append('</defs>')
    return "".join(out)

W, H = 1000, 560
L, R, T, B = 70, 250, 92, 482  # plotgebied: links, rechts (ruimte voor legenda), boven, onder
PW, PH = W - L - R, B - T


def grafiek_svg(reeks, focus=(), extra="", titel="", eyebrow="", ymax=None, focus_alles=False, accent_band=None):
    tot = [sum(s.values()) for s in reeks]
    ymax = ymax or (math.ceil(max(tot) / 10) * 10 + 5)
    x = lambda d: L + PW * d / DAGEN
    y = lambda v: B - PH * v / ymax

    # cumulatieve lijnen, van onder (Done) naar boven (To Do)
    volgorde = list(reversed(KOLOMMEN))
    onder = [0.0] * len(reeks)
    lagen = []
    for k in volgorde:
        boven = [onder[i] + reeks[i][k] for i in range(len(reeks))]
        lagen.append((k, list(onder), boven))
        onder = boven

    s = []
    s.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#1d1e21"/>')
    s.append(patronen(8))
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
    # vlakken: elke kolom zijn eigen kleur, 2px gat ertussen; niet-focus gedimd
    for k, lo, hi in lagen:
        pts = [f"{x(i):.1f},{y(hi[i]):.1f}" for i in range(len(reeks))] + \
              [f"{x(i):.1f},{y(lo[i]):.1f}" for i in reversed(range(len(reeks)))]
        aan = (not focus and not focus_alles) or k in focus or (focus_alles and k not in ("To Do", "Done"))
        op = "" if aan else ' fill-opacity="0.28"'
        s.append(f'<polygon points="{" ".join(pts)}" fill="{vul(k, aan and bool(focus))}"{op} stroke="{VLAK}" stroke-width="2" stroke-linejoin="round"/>')
    for k, lo, hi in lagen:
        if k == "To Do":
            s.append('<polyline fill="none" stroke="#b9bcc2" stroke-width="1.6" points="%s"/>' % (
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
        aan = (not focus and not focus_alles) or k in focus or (focus_alles and k not in ("To Do", "Done"))
        op = "" if aan else ' fill-opacity="0.35"'
        s.append(f'<rect x="{lx}" y="{yy-13}" width="18" height="18" rx="4" fill="{vul(k, aan and bool(focus))}"{op}/>')
        s.append(f'<text x="{lx+28}" y="{yy+1}" class="lg">{k}</text>')
    yy = ly + 22 + len(KOLOMMEN) * 30 + 10
    s.append(f'<rect x="{lx}" y="{yy-13}" width="18" height="18" rx="4" fill="url(#h-grijs)"/>')
    s.append(f'<text x="{lx+28}" y="{yy+1}" class="lg-m">gearceerd = wachtkolom</text>')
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


BREEDTE = {"an": 8.9, "an-o": 9.2, "an-s": 7.7}


def kader(xa, ya, regels, anker):
    """Donker kader achter een tekstblok, zodat het leesbaar is boven gekleurde banden."""
    w = max(len(t) * BREEDTE[c] for c, t in regels) + 20
    h = 20 * len(regels) + 12
    x0 = xa - 10 if anker == "start" else (xa - w + 10 if anker == "end" else xa - w / 2)
    return f'<rect x="{x0:.1f}" y="{ya - 21:.1f}" width="{w:.1f}" height="{h}" rx="8" fill="#16171a" fill-opacity="0.92" stroke="#3a3c41"/>'


def tekstblok(x1, y1, regels, anker="start"):
    out = [kader(x1, y1, regels, anker)]
    for i, (cls, tekst) in enumerate(regels):
        out.append(f'<text x="{x1:.1f}" y="{y1 + i*20:.1f}" class="{cls}" text-anchor="{anker}">{tekst}</text>')
    return "".join(out)


def label(x0, y0, x1, y1, regels, anker="start", kleur=ORANJE):
    """Callout: dunne lijn met stip naar het punt (x0,y0), tekst in een kader bij (x1,y1)."""
    tx = x1 + (14 if anker == "start" else -14)
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1 - 6:.1f}" stroke="{kleur}" stroke-width="1.8"/>'
            f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="5" fill="{kleur}" stroke="#1d1e21" stroke-width="2"/>'
            + tekstblok(tx, y1, regels, anker))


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
    top_bouw = lg["In Progress"][1][d]
    klaar = lg["Done"][1][d]
    d = 6
    top_ip = lg["In Progress"][1]
    done = lg["Done"][1]
    todo = lg["To Do"][1]
    extra = pijl(x(d), y(top_ip[d]) + 3, x(d), y(done[d]) - 3)
    extra += tekstblok(x(d) + 22, y((top_ip[d] + done[d]) / 2) + 2, [("an", "Onderhanden werk"), ("an-s", "flow load = verticaal")])
    v = done[27]
    d0 = next(i + (v - top_ip[i]) / (top_ip[i + 1] - top_ip[i]) for i in range(DAGEN) if top_ip[i] <= v <= top_ip[i + 1])
    extra += pijl(x(d0) + 3, y(v), x(27) - 3, y(v))
    extra += tekstblok(x(21.5), y(v) + 44, [("an", "Doorlooptijd"), ("an-s", "cycle time = horizontaal")], anker="middle")
    extra += tekstblok(x(28.6), y(5), [("an", "Done: wat er af is")], anker="end")
    extra += label(x(21), y(top_ip[21]), x(14), y(70), [("an-o", "Hier begint de klok"), ("an-s", "de story gaat van To Do naar In Progress")])
    extra += label(x(3), y(todo[3]), x(1.2), y(52), [("an-s", "Bovenste lijn: alles wat op het bord kwam")])
    s.append(extra)
    banen["0-zo-lees-je-hem"] = s

    # 1. Een band wordt breder
    r = simuleer(SCENARIO["breder"])
    s, c = grafiek_svg(r, focus={"Ready for Test"}, eyebrow="Patroon 1", titel="Een band wordt breder")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["Ready for Test"]
    s.append(label(x(25), y((lo[25] + hi[25]) / 2), x(23), y(10),
                   [("an-o", "Hier stapelt het werk zich op"), ("an-s", "De stap erna (test) is de flessenhals")], anker="end"))
    banen["1-band-breder"] = s

    # 2. Een band wordt dunner
    r = simuleer(SCENARIO["lucht"])
    s, c = grafiek_svg(r, focus={"Ready for Test", "In Progress"}, eyebrow="Patroon 2", titel="Een band wordt dunner of verdwijnt")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["In Progress"]
    s.append(tekstblok(x(29), y((lo[27] + hi[27]) / 2) - 4, [("an", "Hier zit de flessenhals"), ("an-s", "In Progress groeit")], anker="end"))
    lo, hi = lg["Ready for Test"]
    s.append(label(x(17), y(hi[17]) + 1, x(17) + 40, y(hi[17]) + 70,
                   [("an-o", "Lege wachtkolom: lucht"), ("an-s", "De tester heeft straks niets te doen")]))
    banen["2-band-dunner"] = s

    # 3. Meer starten dan afmaken
    r = simuleer(SCENARIO["meer-starten"])
    s, c = grafiek_svg(r, focus_alles=True, eyebrow="Patroon 3", titel="Meer starten dan afmaken")
    x, y, lg = c["x"], c["y"], c["lagen"]
    hb = lg["In Progress"][1]
    kl = lg["Done"][1]
    s.append(label(x(8), y(hb[8]), x(1), y(64), [("an-s", "Instroom In Progress: loopt steil op")]))
    s.append(label(x(27), y(kl[27]), x(25), y(12), [("an-s", "Done: loopt vlakker")], anker="end"))
    s.append(pijl(x(28), y(hb[28]) + 3, x(28), y(kl[28]) - 3))
    s.append(tekstblok(x(28) - 12, y((hb[28] + kl[28]) / 2) - 4, [("an", "Onderhanden werk groeit"), ("an-s", "dus de doorlooptijd ook")], anker="end"))
    banen["3-meer-starten"] = s

    # 4. Trapjes
    r = simuleer(SCENARIO["trapjes"])
    s, c = grafiek_svg(r, focus={"Ready for Acceptance"}, eyebrow="Patroon 4", titel="Done loopt in trapjes")
    x, y, lg = c["x"], c["y"], c["lagen"]
    lo, hi = lg["Ready for Acceptance"]
    s.append(label(x(27), y((lo[27] + hi[27]) / 2), x(18.8), y(9),
                   [("an-o", "Wacht op de PO"), ("an-s", "pas bij de review accepteren")]))
    s.append(tekstblok(x(11.2), y(3.2), [("an-s", "Een sprong per iteratie")]))
    banen["4-trapjes"] = s

    # 5. Alles plat
    r = simuleer(SCENARIO["plat"])
    s, c = grafiek_svg(r, eyebrow="Patroon 5", titel="Alle lijnen lopen plat")
    x, y, lg = c["x"], c["y"], c["lagen"]
    s.append(f'<rect x="{x(12):.1f}" y="{T-4}" width="{x(18)-x(12):.1f}" height="{B-T+4}" fill="#ffffff" fill-opacity=".05" stroke="#ffffff" stroke-opacity=".8" stroke-width="2" stroke-dasharray="6 5"/>')
    s.append(tekstblok(x(15), T + 18, [("an-o", "Zes dagen niets"), ("an-s", "veranderd")], anker="middle"))
    kl = lg["Done"][1]
    s.append(label(x(19), y(kl[19]), x(21), y(12), [("an-s", "Daarna een sprong: inhalen")]))
    banen["5-alles-plat"] = s

    # 6. Scope erbij
    r = simuleer(SCENARIO["scope"])
    s, c = grafiek_svg(r, focus={"To Do"}, eyebrow="Patroon 6", titel="To Do schiet omhoog")
    x, y, lg = c["x"], c["y"], c["lagen"]
    td = lg["To Do"][1]
    s.append(label(x(11), y(td[11]), x(11) - 30, y(td[11]) - 30, [("an-o", "Werk erbij gezet"), ("an-s", "zonder dat er iets af is")], anker="end"))
    kl = lg["Done"][1]
    s.append(label(x(26), y(kl[26]), x(24), y(12), [("an-s", "Done loopt gewoon door")], anker="end"))
    banen["6-te-doen-omhoog"] = s

    for naam, delen in banen.items():
        (UIT_HTML / f"{naam}.html").write_text(pagina(delen), encoding="utf-8")
    return list(banen)


# ---------- overzicht (1200x627) en kopillustratie ----------

def mini(reeks, focus=(), focus_alles=False, w=330, h=150, markeer=None):
    tot = max(sum(s.values()) for s in reeks)
    ymax = tot * 1.04
    x = lambda d: w * d / DAGEN
    y = lambda v: h - h * v / ymax
    onder = [0.0] * len(reeks)
    out = []
    for k in reversed(KOLOMMEN):
        boven = [onder[i] + reeks[i][k] for i in range(len(reeks))]
        pts = [f"{x(i):.1f},{y(boven[i]):.1f}" for i in range(len(reeks))] + [f"{x(i):.1f},{y(onder[i]):.1f}" for i in reversed(range(len(reeks)))]
        aan = (not focus and not focus_alles) or k in focus or (focus_alles and k not in ("To Do", "Done"))
        op = "" if aan else ' fill-opacity="0.28"'
        out.append(f'<polygon points="{" ".join(pts)}" fill="{vul(k, aan and bool(focus))}"{op} stroke="#202124" stroke-width="1.5" stroke-linejoin="round"/>')
        onder = boven
    if markeer:
        a, z = markeer
        out.append(f'<rect x="{x(a-1):.1f}" y="0" width="{x(z)-x(a-1):.1f}" height="{h}" fill="#fff" fill-opacity=".10" stroke="#fff" stroke-opacity=".7" stroke-dasharray="3 3"/>')
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(out) + "</svg>"


DEFS = '<svg width="0" height="0" style="position:absolute">' + patronen(6) + '</svg>'


def overzicht():
    items = [
        ("1", "Een band wordt breder", "De stap erna is de flessenhals", mini(simuleer(SCENARIO["breder"]), {"Ready for Test"})),
        ("2", "Een band wordt dunner", "Lucht, net na de flessenhals", mini(simuleer(SCENARIO["lucht"]), {"Ready for Test", "In Progress"})),
        ("3", "Meer starten dan afmaken", "Doorlooptijd gaat oplopen", mini(simuleer(SCENARIO["meer-starten"]), focus_alles=True)),
        ("4", "Done loopt in trapjes", "Accepteren in één batch", mini(simuleer(SCENARIO["trapjes"]), {"Ready for Acceptance"})),
        ("5", "Alles loopt plat", "Blokkade, of bord niet bijgewerkt", mini(simuleer(SCENARIO["plat"]), markeer=(13, 18))),
        ("6", "To Do schiet omhoog", "Werk erbij, niets eruit", mini(simuleer(SCENARIO["scope"]), {"To Do"})),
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


def css_vul(k):
    if k in WACHTEN:
        return f"repeating-linear-gradient(135deg,{KLEUR[k]} 0 4px,{STREEP[k]} 4px 6px)"
    return KLEUR[k]


def legenda_html():
    return "".join(f'<span><i style="background:{css_vul(k)}"></i>{k}</span>' for k in KOLOMMEN)


def klok():
    """Figuur: wanneer begint de klok? Lead time, sprint en cycle time op één tijdlijn."""
    # x-posities van de momenten
    X = {"aangemaakt": 70, "sprint": 270, "start": 490, "rft": 640, "test": 720, "rfa": 820, "done": 905}
    seg = [("aangemaakt", "sprint", "repeating-linear-gradient(90deg,#4b4f57 0 10px,transparent 10px 16px)", "Product Backlog"),
           ("sprint", "start", KLEUR["To Do"], "To Do"),
           ("start", "rft", KLEUR["In Progress"], "In Progress"),
           ("rft", "test", css_vul("Ready for Test"), ""),
           ("test", "rfa", KLEUR["In Test"], "In Test"),
           ("rfa", "done", css_vul("Ready for Acceptance"), "")]
    balk = "".join(
        f'<div class="seg" style="left:{X[a]}px;width:{X[b]-X[a]-3}px;background:{bg}"><span>{t}</span></div>'
        for a, b, bg, t in seg)
    momenten = [
        ("aangemaakt", "1", "Story aangemaakt", "Created"),
        ("sprint", "2", "In de sprint gesleept", "status blijft To Do"),
        ("start", "3", "To Do → In Progress", "het team begint"),
        ("done", "", "Done", "")]
    punten = "".join(
        f'<div class="pt{" pt-o" if k=="start" else ""}" style="left:{X[k]-9}px"></div>'
        f'<div class="ml{" ml-o" if k=="start" else ""}" style="left:{X[k]-6}px">'
        + (f'<b class="nr">{nr}</b>' if nr else "") + f'<div><strong>{t}</strong><small>{sub}</small></div></div>'
        for k, nr, t, sub in momenten)
    def beugel(a, b, top, cls, titel, uitleg):
        return (f'<div class="bg {cls}" style="left:{X[a]}px;width:{X[b]-X[a]}px;top:{top}px"></div>'
                f'<div class="bt {cls}" style="left:{X[a]}px;width:{X[b]-X[a]}px;top:{top+14}px"><strong>{titel}</strong><small>{uitleg}</small></div>')
    beugels = (beugel("aangemaakt", "done", 300, "b-lead", "Lead time", "wat de klant en de PO ervaren, inclusief wachten in de backlog")
               + beugel("sprint", "done", 372, "b-sprint", "Tijd in de sprint", "geen statuswissel, dus tools meten dit niet vanzelf")
               + beugel("start", "done", 444, "b-cycle", "Cycle time · doorlooptijd · SAFe: flow time", "hier zie je de flessenhalzen"))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; }}
body {{ width:{W}px; height:{H}px; background:#1d1e21; font-family:Inter,sans-serif; color:#d6d6d6; position:relative; overflow:hidden; }}
.eb {{ position:absolute; left:70px; top:24px; color:{ORANJE}; font-size:15px; font-weight:600; letter-spacing:.12em; text-transform:uppercase; }}
h1 {{ position:absolute; left:70px; top:46px; color:#fff; font-size:25px; font-weight:700; letter-spacing:-.015em; }}
.seg {{ position:absolute; top:206px; height:34px; border-radius:6px; display:flex; align-items:center; justify-content:center; }}
.seg span {{ font-size:13.5px; font-weight:600; color:#fff; white-space:nowrap; text-shadow:0 1px 2px rgba(0,0,0,.6); }}
.pt {{ position:absolute; top:214px; width:18px; height:18px; border-radius:50%; background:#fff; border:3px solid #1d1e21; z-index:2; }}
.pt-o {{ background:{ORANJE}; width:22px; height:22px; top:212px; margin-left:-2px; }}
.ml {{ position:absolute; top:104px; display:flex; gap:8px; width:205px; }}
.ml::after {{ content:""; position:absolute; left:6px; top:62px; height:40px; border-left:1.5px dashed #6b6e75; }}
.ml strong {{ display:block; color:#fff; font-size:15.5px; font-weight:600; line-height:1.25; }}
.ml small {{ display:block; color:#9b9b9b; font-size:13.5px; margin-top:3px; }}
.ml-o strong {{ color:{ORANJE}; }}
.ml-o::after {{ border-color:{ORANJE}; }}
.nr {{ flex:none; width:22px; height:22px; border-radius:50%; background:#3a3c41; color:#fff; font-size:13px; display:flex; align-items:center; justify-content:center; }}
.ml-o .nr {{ background:{ORANJE}; color:#18191b; }}
.bg {{ position:absolute; height:12px; border:2px solid #6b6e75; border-top:none; border-radius:0 0 6px 6px; }}
.bt {{ position:absolute; text-align:center; }}
.bt strong {{ display:block; font-size:15.5px; color:#fff; font-weight:600; }}
.bt small {{ display:block; font-size:13.5px; color:#9b9b9b; margin-top:2px; }}
.b-sprint.bg {{ border-style:dashed; border-top-style:none; }}
.b-cycle.bg {{ border-color:{ORANJE}; border-width:3px; }}
.b-cycle strong {{ color:{ORANJE}; }}
.cols {{ position:absolute; left:{X["start"]}px; top:250px; width:{X["done"]-X["start"]}px; display:flex; font-size:12px; color:#9b9b9b; }}
.leg2 {{ position:absolute; left:70px; top:262px; display:flex; gap:14px; font-size:12.5px; color:#9b9b9b; }}
.leg2 i {{ display:inline-block; width:12px; height:12px; border-radius:3px; margin-right:5px; vertical-align:-1px; }}
</style></head><body>
<div class="eb">Wanneer begint de klok?</div>
<h1>Drie momenten, drie verschillende metingen</h1>
{balk}{punten}
<div class="leg2"><span><i style="background:{css_vul('Ready for Test')}"></i>Ready for Test</span><span><i style="background:{css_vul('Ready for Acceptance')}"></i>Ready for Acceptance</span></div>
{beugels}
</body></html>"""


def kop():
    r = simuleer(SCENARIO["breder"])
    svg = mini(r, {"Ready for Test"}, w=520, h=296)
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; }}
  body {{ width: 1200px; height: 627px; background: #18191b; font-family: Inter, sans-serif; color: #c9c9c9; overflow: hidden; position: relative; }}
  .glow {{ position: absolute; left: 640px; top: 80px; width: 620px; height: 620px; border-radius: 50%; background: radial-gradient(circle, rgba(242,140,40,.15), transparent 62%); }}
  .bar {{ position: absolute; left: 0; right: 0; bottom: 0; height: 10px; background: {ORANJE}; }}
  .logo {{ position: absolute; left: 64px; top: 48px; height: 46px; }}
  .eyebrow {{ position: absolute; left: 64px; top: 136px; color: {ORANJE}; font-weight: 600; font-size: 17px; letter-spacing: .14em; text-transform: uppercase; }}
  h1 {{ position: absolute; left: 64px; top: 168px; width: 520px; color: #fff; font-size: 42px; line-height: 1.08; letter-spacing: -.025em; font-weight: 700; }}
  h1 span {{ color: {ORANJE}; }}
  .sub {{ position: absolute; left: 64px; top: 338px; width: 500px; font-size: 20px; line-height: 1.45; color: #b5b5b5; }}
  .sub b {{ color: #e2e2e2; font-weight: 600; }}
  .panel {{ position: absolute; left: 616px; top: 120px; width: 552px; height: 410px; border-radius: 16px; background: #202124; border: 1px solid rgba(242,140,40,.55); padding: 18px 16px; }}
  .ptitle {{ font-size: 14px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {ORANJE}; margin-bottom: 12px; }}
  .panel svg {{ display:block; border-radius: 8px; }}
  .call {{ position: absolute; left: 700px; top: 222px; background: #18191b; border: 1px solid {ORANJE}; border-radius: 10px; padding: 8px 12px; font-size: 16px; color: #fff; font-weight: 600; }}
  .call small {{ display:block; color:#b5b5b5; font-weight:400; font-size:14px; }}
  .leg {{ margin-top: 12px; display:flex; flex-wrap:wrap; gap:6px 14px; font-size: 13px; color:#b5b5b5; }}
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
    <div class="leg">{legenda_html()}</div><div style="display:none"><span><i style="background:{ORANJE}"></i>Ready for Test</span><span><i style="background:rgba(242,140,40,.25);border:1px solid {ORANJE}"></i>Done</span><span><i style="background:#8d9096"></i>Werk</span><span><i style="background:#45474c"></i>Wachten</span></div>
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
    (UIT_HTML / "7-wanneer-begint-de-klok.html").write_text(klok(), encoding="utf-8")
    render(namen + ["7-wanneer-begint-de-klok"])
