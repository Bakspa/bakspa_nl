import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

src_dir = Path(sys.argv[1]).resolve(); out_dir = Path(sys.argv[2]).resolve()
# De platen in het Simplify@Scale-artikel (illustraties/simplify-at-scale-plaat.html en -naast.html) render je op 2× scherp naar static/img/blog/simplify-at-scale/.
# De grafieken in het CFD-artikel maak je met cfd_grafieken.py (die rendert ook cfd-lezen.html).
jobs = [("raci.html", "raci-pm-po-rte-sm.png"), ("delivery.html", "scrum-master-delivery-lead.png"), ("sm-nodig.html", "scrum-master-rol-nog-nodig.png"), ("sasm-psm2.html", "sasm-vs-psm-ii.png"), ("budget.html", "besluiteloosheid-budget-art.png"), ("social-default.html", "../social-default.png"), ("oefenexamen.html", "../oefenexamen.png"), ("art-zonder-sm.html", "art-zonder-scrum-masters-ai.png"), ("apm-examen.html", "agile-product-management-examen.png"), ("ai-effect.html", "ai-effect-rollen-raci.png"), ("uren-story-points.html", "uren-of-story-points-inzet-art.png"), ("plannen-specialisten.html", "plannen-met-specialisten.png"), ("cfd-lezen.html", "cfd-lezen-zes-patronen.png"), ("simplify-at-scale.html", "simplify-at-scale-rabobank.png"), ("teaming.html", "teaming-teams-rond-het-werk.png"), ("teaming-rollen.html", "teaming-rollen-po-sm-rte.png"), ("koffie.html", "eerst-koffie-dan-advies.png"), ("feedback-doos.html", "feedback-aan-je-leidinggevende.png"), ("sparren.html", "eerst-sparren-dan-doen.png")]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for src, out in jobs:
        pg = b.new_page(viewport={"width": 1200, "height": 627}, device_scale_factor=1)
        pg.goto((src_dir / src).as_uri(), wait_until="load")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out_dir / out))
        print(out)
    b.close()
