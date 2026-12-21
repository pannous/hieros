import { chromium } from 'playwright';
const stacks = { before: 'Georgia, serif', serif: 'Georgia, "Times New Roman", "Nirmala UI", serif',
  sans: 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif',
  mono: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace' };
const browser = await chromium.launch();
const page = await browser.newPage();
await page.setContent(Object.entries(stacks).map(([k, s]) =>
  `<p style='font:28px ${s.replace(/'/g, '')}'>${k}: abc \u{FF423}\u{FF420}\u{FF409}\u{FF417} 9hcco89</p>`).join(''));
await page.screenshot({ path: '../probes/pua_render_check.png' });
await browser.close();
