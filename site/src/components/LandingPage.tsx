import React, {type ReactNode} from 'react';
import Link from '@docusaurus/Link';
import Layout from '@theme/Layout';
import useBaseUrl from '@docusaurus/useBaseUrl';
import PageSEO from '@site/src/components/PageSEO';

/**
 * One documented tool on the landing page. Tools documented on this site
 * set `to`; a tool whose documentation lives elsewhere (agentflow, in its
 * repository) sets `href` and gets an external-link marker.
 */
export type LandingTool = {
  id: string;
  badge: string;
  title: string;
  body: string;
  cta: string;
  to?: string;
  href?: string;
  logo?: {src: string; alt: string};
};

export type LandingStep = {title: string; body: string};

/**
 * Copy for one locale of the root landing page (en + de wrappers in
 * src/pages/). Everything the landing page says lives here so the two
 * locale pages stay thin and the copy is greppable in one file.
 */
export type LandingStrings = {
  seoTitle: string;
  seoDescription: string;
  keywords: string[];
  heroAlt: string;
  title: string;
  tagline: string;
  lead: ReactNode;
  toolsLabel: string;
  tools: LandingTool[];
  howTitle: string;
  howLead: string;
  steps: LandingStep[];
  improveTitle: string;
  improveBody: ReactNode;
};

export default function LandingPage({
  strings,
}: {
  strings: LandingStrings;
}): React.JSX.Element {
  return (
    <Layout title={strings.seoTitle}>
      <PageSEO
        title={strings.seoTitle}
        suffix="DocMaker AI"
        description={strings.seoDescription}
        keywords={strings.keywords}
      />
      <div className="landing">
        <section className="landing-hero">
          <img
            src={useBaseUrl('/img/teaser.svg')}
            alt={strings.heroAlt}
            className="landing-hero__img"
          />
          <h1>{strings.title}</h1>
          <p className="landing-hero__tagline">{strings.tagline}</p>
          <p className="landing-hero__lead">{strings.lead}</p>
        </section>

        <section className="landing-section">
          <h2>{strings.toolsLabel}</h2>
          <ul className="landing-cards" aria-label={strings.toolsLabel}>
            {strings.tools.map((tool) => (
              <li key={tool.id}>
                <Link
                  {...(tool.href ? {href: tool.href} : {to: tool.to})}
                  className="landing-card"
                  aria-labelledby={`${tool.id}-title`}
                >
                  {tool.logo && (
                    <img
                      src={useBaseUrl(tool.logo.src)}
                      alt={tool.logo.alt}
                      className="landing-card__logo"
                      width={56}
                      height={56}
                    />
                  )}
                  <span className="landing-card__badge">{tool.badge}</span>
                  <h3 id={`${tool.id}-title`} className="landing-card__title">
                    {tool.title}
                  </h3>
                  <p>{tool.body}</p>
                  <span className="landing-card__cta">
                    {tool.cta}
                    <span aria-hidden="true"> {tool.href ? '↗' : '→'}</span>
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </section>

        <section className="landing-section">
          <h2>{strings.howTitle}</h2>
          <p>{strings.howLead}</p>
          <ol className="landing-steps">
            {strings.steps.map((step) => (
              <li key={step.title}>
                <h3>{step.title}</h3>
                <p>{step.body}</p>
              </li>
            ))}
          </ol>
        </section>

        <section className="landing-section landing-about">
          <h2>{strings.improveTitle}</h2>
          <p>{strings.improveBody}</p>
        </section>
      </div>
    </Layout>
  );
}
