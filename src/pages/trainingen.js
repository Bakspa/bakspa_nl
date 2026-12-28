import React, {useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {usePluginData} from '@docusaurus/useGlobalData';
import useBrokenLinks from '@docusaurus/useBrokenLinks';
import Tekst from '@site/src/components/Tekst';
import trainingId from '@site/src/trainingId';
import {Kop, PaginaKop, Panelen, Stappen, Secties, ContactBlok} from '@site/src/components/Secties';

// Teksten: inhoud/trainingspagina.yml. Het trainingsaanbod: inhoud/trainingen.yml.

const LABELS = {leiders: 'Leiders', teams: 'Teams', rollen: 'Rol', portfolio: 'Portfolio', techniek: 'Techniek', micro: 'Micro-credential'};
const FILTERS = [
  ['all', 'Alles'], ['ai', 'AI-Empowered'], ['leiders', 'Leiders & management'], ['teams', 'Teams'],
  ['rollen', 'Specifieke rollen'], ['portfolio', 'Portfolio & product'], ['techniek', 'Techniek'], ['micro', 'Micro-credentials'],
];
const isJa = (v) => v === true || v === 'ja' || v === 'Ja';

function Trainingen({t, lijst}) {
  const [filter, setFilter] = useState('all');
  // Ankers per training aanmelden bij Docusaurus, zodat links als /trainingen/#training-… niet als 'broken anchor' gelden.
  const brokenLinks = useBrokenLinks();
  lijst.forEach((c) => brokenLinks.collectAnchor(trainingId(c.titel)));
  const zichtbaar = lijst.filter((c) => filter === 'all' || (filter === 'ai' ? isJa(c.ai) : c.categorie === filter));
  return (
    <section id="trainingen" className="section">
      <div className="wrap">
        <Kop {...t} />
        <div className="filters" role="group" aria-label="Filter trainingen">
          {FILTERS.map(([k, label]) => (
            <button key={k} type="button" className={'chip' + (filter === k ? ' is-active' : '')} onClick={() => setFilter(k)}>{label}</button>
          ))}
        </div>
        <div className="course-grid" aria-live="polite">
          {zichtbaar.map((c) => (
            <article key={c.titel} id={trainingId(c.titel)} className={'course' + (isJa(c.ai) ? ' is-ai' : '')}>
              <div className="course-top">
                <span className="tags">
                  <span className="tag">{LABELS[c.categorie] || c.categorie}</span>
                  {isJa(c.ai) && <span className="tag tag-ai">AI</span>}
                  {isJa(c.nieuw) && <span className="tag tag-new">Nieuw</span>}
                </span>
                <span className="days">{c.dagen ? `${c.dagen} dagen` : 'Korte sessie'}</span>
              </div>
              <h3>{c.titel}</h3>
              <p className="course-text">{c.tekst}</p>
              <p className="cert">{c.categorie === 'micro' ? c.certificering : `Certificering: ${c.certificering}`}</p>
              <Link className="link" to={`/contact/?training=${trainingId(c.titel)}`}>Aanvragen →</Link>
            </article>
          ))}
        </div>
        {t.noot && <p className="note"><Tekst>{t.noot}</Tekst></p>}
      </div>
    </section>
  );
}

function Vormen({v}) {
  return (
    <section id="vormen" className="section section-alt">
      <div className="wrap">
        <Kop {...v} />
        <Panelen panelen={v.blokken} />
        <Stappen stappen={v.stappen} />
      </div>
    </section>
  );
}

function Faq({f}) {
  return (
    <section id="faq" className="section faq">
      <div className="wrap narrow">
        <Kop {...f} />
        {f.vragen.map((q) => (
          <details key={q.vraag}>
            <summary>{q.vraag}</summary>
            <p><Tekst>{q.antwoord}</Tekst></p>
          </details>
        ))}
      </div>
    </section>
  );
}

export default function TrainingenPagina() {
  const {trainingspagina: p, trainingen} = usePluginData('bakspa-inhoud');
  const brokenLinks = useBrokenLinks();
  ['trainingen', 'vormen', 'faq'].forEach((a) => brokenLinks.collectAnchor(a));
  return (
    <Layout title={p.seo.titel} description={p.seo.beschrijving}>
      <main className="bk">
        <PaginaKop k={p.kop} />
        <Trainingen t={p.aanbod} lijst={trainingen} />
        <Vormen v={p.vormen} />
        <Secties secties={p.secties} />
        <Faq f={p.faq} />
        <ContactBlok c={p.contact} />
      </main>
    </Layout>
  );
}
