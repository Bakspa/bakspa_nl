// Configuratie van de Bakspa-site (Docusaurus).
// Teksten staan NIET hier, maar in de map `inhoud/` (een bestand per pagina)
// en in de map `blog/` (artikelen). Zie de readme.

const fs = require('fs');
const path = require('path');
const yaml = require('js-yaml');

// De site draait op het eigen domein bakspa.nl (zie ook static/CNAME).
const baseUrl = '/';

// Leest alle .yml-bestanden in `inhoud/` en maakt ze beschikbaar voor de pagina's.
function inhoudPlugin() {
  const dir = path.join(__dirname, 'inhoud');
  return {
    name: 'bakspa-inhoud',
    getPathsToWatch() {
      return [path.join(dir, '*.yml')];
    },
    async loadContent() {
      const data = {};
      for (const file of fs.readdirSync(dir)) {
        if (file.endsWith('.yml')) {
          data[path.basename(file, '.yml')] = yaml.load(fs.readFileSync(path.join(dir, file), 'utf8'));
        }
      }
      return data;
    },
    async contentLoaded({content, actions}) {
      actions.setGlobalData(content);
    },
  };
}

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'BakSpa',
  tagline: 'Van strategie naar aantoonbare waarde',
  favicon: 'img/favicon.svg',

  url: 'https://bakspa.nl',
  baseUrl,
  organizationName: 'Bakspa',
  projectName: 'bakspa_nl',
  // Elke pagina wordt een map met index.html (zoals YottaDots); GitHub Pages vult de / aan.
  trailingSlash: true,

  onBrokenLinks: 'throw',
  onBrokenAnchors: 'warn',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'warn',
    },
  },

  i18n: {
    defaultLocale: 'nl',
    locales: ['nl'],
  },

  stylesheets: [
    'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap',
  ],

  presets: [
    [
      'classic',
      {
        docs: false,
        blog: {
          routeBasePath: 'blog',
          blogTitle: 'Blog',
          blogDescription: 'Praktijkinzichten over Agile, SAFe® en organisatieontwikkeling.',
          showReadingTime: true,
          blogSidebarCount: 0,
          postsPerPage: 'ALL',
          onInlineAuthors: 'ignore',
          onUntruncatedBlogPosts: 'ignore',
          feedOptions: {type: null},
          editUrl: 'https://github.com/Bakspa/bakspa_nl/edit/main/',
        },
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
        sitemap: {},
      },
    ],
  ],

  plugins: [
    inhoudPlugin,
    // Oefenexamen: leest de map `examen/` en maakt /oefenexamen/ en /opfrissen-of-certificeren/.
    require.resolve('./src/plugins/examenPlugin.js'),
    [
      '@docusaurus/plugin-client-redirects',
      {
        // Oude adressen (…/blog/artikel.html) sturen door naar de nieuwe.
        fromExtensions: ['html'],
      },
    ],
  ],

  clientModules: [require.resolve('./src/clientModules/raci.js')],

  themeConfig: {
    image: 'img/social-default.png',
    metadata: [
      {name: 'theme-color', content: '#18191b'},
    ],
    colorMode: {
      defaultMode: 'dark',
      disableSwitch: true,
      respectPrefersColorScheme: false,
    },
    navbar: {
      logo: {
        alt: 'BakSpa',
        src: 'img/logo/bakspa-logo-light.png',
        height: 40,
      },
      // Links naast het logo, rechts de contactknop.
      // activeBaseRegex '^/$' zorgt dat Home alleen op de homepage oplicht.
      items: [
        {to: '/', label: 'Home', position: 'left', activeBaseRegex: '^/$'},
        {to: '/consulting/', label: 'Consulting', position: 'left'},
        {to: '/rte-coaching/', label: 'RTE & Coaching', position: 'left'},
        {to: '/trainingen/', label: 'Trainingen', position: 'left'},
        {to: '/over-mij/', label: 'Over mij', position: 'left'},
        {to: '/blog', label: 'Blog', position: 'left', activeBasePath: 'blog'},
        {to: '/oefenexamen/', label: 'Oefenexamen', position: 'left', activeBasePath: 'oefenexamen'},
        {to: '/contact/', label: 'Contact', position: 'right', className: 'navbar-cta'},
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {label: 'Consulting', to: '/consulting/'},
        {label: 'RTE & Coaching', to: '/rte-coaching/'},
        {label: 'Trainingen', to: '/trainingen/'},
        {label: 'Oefenexamen', to: '/oefenexamen/'},
        {label: 'Over mij', to: '/over-mij/'},
        {label: 'Contact', to: '/contact/'},
      ],
      copyright:
        '© ' + new Date().getFullYear() + ' BakSpa · Willem-Peter Perquin<br><span class="footer-tm">SAFe® en Scaled Agile Framework® zijn geregistreerde handelsmerken van Scaled Agile, Inc. BakSpa is geen onderdeel van Scaled Agile, Inc.</span>',
    },
  },
};

module.exports = config;
