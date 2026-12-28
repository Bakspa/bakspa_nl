import React from 'react';
import Layout from '@theme/Layout';
import {usePluginData} from '@docusaurus/useGlobalData';
import {PaginaKop, Secties, ContactBlok} from '@site/src/components/Secties';

// Een dienstenpagina. `bestand` is de naam van het .yml-bestand in `inhoud/`.
export default function Dienst({bestand}) {
  const d = usePluginData('bakspa-inhoud')[bestand];
  return (
    <Layout title={d.seo.titel} description={d.seo.beschrijving}>
      <main className="bk">
        <PaginaKop k={d.kop} />
        <Secties secties={d.secties} begin />
        <ContactBlok c={d.contact} />
      </main>
    </Layout>
  );
}
