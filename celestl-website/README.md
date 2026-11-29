# Celestl website

A static HTML site with no build step. Vercel serves this folder (`celestl-website/`) as-is.

## How to deploy
1. Replace the old `celestl-website/` folder and add `tools/` at the repo root, then push:
   `git add -A && git commit -m "Redesign + SEO" && git push`
2. In Vercel, go to Project → Settings → General and set **Root Directory** to `celestl-website`, so `vercel.json` and clean URLs work.
3. In Vercel, go to Settings → Domains and add `www.celestl.in` (primary) and `celestl.in` (redirect to www). Update DNS at your registrar as Vercel shows.

## Editing content
Pages are generated from the Python files in `/tools`, which is not deployed:
- `tools/data.py`: services, packages and prices, homepage FAQ
- `tools/cases.py`: case studies
- `tools/workflows.py`: workflow library. **Add a new workflow here each day.**
- `tools/blog.py`: blog posts
- `tools/services.py`: service pages

After editing, run `python3 tools/build.py` from the repo root. It rebuilds every page **and the sitemap**, then you push.
(Small text fixes can also be made directly in the .html files, but the next build will overwrite them.)

## New in this version
- Light and dark mode: a toggle in the header. It follows the visitor's system setting by default.
- The booking section (`/#book`) embeds your Cal.com 15-minute event inline. The calendar link is set in `tools/home.py` (`data-cal-link`). "Send a brief" is the second tab, also reachable via `/#brief`.
- Pricing, founder story (/about) and the workflow library now live on their own pages to keep the homepage short.
- Legal: /privacy, /cookies and /terms (with a table of contents). Analytics only load after a visitor clicks Accept on the cookie banner.
- Footer has "Ask AI about Celestl" links (ChatGPT, Claude, Perplexity, Google AI Mode, Grok).
- Blog: currently an empty "coming soon" page (noindex, not in the sitemap). When articles are ready, add them to tools/blog.py, restore the listing in tools/inner.py (blog function) and remove noindex.

## Fill these in before outreach (most important first)
1. **Case study numbers** in `tools/cases.py`: `metric`, `results`, `Timeline` (marked TODO). Use real numbers only.
2. **Testimonials**: un-hide `#testimonials` in `index.html` (or `tools/home.py`) once you have 2–3 real quotes with permission. Add a `quote` to each case study.
3. **Contact form**: get a free key at web3forms.com and paste it into `WEB3FORMS_KEY` in `js/main.js`. Until then the form opens the visitor's email app.
4. **Analytics**: paste your GA4 ID and Microsoft Clarity ID into `js/analytics.js`.
5. **Prices** (optional but recommended): set `price` in `tools/data.py`, e.g. "From ₹40,000".
6. **Workflow demo**: set the `loom` link and `json_download` link in `tools/workflows.py`.
7. **Check claims are true for you**: "Taking on 2 new projects for December" (hero), the timelines (5–10 days, 2–3 weeks, 4–8 weeks), "2 weeks of fixes", "quote within 48 hours", and payment terms on `/pricing`.
8. **Legal**: privacy, cookies and terms are detailed, but have a lawyer review them before larger contracts. Add your city to "Governing law" in tools/legal.py if you want a specific jurisdiction.
9. **Founder photo**: replace `assets/komal-siddharth.png` with a 600×600 or larger version.

## After going live (Google)
1. Search Console: add the domain property `celestl.in` (DNS verify), submit `https://www.celestl.in/sitemap.xml`, then use URL Inspection → Request indexing on the main pages.
2. Create a Google Business Profile for Celestl.
3. Add Celestl to Clutch, GoodFirms, DesignRush and the n8n experts directory, with links back to the site.
4. Post the LinkedIn link in the first comment with UTMs: `?utm_source=linkedin&utm_medium=social&utm_campaign=workflows`
