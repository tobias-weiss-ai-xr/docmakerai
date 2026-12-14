/**
 * End-to-end tests for navbar behavior.
 * Runs the same assertions against both doc versions (SOGo 5 and SOGo 6).
 */

import { test, expect } from '@playwright/test';
import { VERSIONS } from './versions';

for (const v of VERSIONS) {
  test.describe(`Navbar (sogo${v})`, () => {
    test('navbar is visible', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      await expect(page.locator('.navbar')).toBeVisible();
    });

    test('logo is not oversized (regression for global img rule)', async ({ page }) => {
      await page.goto(`sogo${v}/`);

      // Light + dark themed variants both match — measure the visible one.
      const logo = page.locator('.navbar__logo img').first();
      await expect(logo).toBeVisible();

      // Logo must be constrained to reasonable size (max-height: 2rem = 32px)
      // This catches the bug where global img {width:640px; height:400px} blew up the logo
      const box = await logo.boundingBox();
      expect(box).not.toBeNull();
      const { width, height } = box!;

      // Logo should be at most ~40px (2rem) in either dimension
      expect(width, 'Logo width should be <= 40px').toBeLessThanOrEqual(40);
      expect(height, 'Logo height should be <= 40px').toBeLessThanOrEqual(40);

      // Should never be the 640px that the old global rule forced
      expect(width, 'Logo width should not be 640px').not.toBe(640);
      expect(height, 'Logo height should not be 400px').not.toBe(400);
    });

    test('logo alt text names the brand (docmakerai)', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      const logo = page.locator('.navbar__logo img').first();
      // The navbar brand is the project name (74b61ed5); the product name
      // "SOGo User Guide" lives on in document titles and in the docs.
      await expect(logo).toHaveAttribute('alt', /docmakerai/);
      await expect(page.locator('.navbar__title')).toHaveText('docmakerai');
    });

    test('navbar brand text is the same on German pages', async ({
      page,
    }) => {
      await page.goto(`de/sogo${v}/`);
      // Brand names are not translated: the DE i18n navbar.json carries
      // "docmakerai" verbatim (was "SOGo 5 Benutzerhandbuch").
      await expect(page.locator('.navbar__title')).toHaveText('docmakerai');
    });

    test('navbar brand follows the version being read', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      const brandLink = page.locator('.navbar__brand');
      // src/theme/Navbar/Logo overrides the configured href so the brand
      // always returns to the home of the version currently open.
      await expect(brandLink).toHaveAttribute(
        'href',
        new RegExp(`sogo${v}\\/$`)
      );
    });

    test('navbar brand preserves the locale on German pages', async ({
      page,
    }) => {
      await page.goto(`de/sogo${v}/`);
      const brandLink = page.locator('.navbar__brand');
      // useBaseUrl prefixes the active locale, so the brand on a German
      // page returns to the German home of the same version.
      await expect(brandLink).toHaveAttribute(
        'href',
        new RegExp(`de/sogo${v}\\/$`)
      );
    });

    test('navbar has SOGo link to the tutorials', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      const navbar = page.locator('.navbar');
      await expect(navbar.getByRole('link', { name: 'SOGo', exact: true })).toBeVisible();
    });

    test('navbar has GitHub link', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      await expect(
        page.locator('.navbar').getByRole('link', { name: /GitHub/ })
      ).toBeVisible();
    });

    test('navbar has version dropdown showing the current version', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      // The dropdown trigger shows the current version; alternatives are hidden.
      await expect(
        page.locator('.navbar').getByRole('button', { name: `SOGo ${v}` })
      ).toBeVisible();
    });

    test('navbar has language dropdown', async ({ page }) => {
      await page.goto(`sogo${v}/`);
      // Locale picker is an icon-only dropdown trigger.
      await expect(
        page.locator('.navbar a[href="#"][aria-haspopup]').first()
      ).toBeVisible();
    });

    test('navbar toggle exists on mobile viewport', async ({ page }) => {
      await page.setViewportSize({ width: 375, height: 667 }); // Mobile
      await page.goto(`sogo${v}/`);
      await expect(page.locator('.navbar__toggle')).toBeVisible();
    });
  });
}

/**
 * Outside the SOGo versions the brand is the project's home, not a jump into
 * SOGo 5: the landing page lists every documented tool as an equal (#35), so
 * a brand that drops the reader into /sogo5/ would contradict it.
 */
const HOME = new URL(
  process.env.PLAYWRIGHT_BASE_URL ??
    'https://tobias-weiss-ai-xr.github.io/docmakerai/',
).pathname;

test.describe('Navbar (site root)', () => {
  test('brand points at the landing page while on it', async ({ page }) => {
    await page.goto('.');
    await expect(page.locator('.landing')).toBeVisible();
    await expect(page.locator('.navbar__brand')).toHaveAttribute('href', HOME);
  });

  test("brand returns to the landing page from another tool's docs", async ({
    page,
  }) => {
    await page.goto('suite/');
    await expect(page.locator('.theme-doc-markdown')).toBeVisible();
    await expect(page.locator('.navbar__brand')).toHaveAttribute('href', HOME);
  });

  test('brand keeps the locale on German pages outside the versions', async ({
    page,
  }) => {
    await page.goto('de/');
    await expect(page.locator('html')).toHaveAttribute('lang', 'de');
    await expect(page.locator('.navbar__brand')).toHaveAttribute(
      'href',
      `${HOME}de/`,
    );
  });
});
