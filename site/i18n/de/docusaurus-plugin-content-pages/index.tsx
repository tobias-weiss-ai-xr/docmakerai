import React from 'react';
import LandingPage from '@site/src/components/LandingPage';
import type {LandingStrings} from '@site/src/components/LandingPage';

/**
 * Root landing page (de). Docusaurus picks this up for the de locale (the
 * localized content path shadows src/pages/index.tsx), so /de/ renders it.
 * Mirrors src/pages/index.tsx — same tools, same steps, same structure.
 */
const de: LandingStrings = {
  seoTitle: 'Dokumentation, aufgenommen aus der echten Oberfläche',
  seoDescription:
    'DocMaker AI zeichnet Webanwendungen mit Playwright auf, kommentiert jeden Schritt und veröffentlicht die Aufnahmen als illustrierte Anleitungen in mehreren Versionen. Hier dokumentiert: SOGo 5 und 6, openEduSuite, openSME-compose, next.hessenbox, thunderbird-archive — und agentflow, dokumentiert im Repository.',
  keywords: [
    'DocMaker AI',
    'Screenshot-Pipeline',
    'Docusaurus-Dokumentation',
    'SOGo',
    'openEduSuite',
    'openSME-compose',
    'hessenbox',
    'thunderbird-archive',
    'agentflow',
  ],
  heroAlt: 'DocMaker AI — automatisierte Screenshot-Pipeline',
  title: 'Dokumentation, aufgenommen aus der echten Oberfläche',
  tagline:
    'DocMaker AI — eine automatisierte Screenshot-Pipeline, die Schritt-für-Schritt-Anleitungen veröffentlicht',
  lead: (
    <>
      DocMaker AI zeichnet Webanwendungen mit{' '}
      <a href="https://playwright.dev">Playwright</a> auf, kommentiert jeden
      Klick und jede Eingabe und setzt die Aufnahmen zu illustrierten
      Anleitungen zusammen — veröffentlicht als versionierte
      Dokumentationsseite auf Deutsch und Englisch. Die Pipeline ist nicht an
      ein Produkt gebunden: dieselben Schritte dokumentieren alles, was
      folgt. SOGo ist lediglich dort, wo sie begonnen hat.
    </>
  ),
  toolsLabel: 'Dokumentierte Tools',
  tools: [
    {
      id: 'sogo5',
      badge: 'Groupware',
      title: 'SOGo 5',
      body: 'E-Mail, Kalender, Kontakte und Einstellungen Schritt für Schritt — das vollständige Benutzerhandbuch für SOGo 5.',
      cta: 'Zum SOGo-5-Handbuch',
      to: '/sogo5/',
    },
    {
      id: 'sogo6',
      badge: 'Groupware',
      title: 'SOGo 6',
      body: 'Dieselben Anleitungen, angepasst an die Oberfläche der nächsten SOGo-Generation.',
      cta: 'Zu den SOGo-6-Anleitungen',
      to: '/sogo6/',
    },
    {
      id: 'suite',
      badge: 'Digitaler Arbeitsplatz',
      title: 'openEduSuite',
      body: 'Der Open-Source-Digital-Arbeitsplatz für Hochschulen: SOGo, Nextcloud, XWiki, OpenProject, BigBlueButton und mehr hinter einem einzigen Single Sign-on.',
      cta: 'openEduSuite entdecken',
      to: '/suite/',
      logo: {src: '/img/openedusuite-logo.svg', alt: 'openEduSuite-Logo'},
    },
    {
      id: 'opensme',
      badge: 'Self-Hosting',
      title: 'openSME-compose',
      body: 'Ein selbst hostbarer, auf Docker Compose basierender Anwendungsstack für kleine und mittlere Organisationen: Open-Source-Dienste hinter einem Single Sign-on, mit Betreiberwerkzeugen für Installation, Upgrades und Backups.',
      cta: 'Zur openSME-compose-Dokumentation',
      to: '/opensme/',
    },
    {
      id: 'hessenbox',
      badge: 'Sync & Share',
      title: 'next.hessenbox',
      body: 'Der Sync-and-Share-Dienst des hessischen Hochschulkonsortiums: Dateien, Freigaben, Kalender, Kontakte und Kollaborations-Apps.',
      cta: 'Zu den next.hessenbox-Anleitungen',
      to: '/hessenbox/',
    },
    {
      id: 'tbarch',
      badge: 'E-Mail-Archivierung',
      title: 'thunderbird-archive',
      body: 'Eine Thunderbird-Erweiterung plus MCP-Server, die E-Mails als mit age verschlüsselte, inhaltsadressierte Blobs archiviert.',
      cta: 'Zur thunderbird-archive-Dokumentation',
      to: '/tbarch/',
    },
    {
      id: 'agentflow',
      badge: 'Auf GitHub',
      title: 'agentflow',
      body: 'Ein kleiner Rust-Orchestrator, der deklarative Aufgaben parallel in isolierten Git-Worktrees ausführt, an mehrere LLM-Anbieter verteilt und nur zusammenführt, was seine Abnahmekriterien besteht.',
      cta: 'agentflow-public-Doku auf GitHub',
      href: 'https://github.com/tobias-weiss-ai-xr/agentflow-public',
    },
  ],
  howTitle: 'Wie diese Dokumentation entsteht',
  howLead:
    'Jede Anleitung beginnt als echte Aufnahme der Anwendungsoberfläche. Nichts ist handgezeichnet — was Sie sehen, ist das, was die Anwendung gezeigt hat.',
  steps: [
    {
      title: 'Aufnehmen',
      body: 'Playwright steuert die echte Oberfläche und zeichnet jeden Ablauf als Video auf. Ein Ablauf zählt erst, wenn der erwartete Zustand tatsächlich erreicht ist; ein fehlgeschlagener Lauf liefert kein Bild.',
    },
    {
      title: 'Kommentieren',
      body: 'Pillow versieht jedes Frame mit seinem Schritt und schneidet es auf den Teil der Oberfläche zu, auf den es ankommt — so landet der Blick auf der richtigen Schaltfläche.',
    },
    {
      title: 'Veröffentlichen',
      body: 'ffmpeg setzt die kommentierten Frames zu kurzen Clips zusammen; eine versionierte Docusaurus-Seite hostet die Anleitungen — auf Deutsch und Englisch, parallel.',
    },
    {
      title: 'Prüfen',
      body: 'Automatische Prüfungen bewachen jede Seite: funktionierende Links, ausgewiesene Bildherkunft, Untertitel für jedes Video, gleiche Überschriften in beiden Sprachen und Barrierefreiheitsregeln.',
    },
  ],
  improveTitle: 'Helfen Sie mit',
  improveBody: (
    <>
      Jede Seite hat unten ein <strong>Abstimmungs-Widget</strong> — klicken
      Sie <strong>🔥 Hot</strong>, wenn sie Ihnen geholfen hat,{' '}
      <strong>💩 Slop</strong>, wenn sie nachgebessert werden muss. Die
      Stimmen sind öffentlich auf GitHub Discussions, sodass sichtbar ist,
      welche Seiten Aufmerksamkeit brauchen. Fehler gefunden, oder ein
      weiteres Tool gewünscht?{' '}
      <a href="https://github.com/tobias-weiss-ai-xr/docmakerai/issues">
        Fehler auf GitHub melden
      </a>
      .
    </>
  ),
};

export default function Home(): React.JSX.Element {
  return <LandingPage strings={de} />;
}
