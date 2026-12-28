import React from 'react';
import Layout from '@theme/Layout';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {usePluginData} from '@docusaurus/useGlobalData';
import {PaginaKop, Secties, ContactBlok} from '@site/src/components/Secties';

// Teksten: inhoud/over-mij.yml
export default function OverMij() {
  const o = usePluginData('bakspa-inhoud')['over-mij'];
  const foto = <img className="portrait" src={useBaseUrl(o.foto)} alt={o.foto_tekst} width="200" height="200" />;
  return (
    <Layout title={o.seo.titel} description={o.seo.beschrijving}>
      <main className="bk">
        <PaginaKop k={o.kop} beeld={foto} />
        <Secties secties={o.secties} begin />
        <ContactBlok c={o.contact} />
      </main>
    </Layout>
  );
}
