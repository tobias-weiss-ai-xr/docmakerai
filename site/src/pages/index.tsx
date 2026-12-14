import React from 'react';
import LandingPage from '@site/src/components/LandingPage';
import type {LandingStrings} from '@site/src/components/LandingPage';

/**
 * Root landing page (en). Introduces DocMaker AI — the capture pipeline and
 * documentation site — and the tools it documents, as equals: SOGo is where
 * the project started, not its centre.
 */
const en: LandingStrings = {
  seoTitle: 'Documentation captured from the real UI',
  seoDescription:
    'DocMaker AI records web applications with Playwright, annotates every step and publishes the recordings as illustrated, multi-version tutorials in English and German. Documented here: SOGo 5 and 6, openEduSuite, openSME-compose, next.hessenbox, thunderbird-archive — plus agentflow, documented in its repository.',
  keywords: [
    'DocMaker AI',
    'screenshot capture pipeline',
    'Docusaurus documentation',
    'SOGo',
    'openEduSuite',
    'openSME-compose',
    'hessenbox',
    'thunderbird-archive',
    'agentflow',
  ],
  heroAlt: 'DocMaker AI — automated screenshot capture pipeline',
  title: 'Documentation captured from the real UI',
  tagline:
    'DocMaker AI — an automated screen-capture pipeline that publishes step-by-step tutorials',
  lead: (
    <>
      DocMaker AI records web applications with{' '}
      <a href="https://playwright.dev">Playwright</a>, annotates every click
      and keystroke, and assembles the recordings into illustrated guides —
      published as a multi-version documentation site in English and German.
      It is not tied to one product: the same pipeline documents everything
      below. SOGo is simply where it started.
    </>
  ),
  toolsLabel: 'Documented tools',
  tools: [
    {
      id: 'sogo5',
      badge: 'Groupware',
      title: 'SOGo 5',
      body: 'Mail, calendar, contacts and settings explained step by step — the complete user guide for SOGo 5.',
      cta: 'Open the SOGo 5 guide',
      to: '/sogo5/',
    },
    {
      id: 'sogo6',
      badge: 'Groupware',
      title: 'SOGo 6',
      body: 'The same guides, adapted to SOGo’s next-generation interface.',
      cta: 'Open the SOGo 6 guide',
      to: '/sogo6/',
    },
    {
      id: 'suite',
      badge: 'Digital workplace',
      title: 'openEduSuite',
      body: 'The open-source digital workplace for higher education: SOGo, Nextcloud, XWiki, OpenProject, BigBlueButton and more behind one single sign-on.',
      cta: 'Explore openEduSuite',
      to: '/suite/',
      logo: {src: '/img/openedusuite-logo.svg', alt: 'openEduSuite logo'},
    },
    {
      id: 'opensme',
      badge: 'Self-hosting',
      title: 'openSME-compose',
      body: 'A self-hostable, Docker-Compose-based application stack for small and medium organisations: open-source services behind one single sign-on, with operator tooling for installation, upgrades and backups.',
      cta: 'Open the openSME-compose docs',
      to: '/opensme/',
    },
    {
      id: 'hessenbox',
      badge: 'Sync & share',
      title: 'next.hessenbox',
      body: 'The sync-and-share service of the Hessian higher education consortium: files, sharing, calendar, contacts and collaboration apps.',
      cta: 'Open the next.hessenbox guides',
      to: '/hessenbox/',
    },
    {
      id: 'tbarch',
      badge: 'Mail archiving',
      title: 'thunderbird-archive',
      body: 'A Thunderbird extension plus an MCP server that archives your email as age-encrypted, content-addressed blobs.',
      cta: 'Open the thunderbird-archive docs',
      to: '/tbarch/',
    },
    {
      id: 'agentflow',
      badge: 'On GitHub',
      title: 'agentflow',
      body: 'A small Rust orchestrator that runs declarative tasks in parallel on isolated git worktrees, dispatching them to several LLM providers and merging only what passes its acceptance gates.',
      cta: 'agentflow-public docs on GitHub',
      href: 'https://github.com/tobias-weiss-ai-xr/agentflow-public',
    },
  ],
  howTitle: 'How this documentation is made',
  howLead:
    'Every tutorial starts as a real recording of the application’s interface. Nothing is drawn by hand — what you see is what the application showed.',
  steps: [
    {
      title: 'Capture',
      body: 'Playwright drives the real UI and records each workflow as a video. A workflow only counts when the expected state is actually reached; a failed run produces no picture.',
    },
    {
      title: 'Annotate',
      body: 'Pillow labels each frame with its step and crops it to the part of the interface that matters, so the reader’s eye lands on the right control.',
    },
    {
      title: 'Publish',
      body: 'ffmpeg assembles the annotated frames into short clips, and a multi-version Docusaurus site hosts the guides — in English and German, side by side.',
    },
    {
      title: 'Gate',
      body: 'Automated checks guard every page: working links, declared image provenance, captions for every video, heading parity between the locales, and accessibility rules.',
    },
  ],
  improveTitle: 'Help us improve',
  improveBody: (
    <>
      Every page has a <strong>voting widget</strong> at the bottom — click{' '}
      <strong>🔥 Hot</strong> if it helped you, <strong>💩 Slop</strong> if it
      needs work. Votes are public on GitHub Discussions, so it is visible
      exactly which pages need attention. Found a mistake, or want to see
      another tool documented here?{' '}
      <a href="https://github.com/tobias-weiss-ai-xr/docmakerai/issues">
        Open an issue on GitHub
      </a>
      .
    </>
  ),
};

export default function Home(): React.JSX.Element {
  return <LandingPage strings={en} />;
}
