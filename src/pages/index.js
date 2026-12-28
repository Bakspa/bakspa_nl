import React, {useEffect} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {usePluginData} from '@docusaurus/useGlobalData';
import useBrokenLinks from '@docusaurus/useBrokenLinks';
import Tekst from '@site/src/components/Tekst';
import {Kop, Kaarten, Secties, ContactBlok} from '@site/src/components/Secties';

// De opbouw van de homepage. Alle teksten staan in inhoud/home.yml.

// Tot december 2026 stond alles op de homepage. Oude links zoals /#trainingen of
// /#training-<naam> (bijv. op LinkedIn) sturen door naar de nieuwe pagina.
const VERHUISD = {
  trainingen: '/trainingen/#trainingen', vormen: '/trainingen/#vormen', faq: '/trainingen/#faq',
  rollen: '/consulting/', over: '/over-mij/', contact: '/contact/',
};
function nieuwAdres(hash) {
  const anker = hash.replace(/^#/, '');
  return anker.startsWith('training-') ? `/trainingen/#${anker}` : VERHUISD[anker];
}

function Hero({h}) {
  return (
    <section className="bk-hero" id="top">
      <div className="wrap hero-grid">
        <div>
          <p className="eyebrow">{h.eyebrow}</p>
          <h1><Tekst>{h.titel}</Tekst></h1>
          <p className="hero-ondertitel">{h.ondertitel}</p>
          <div className="lead">{h.alineas.map((a, i) => <p key={i}><Tekst>{a}</Tekst></p>)}</div>
          <div className="cta-row">
            <Link className="btn" to={h.knop_link}>{h.knop}</Link>
            <Link className="btn btn-ghost" to={h.knop_tweede_link}>{h.knop_tweede}</Link>
          </div>
          <ul className="badges" aria-label="Rollen">
            {(h.rollen || []).map((r) => <li key={r}>{r}</li>)}
          </ul>
        </div>
        <figure className="hero-art" aria-hidden="true">
          <svg viewBox="0 0 400 400">
            <circle cx="200" cy="200" r="180" fill="none" stroke="#303236" strokeWidth="2" />
            <circle cx="200" cy="200" r="120" fill="none" stroke="#3a3c40" strokeWidth="2" strokeDasharray="4 10" />
            <circle cx="200" cy="200" r="100" fill="rgba(242,140,40,0.09)" />
            <g className="dots">
              <circle cx="200" cy="20" r="14" fill="#f28c28" />
              <circle cx="356" cy="110" r="10" fill="#9b9b9b" />
              <circle cx="356" cy="290" r="14" fill="#f5a14f" />
              <circle cx="200" cy="380" r="10" fill="#9b9b9b" />
              <circle cx="44" cy="290" r="14" fill="#f28c28" />
              <circle cx="44" cy="110" r="10" fill="#9b9b9b" />
            </g>
            <circle cx="200" cy="200" r="64" fill="#f28c28" />
            <text x="200" y="207" textAnchor="middle" fontFamily="Inter, sans-serif" fontSize="22" fill="#18191b" fontWeight="700">Waarde</text>
          </svg>
        </figure>
      </div>
    </section>
  );
}

function Expertise({e}) {
  return (
    <section id="expertise" className="section">
      <div className="wrap">
        <Kop eyebrow={e.eyebrow} titel={e.titel} />
        <Kaarten kaarten={e.kaarten} />
      </div>
    </section>
  );
}

function Ervaring({e}) {
  return (
    <section id="ervaring" className="section section-alt ervaring">
      <div className="wrap">
        <Kop eyebrow={e.eyebrow} titel={e.titel} intro={e.tekst} />
        <ul className="organisaties">{e.organisaties.map((o) => <li key={o}>{o}</li>)}</ul>
        <Link className="link" to={e.link}>{e.link_tekst}</Link>
      </div>
    </section>
  );
}

function BlogKaart({b}) {
  return (
    <Link className="post-card" to={b.link}>
      <img src={useBaseUrl(b.afbeelding)} alt="" width="1200" height="627" loading="lazy" />
      <div className="post-card-body">
        <p className="post-meta">{b.categorie}</p>
        <h3>{b.titel}</h3>
        <p>{b.tekst}</p>
      </div>
    </Link>
  );
}

function Blog({b, linkedin}) {
  return (
    <section id="blog" className="section">
      <div className="wrap">
        <Kop {...b} />
        <div className="post-grid">{b.uitgelicht.map((p) => <BlogKaart key={p.link} b={p} />)}</div>
        <p className="note"><Link to="/blog">Alle artikelen</Link> · <a href={linkedin} rel="noopener noreferrer">Volg mij op LinkedIn</a></p>
      </div>
    </section>
  );
}

export default function Home() {
  const {home, contact} = usePluginData('bakspa-inhoud');
  const brokenLinks = useBrokenLinks();
  ['top', 'expertise', 'ervaring', 'blog'].forEach((a) => brokenLinks.collectAnchor(a));
  useEffect(() => {
    const adres = nieuwAdres(window.location.hash);
    if (adres) window.location.replace(adres);
  }, []);
  return (
    <Layout title={home.seo.titel} description={home.seo.beschrijving}>
      <main className="bk">
        <Hero h={home.hero} />
        <Secties secties={home.secties} begin />
        <Expertise e={home.expertise} />
        <Ervaring e={home.ervaring} />
        <Blog b={home.blog} linkedin={contact.linkedin} />
        <ContactBlok c={home.contact} />
      </main>
    </Layout>
  );
}
