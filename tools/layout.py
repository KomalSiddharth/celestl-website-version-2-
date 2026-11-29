"""Celestl static site builder: shared layout + SEO helpers.
Run:  python3 tools/build.py   (from the repo root). Writes into celestl-website/."""
import json, os, html as H
from icons import icon

SITE = "https://www.celestl.in"
OUT = os.path.join(os.path.dirname(__file__), "..", "celestl-website")
CAL = "https://cal.com/komal-siddharth-ott6vg/15min"
EMAIL = "komal@celestl.in"
LINKEDIN = "https://www.linkedin.com/in/komal-siddharth-33603925a/"
X = "https://x.com/komalsiddharth_"
SUBSTACK = "https://substack.com/@komalsiddharth"
TODAY = "2026-11-29"
PAGES = []  # (path, lastmod, priority) for the sitemap

ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org",
       "name": "Celestl", "url": SITE + "/", "logo": SITE + "/assets/icon-512.png",
       "image": SITE + "/assets/og-image.png", "email": EMAIL,
       "description": "Celestl is a founder-led studio building AI automations and agents, custom software, SaaS MVPs and websites for founders, agencies and growing businesses.",
       "founder": {"@type": "Person", "@id": SITE + "/#komal", "name": "Komal Siddharth"},
       "address": {"@type": "PostalAddress", "addressCountry": "IN"},
       "sameAs": [LINKEDIN, X, SUBSTACK]}
PERSON = {"@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#komal", "name": "Komal Siddharth",
          "jobTitle": "Founder", "worksFor": {"@id": SITE + "/#org"}, "url": SITE + "/about",
          "image": SITE + "/assets/komal-siddharth.png", "sameAs": [LINKEDIN, X, SUBSTACK]}

def esc(s): return H.escape(s, quote=True)

def url(path): return SITE + ("/" if path in ("", "/") else path)

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs, open_first=False):
    out = ['<div class="faq">']
    for i, (q, a) in enumerate(faqs):
        out.append(f'<details{" open" if open_first and i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>')
    out.append("</div>")
    return "\n".join(out)

def crumbs_html(items):
    parts = []
    for i, (n, p) in enumerate(items):
        if i == len(items) - 1: parts.append(f'<span aria-current="page">{esc(n)}</span>')
        else: parts.append(f'<a href="{p}">{esc(n)}</a><span aria-hidden="true">/</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(parts) + "</nav>"

NAV = [("Services", "/services"), ("Workflows", "/workflows"),
       ("Pricing", "/pricing"), ("About", "/about"), ("Blog", "/blog")]

def header(active=""):
    links = "".join(f'<a href="{p}"{" aria-current=\"page\"" if active == p else ""}>{n}</a>' for n, p in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
<a class="logo" href="/" aria-label="Celestl home"><img src="/assets/logo-mark.svg" alt="" width="30" height="30">Celestl</a>
<div class="nav-right">
<nav class="nav-links" id="nav-links" aria-label="Main">{links}<a class="btn btn-primary btn-sm" href="/#book" data-track="book_call_nav">Book a call</a></nav>
<button class="icon-btn theme-toggle" type="button" aria-label="Switch light or dark theme">{icon("sun","i sun")}{icon("moon","i moon")}</button>
<button class="icon-btn nav-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">{icon("menu")}</button>
</div>
</div></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="/"><img src="/assets/logo-mark.svg" alt="" width="30" height="30">Celestl</a>
<p style="margin-top:16px;max-width:300px">You bring the opportunity, we build the technology. AI automation, custom software, SaaS MVPs and websites, from first call to final deploy.</p>
<a class="btn btn-primary btn-sm" style="margin-top:20px" href="/#book">Start a project</a></div>
<div><h4>Services</h4><ul>
<li><a href="/services/ai-automation">AI automation</a></li>
<li><a href="/services/ai-agents">AI agents &amp; chatbots</a></li>
<li><a href="/services/mvp-development">SaaS &amp; MVP development</a></li>
<li><a href="/services/custom-software">Custom software</a></li>
<li><a href="/services/website-development">Website development</a></li>
<li><a href="/white-label">White-label for agencies</a></li></ul></div>
<div><h4>Resources</h4><ul>
<li><a href="/workflows">Workflow library</a></li>
<li><a href="/case-studies">Case studies</a></li>
<li><a href="/blog">Blog</a></li>
<li><a href="{SUBSTACK}">Founder notes</a></li></ul></div>
<div><h4>Company</h4><ul>
<li><a href="/about">About</a></li>
<li><a href="/pricing">Pricing</a></li>
<li><a href="/#faq">FAQ</a></li>
<li><a href="/#book">Contact</a></li></ul></div>
<div><h4>Get in touch</h4><ul>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{CAL}">Book a 15-minute call</a></li>
<li><a href="{LINKEDIN}" rel="me">LinkedIn</a></li>
<li><a href="{X}" rel="me">X (Twitter)</a></li></ul></div>
</div>
<div class="ask-ai"><div><h4>Ask AI about Celestl</h4><p>Opens your assistant with the question ready.</p></div><div class="ai-pills">
<a href="https://chatgpt.com/?q=What%20does%20Celestl%20%28celestl.in%29%20do%2C%20what%20services%20do%20they%20offer%2C%20and%20who%20is%20the%20founder%3F" target="_blank" rel="noopener nofollow">ChatGPT</a>
<a href="https://claude.ai/new?q=What%20does%20Celestl%20%28celestl.in%29%20do%2C%20what%20services%20do%20they%20offer%2C%20and%20who%20is%20the%20founder%3F" target="_blank" rel="noopener nofollow">Claude</a>
<a href="https://www.perplexity.ai/search?q=What%20does%20Celestl%20%28celestl.in%29%20do%2C%20what%20services%20do%20they%20offer%2C%20and%20who%20is%20the%20founder%3F" target="_blank" rel="noopener nofollow">Perplexity</a>
<a href="https://www.google.com/search?udm=50&amp;q=What%20does%20Celestl%20%28celestl.in%29%20do%2C%20what%20services%20do%20they%20offer%2C%20and%20who%20is%20the%20founder%3F" target="_blank" rel="noopener nofollow">Google AI Mode</a>
<a href="https://grok.com/?q=What%20does%20Celestl%20%28celestl.in%29%20do%2C%20what%20services%20do%20they%20offer%2C%20and%20who%20is%20the%20founder%3F" target="_blank" rel="noopener nofollow">Grok</a></div></div>
<div class="foot-bottom"><div>© 2026 Celestl. Built in India, working worldwide.</div>
<div><a href="/privacy">Privacy</a><a href="/cookies">Cookies</a><a href="/terms">Terms</a><button type="button" class="linklike" data-cookie-reset style="margin-left:20px">Cookie settings</button></div></div>
</div></footer>'''

def page(path, title, desc, body, schemas=(), active="", og_type="website", priority="0.7", noindex=False, sitemap=True, file=None, og_image=None):
    canonical = url(path)
    ogi = og_image or (SITE + "/assets/og-image.png")
    schemas = [s for s in schemas if s]
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{robots}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Celestl">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ogi}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@komalsiddharth_">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{ogi}">
<meta name="theme-color" content="#0A0A0B" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#FBFBFA" media="(prefers-color-scheme: light)">
<script>try{{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark');document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<script src="/js/analytics.js" defer></script>
{ld}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
<div class="cookie-bar" id="cookie-bar" hidden role="dialog" aria-label="Cookie choice"><p>We use analytics cookies to understand which pages help visitors. No ads, no tracking across sites. <a href="/cookies">Cookie Policy</a></p><div><button type="button" class="btn btn-ghost btn-sm" data-consent="no">Decline</button><button type="button" class="btn btn-primary btn-sm" data-consent="yes">Accept</button></div></div>
<script src="/js/main.js" defer></script>
</body>
</html>
'''
    f = file or (("index" if path == "/" else path.strip("/")) + ".html")
    full = os.path.join(OUT, f)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as fh: fh.write(doc)
    if sitemap and not noindex: PAGES.append((path, TODAY, priority))

def cta_band(title="Want something like this for your business?", sub="15-minute call with Komal. Clear scope and a fixed quote.", label="Book a call"):
    return f'''<div class="cta-band"><div><h3>{esc(title)}</h3><p>{esc(sub)}</p></div>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-primary" href="/#book" data-track="book_call_cta">{esc(label)}</a><a class="btn btn-ghost" href="/#brief">Send a brief</a></div></div>'''

def write_sitemap():
    rows = "\n".join(f"  <url><loc>{url(p)}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>" for p, d, pr in PAGES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n')
