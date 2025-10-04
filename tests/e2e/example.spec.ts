import { test, expect } from '@playwright/test';

// E2E demo: just ensure landing and API docs links render

test('landing page loads and has Start CTA', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByText('Low-cost web screening for early dementia')).toBeVisible();
  await expect(page.getByRole('link', { name: 'Start' })).toBeVisible();
});
