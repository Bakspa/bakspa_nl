import React from 'react';
import Link from '@docusaurus/Link';
import {usePluginData} from '@docusaurus/useGlobalData';
import useBrokenLinks from '@docusaurus/useBrokenLinks';
import Tekst from '@site/src/components/Tekst';

// Bouwstenen die alle pagina's delen. De teksten komen uit de map `inhoud/`.

export function Kop({eyebrow, titel, intro, as: H = 'h2'}) {
  return (
    <header className="section-head">
      {eyebrow && <p className="eyebrow">{eyebrow}</p>}
      <H><Tekst>{titel}</Tekst></H>
      {intro && <p><Tekst>{intro}</Tekst></p>}
    </header>
  );
}

function Alineas({lijst}) {
  return (lijst || []).map((a, i) => <p key={i}><Tekst>{a}</Tekst></p>);
}

// Kop bovenaan een pagina, met een of twee knoppen. `beeld` staat ernaast (bijv. een foto).
export function PaginaKop({k, beeld}) {
  const tekst = (
    <div>
      <p className="eyebrow">{k.eyebrow}</p>
      <h1><Tekst>{k.titel}</Tekst></h1>
      <div className="lead"><Alineas lijst={k.alineas} /></div>
      <div className="cta-row">
        {k.knop && <Link className="btn" to={k.knop_link}>{k.knop}</Link>}
        {k.knop_tweede && <Link className="btn btn-ghost" to={k.knop_tweede_link}>{k.knop_tweede}</Link>}
      </div>
    </div>
  );
  return (
    <section className="bk-hero pagina-kop">
      <div className={'wrap' + (beeld ? ' kop-met-beeld' : '')}>{tekst}{beeld}</div>
    </section>
  );
}

export function Kaarten({kaarten}) {
  return (
    <div className="role-grid">
      {kaarten.map((k) => (
        <article key={k.titel} className="role">
          {k.kop && <p className="eyebrow">{k.kop}</p>}
          <h3>{k.titel}</h3>
          <p><Tekst>{k.tekst}</Tekst></p>
          {k.link && <Link className="link" to={k.link}>{k.link_tekst}</Link>}
        </article>
      ))}
    </div>
  );
}

export function Panelen({panelen}) {
  return (
    <div className="two-col">
      {panelen.map((b) => (
        <article key={b.titel} className="panel">
          <h3>{b.titel}</h3>
          <p><Tekst>{b.tekst}</Tekst></p>
          <ul className="checks">{b.punten.map((p) => <li key={p}><Tekst>{p}</Tekst></li>)}</ul>
        </article>
      ))}
    </div>
  );
}

export function Stappen({stappen}) {
  return (
    <ol className={'steps' + (stappen.length === 3 ? ' steps-3' : '')}>
      {stappen.map((s) => <li key={s.titel}><strong>{s.titel}</strong><span><Tekst>{s.tekst}</Tekst></span></li>)}
    </ol>
  );
}

// De lijst met organisaties uit inhoud/organisaties.yml.
export function Organisaties() {
  const {organisaties} = usePluginData('bakspa-inhoud');
  return <ul className="organisaties">{organisaties.map((o) => <li key={o}>{o}</li>)}</ul>;
}

// Een sectie toont alleen de onderdelen die in het .yml-bestand staan:
// alineas, punten (met punten_kop), kaarten, organisaties, panelen, stappen en slot (een kernzin).
function Sectie({s, alt}) {
  const brokenLinks = useBrokenLinks();
  if (s.id) brokenLinks.collectAnchor(s.id);
  // Tekst en punten naast elkaar als beide er zijn; anders onder elkaar.
  const naast = s.punten && s.alineas;
  const punten = s.punten && (
    <div>
      {s.punten_kop && <p className="punten-kop">{s.punten_kop}</p>}
      <ul className="checks">{s.punten.map((p) => <li key={p}><Tekst>{p}</Tekst></li>)}</ul>
    </div>
  );
  return (
    <section id={s.id} className={'section' + (alt ? ' section-alt' : '')}>
      <div className="wrap">
        <div className={naast ? 'sectie-naast' : undefined}>
          <header className="section-head">
            {s.eyebrow && <p className="eyebrow">{s.eyebrow}</p>}
            <h2><Tekst>{s.titel}</Tekst></h2>
            <Alineas lijst={s.alineas} />
          </header>
          {punten}
        </div>
        {s.kaarten && <Kaarten kaarten={s.kaarten} />}
        {s.organisaties && <Organisaties />}
        {s.panelen && <Panelen panelen={s.panelen} />}
        {s.stappen && <Stappen stappen={s.stappen} />}
        {s.slot && <p className="slot"><Tekst>{s.slot}</Tekst></p>}
      </div>
    </section>
  );
}

// Achtergrond om en om; `begin` bepaalt of de eerste sectie de lichtere achtergrond krijgt.
export function Secties({secties, begin = false}) {
  return secties.map((s, i) => <Sectie key={s.titel} s={s} alt={(i % 2 === 0) === begin} />);
}

// Afsluitend blok met een knop naar de contactpagina.
export function ContactBlok({c}) {
  return (
    <section className="section contact-blok">
      <div className="wrap">
        <div>
          <h2>{c.titel}</h2>
          <p><Tekst>{c.tekst}</Tekst></p>
        </div>
        <Link className="btn" to={c.knop_link}>{c.knop}</Link>
      </div>
    </section>
  );
}
