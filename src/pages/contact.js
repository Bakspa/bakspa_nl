import React, {useEffect, useState} from 'react';
import Layout from '@theme/Layout';
import {useLocation} from '@docusaurus/router';
import {usePluginData} from '@docusaurus/useGlobalData';
import Tekst from '@site/src/components/Tekst';
import trainingId from '@site/src/trainingId';

// Teksten: inhoud/contact.yml.
// Links kunnen het formulier alvast invullen: /contact/?onderwerp=rte of /contact/?training=training-<naam>.
export default function Contact() {
  const {contact: c, trainingen} = usePluginData('bakspa-inhoud');
  const {search} = useLocation();
  const [code, setCode] = useState(c.onderwerpen[0].code);
  const [training, setTraining] = useState('');

  useEffect(() => {
    const params = new URLSearchParams(search);
    const gekozen = trainingen.find((t) => trainingId(t.titel) === params.get('training'));
    const onderwerp = gekozen
      ? c.onderwerpen.find((o) => o.training)
      : c.onderwerpen.find((o) => o.code === params.get('onderwerp'));
    if (gekozen) setTraining(gekozen.titel);
    if (onderwerp) setCode(onderwerp.code);
  }, [search]);

  const onderwerp = c.onderwerpen.find((o) => o.code === code);
  const overTraining = Boolean(onderwerp.training);

  function verstuur(e) {
    e.preventDefault();
    const form = e.currentTarget;
    if (!form.reportValidity()) return;
    const d = new FormData(form);
    const subject = onderwerp.label + (overTraining && training ? ': ' + training : '');
    const body = [
      'Naam: ' + d.get('naam'), 'Organisatie: ' + d.get('organisatie'), 'E-mail: ' + d.get('email'),
      'Onderwerp: ' + onderwerp.label,
      ...(overTraining ? ['Training: ' + (training || 'nog niet zeker'), 'Aantal deelnemers: ' + d.get('aantal')] : []),
      '', d.get('bericht'),
    ].join('\n');
    window.location.href = `mailto:${c.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  }

  return (
    <Layout title={c.seo.titel} description={c.seo.beschrijving}>
      <main className="bk">
        <section className="section">
          <div className="wrap contact-grid">
            <div>
              <p className="eyebrow">{c.eyebrow}</p>
              <h1>{c.titel}</h1>
              <p><Tekst>{c.intro}</Tekst></p>
              <p className="contact-line"><a href={`mailto:${c.email}`}>{c.email}</a></p>
              <p className="contact-line"><a href={c.linkedin} rel="noopener noreferrer">LinkedIn</a></p>
            </div>
            <form className="form form-los" noValidate onSubmit={verstuur}>
              <label>Waar gaat het over?
                <select name="onderwerp" value={code} onChange={(e) => setCode(e.target.value)}>
                  {c.onderwerpen.map((o) => <option key={o.code} value={o.code}>{o.label}</option>)}
                </select>
              </label>
              {overTraining && (
                <div className="form-row">
                  <label>Training
                    <select name="training" value={training} onChange={(e) => setTraining(e.target.value)}>
                      <option value="">Nog niet zeker</option>
                      {trainingen.map((t) => <option key={t.titel}>{t.titel}</option>)}
                    </select>
                  </label>
                  <label>Aantal deelnemers<input name="aantal" type="number" min="1" inputMode="numeric" /></label>
                </div>
              )}
              <label>Naam<input name="naam" required autoComplete="name" /></label>
              <label>Organisatie<input name="organisatie" autoComplete="organization" /></label>
              <label>E-mail<input name="email" type="email" required autoComplete="email" /></label>
              <label>Toelichting<textarea name="bericht" rows="4" /></label>
              <button className="btn" type="submit">Verstuur via e-mail</button>
              <p className="form-hint">Dit opent je e-mailprogramma met een vooraf ingevuld bericht.</p>
            </form>
          </div>
        </section>
      </main>
    </Layout>
  );
}
