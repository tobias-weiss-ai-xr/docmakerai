/**
 * End-to-end tests for the docmakerai homepage and root routing.
 * Site-level behavior (landing page, locales) stays single;
 * per-version landing pages are checked for both versions.
 *
 * Paths are derived from the base URL so the same spec runs against the
 * production deploy (/docmakerai/), a PR preview (/docmakerai/preview/pr-N/)
 * and a local build — nothing here may hardcode the site root.
 */

import { expect, test } from '@playwright/test';
import { VERSIONS } from './versions';

/** Site root under test, with trailing slash (e.g. /docmakerai/preview/pr-35/). */
const ROOT = new URL(
  process.env.PLAYWRIGHT_BASE_URL ??
    'https://tobias-weiss-ai-xr.github.io/docmakerai/',
).pathname;

/** PR previews are built with `--locale en`: no German pages there. */
const ON_PREVIEW = ROOT.includes('/preview/');

/**
 * The tools the landing page presents — one card each, none privileged.
 * On-site tools give their route below the site root; agentflow's
 * documentation lives in its repository (agentflow-public), so that card
 * leaves the site.
 */
const TOOLS = [
  {title: 'SOGo 5', path: 'sogo5/'},
  {title: 'SOGo 6', path: 'sogo6/'},
  {title: 'openEduSuite', path: 'suite/?'},
  {title: 'openSME-compose', path: 'opensme/?'},
  {title: 'next.hessenbox', path: 'hessenbox/?'},
  {title: 'thunderbird-archive', path: 'tbarch/?'},
  {
    title: 'agentflow',
    href: /github\.com\/tobias-weiss-ai-xr\/agentflow-public\/?$/,
  },
] as const;

type Tool = (typeof TOOLS)[number];
const isExternal = (tool: Tool): boolean => 'href' in tool;

/** Expected card href. On-site targets keep the locale (…/de/sogo5/). */
const hrefOf = (tool: Tool, locale = ''): RegExp =>
  'href' in tool ? tool.href : new RegExp(`${ROOT}${locale}${tool.path}$`);

const toolCard = (page: import('@playwright/test').Page, tool: Tool) =>
  page
    .locator('.landing')
    .getByRole('link', { name: tool.title, exact: true });

test.describe('Homepage', () => {
  test('root serves the project landing page (no redirect)', async ({
    page,
  }) => {
    await page.goto('.');
    await expect(page).toHaveURL(test.info().project.use.baseURL as string);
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
    const cards = landing
      .getByRole('list', { name: /documented tools/i })
      .getByRole('link');
    await expect(cards).toHaveCount(TOOLS.length);
  });

  for (const tool of TOOLS) {
    test(`landing page links to ${tool.title}`, async ({ page }) => {
      await page.goto('.');
      const card = toolCard(page, tool);
      await expect(card).toBeVisible();
      await expect(card).toHaveAttribute('href', hrefOf(tool));
      // Cards are labelled by their product name and carry a category.
      await expect(card).toHaveAttribute('aria-labelledby', /^[a-z0-9]+-title$/);
      if (isExternal(tool)) {
        await expect(card).toHaveAttribute('target', '_blank');
      } else {
        await expect(card).not.toHaveAttribute('target', '_blank');
      }
    });
  }

  for (const tool of TOOLS) {
    if (isExternal(tool)) continue;
    test(`${tool.title} card opens its documentation`, async ({ page }) => {
      await page.goto('.');
      await toolCard(page, tool).click();
      await expect(page).toHaveURL(hrefOf(tool));
      await expect(page.locator('.theme-doc-markdown')).toBeVisible();
    });
  }

  test('German landing page lists the same tools in German', async ({
    page,
  }) => {
    test.skip(ON_PREVIEW, 'PR previews are built with --locale en only');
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
      await expect(card).toHaveAttribute('href', hrefOf(tool, 'de/'));
    }
    await expect(
      landing.getByText(/nucleus|Kern dieses Projekts/i),
    ).toHaveCount(0);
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
