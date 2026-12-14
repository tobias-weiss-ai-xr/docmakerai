/**
 * End-to-end tests for the docmakerai homepage and root routing.
 * Site-level behavior (landing page, locales) stays single;
 * per-version landing pages are checked for both versions.
 */

import { expect, test } from '@playwright/test';
import { VERSIONS } from './versions';

/**
 * The tools the landing page presents — one card each, none privileged.
 * On-site tools link into this site; agentflow's documentation lives in its
 * repository (agentflow-public), so that card leaves the site.
 */
const TOOLS = [
  {title: 'SOGo 5', href: /\/docmakerai\/sogo5\/$/},
  {title: 'SOGo 6', href: /\/docmakerai\/sogo6\/$/},
  {title: 'openEduSuite', href: /\/docmakerai\/suite\/?$/},
  {title: 'openSME-compose', href: /\/docmakerai\/opensme\/?$/},
  {title: 'next.hessenbox', href: /\/docmakerai\/hessenbox\/?$/},
  {title: 'thunderbird-archive', href: /\/docmakerai\/tbarch\/?$/},
  {
    title: 'agentflow',
    href: /github\.com\/tobias-weiss-ai-xr\/agentflow-public\/?$/,
    external: true,
  },
] as const;

/** On-site targets keep the locale: German pages link to /docmakerai/de/….
 *  Works on the regex *source*, where slashes appear escaped (\/docmakerai\/). */
const deHref = (href: RegExp): RegExp =>
  new RegExp(href.source.replace('docmakerai\\/', 'docmakerai\\/de\\/'));

test.describe('Homepage', () => {
  test('root serves the project landing page (no redirect)', async ({ page }) => {
    await page.goto('.');
    await expect(page).toHaveURL(/docmakerai\/$/);
    await expect(page.locator('.landing')).toBeVisible();
    // The root page speaks for the project, not for one documented tool.
    await expect(page).toHaveTitle(/DocMaker AI/);
    await expect(page).not.toHaveTitle(/SOGo/);
  });

  test('landing page introduces the pipeline, not a single tool', async ({
    page,
  }) => {
    await page.goto('.');
    const landing = page.locator('.landing');

    await expect(landing.getByRole('heading', { level: 1 })).toContainText(
      /captured from the real UI/i,
    );
    await expect(landing.getByText(/DocMaker AI/i).first()).toBeVisible();
    await expect(landing.getByText(/Playwright/i).first()).toBeVisible();

    // No tool is the "main thing": the old nucleus framing is gone.
    await expect(landing.getByText(/nucleus/i)).toHaveCount(0);
    const cards = landing.getByRole('list', { name: /documented tools/i }).getByRole('link');
    await expect(cards).toHaveCount(TOOLS.length);
  });

  for (const tool of TOOLS) {
    test(`landing page links to ${tool.title}`, async ({ page }) => {
      await page.goto('.');
      const card = page
        .locator('.landing')
        .getByRole('link', { name: tool.title, exact: true });
      await expect(card).toBeVisible();
      await expect(card).toHaveAttribute('href', tool.href);
      if ('external' in tool && tool.external) {
        await expect(card).toHaveAttribute('target', '_blank');
      } else {
        // Every card is labelled by its product name and carries a category.
        await expect(card).not.toHaveAttribute('target', '_blank');
      }
    });
  }

  for (const tool of TOOLS) {
    if ('external' in tool && tool.external) continue;
    test(`${tool.title} card opens its documentation`, async ({ page }) => {
      await page.goto('.');
      await page
        .locator('.landing')
        .getByRole('link', { name: tool.title, exact: true })
        .click();
      await expect(page).toHaveURL(tool.href);
      await expect(page.locator('.theme-doc-markdown')).toBeVisible();
    });
  }

  test('German landing page lists the same tools in German', async ({ page }) => {
    await page.goto('de/');
    await expect(page.locator('.landing')).toBeVisible();
    await expect(page.locator('html')).toHaveAttribute('lang', 'de');
    const landing = page.locator('.landing');
    await expect(
      landing.getByRole('heading', { level: 1 }),
    ).toContainText(/aus der echten Oberfläche/);
    const cards = landing
      .getByRole('list', { name: /dokumentierte Tools/i })
      .getByRole('link');
    await expect(cards).toHaveCount(TOOLS.length);
    for (const tool of TOOLS) {
      const card = cards.filter({
        has: page.getByRole('heading', { name: tool.title, exact: true }),
      });
      await expect(card).toHaveAttribute(
        'href',
        'external' in tool && tool.external ? tool.href : deHref(tool.href),
      );
    }
    await expect(landing.getByText(/nucleus|Kern dieses Projekts/i)).toHaveCount(0);
  });
});

for (const v of VERSIONS) {
  test.describe(`Homepage (sogo${v})`, () => {
    test('version landing page loads with content', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      await expect(page).toHaveTitle(/SOGo/);
      await expect(page.locator('.theme-doc-markdown')).toBeVisible();
    });
  });
}
