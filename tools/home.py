from layout import *
from icons import icon
from data import SERVICES, PACKAGES, RETAINER, HOME_FAQS
from cases import CASES
from workflows import WORKFLOWS
from blog import POSTS

def packages_html():
    out = []
    for p in PACKAGES:
        items = "".join(f"<li>{esc(i)}</li>" for i in p["items"])
        badge = '<span class="badge">Most popular</span>' if p["featured"] else ""
        out.append(f'''<div class="card pkg{' featured' if p['featured'] else ''}">{badge}
<h3>{esc(p['name'])}</h3><p>{esc(p['who'])}</p>
<div class="price">{esc(p['price'])}</div><div class="meta">{esc(p['when'])}</div>
<ul class="ticks">{items}</ul>
<div class="bottom"><a class="btn {'btn-primary' if p['featured'] else 'btn-ghost'}" style="width:100%" href="/#book" data-track="book_call_pkg">Get a quote</a></div></div>''')
    return "\n".join(out)

def case_cards(cases):
    return "\n".join(f'''<a class="card case" href="/case-studies/{c['slug']}">
<img src="/assets/{c['img']}" alt="{esc(c['img_alt'])}" width="800" height="450" loading="lazy">
<div class="body"><span class="tag">{esc(c['tag'])}</span><h3>{esc(c['card_title'])}</h3>
<p><strong style="color:var(--text)">Problem:</strong> {esc(c['problem'])}</p>
<div class="metric"><b>{esc(c['metric'][0])}</b><span>{esc(c['metric'][1])}</span></div>
<span class="link-arrow">Read the case study</span></div></a>''' for c in cases)

def wf_cards(wfs):
    return "\n".join(f'''<a class="card" href="/workflows/{w['slug']}" data-cat="{esc(w['category'])}">
<span class="tag warm">{esc(w['category'])}</span><h3>{esc(w['card_title'])}</h3><p>{esc(w['summary'])}</p>
<div class="wf-nodes">{"".join(f"<span>{esc(n)}</span>" for n in w["tools"][:4])}</div><div class="bottom"><span class="link-arrow">See the workflow</span></div></a>''' for w in wfs)

def service_cards():
    return "\n".join(f'''<a class="card" href="/services/{s['slug']}"><div class="icon-box">{icon(s['icon'])}</div>
<span class="tag">{esc(s['tag'])}</span><h3>{esc(s['name'])}</h3><p>{esc(s['short'])}</p>
<ul class="ticks">{''.join(f'<li>{esc(t)}</li>' for t in s['ticks'])}</ul><div class="bottom"><span class="link-arrow">Explore</span></div></a>''' for s in SERVICES)

SCENES = [
 dict(stamp="Monday · 9:40 am", h="A hot lead filled your form at 9:40. You replied at 3.",
      b="By then they'd booked a call with whoever answered first. Buyers go with the business that replies while they're still interested.",
      fix="AI automation", href="/services/ai-automation",
      mini='''<div class="mini m-mail"><div class="mrow"><span class="av">PS</span><div><b>Priya S. · New enquiry</b><small>Need a quote for our clinic website…</small></div><time>9:40</time></div>
<div class="mrow you"><span class="av y">You</span><div><b>Re: New enquiry</b><small>Hi Priya, thanks for reaching out…</small></div><time>15:02</time></div>
<span class="late">5h 22m later</span></div>'''),
 dict(stamp="Friday · 6:30 pm", h="Your business runs on a spreadsheet only one person understands.",
      b="Orders, payments and client updates live in a sheet with 14 tabs. When that person is on leave, everything slows down.",
      fix="Custom software", href="/services/custom-software",
      mini='''<div class="mini m-sheet"><div class="cells">''' + "".join(f'<i class="{c}"></i>' for c in "f f f h . f f . h f . f f f . h f . f f".split()) + '''</div>
<div class="stabs"><span class="on">Orders_FINAL_v3</span><span>Payments (old)</span><span>+12</span></div></div>'''),
 dict(stamp="Sunday · 11 pm", h="The SaaS idea has been \u201calmost ready to build\u201d for eight months.",
      b="The quotes said six months and a number that scared you. Meanwhile, someone else is launching something similar.",
      fix="SaaS & MVP development", href="/services/mvp-development",
      mini='''<div class="mini m-note"><b>SaaS idea</b><span class="ln w90"></span><span class="ln w70"></span><span class="ln w80"></span><span class="ln w40"></span><small>Last edited 8 months ago</small></div>'''),
 dict(stamp="Every day · Google", h="People search for exactly what you do, and find your competitor.",
      b="Your site is slow on phones, doesn't show up for your services, and its only call to action is \u201cContact us\u201d.",
      fix="Website development", href="/services/website-development",
      mini='''<div class="mini m-search"><div class="sbar">web design agency near me</div>
<div class="res"><b>competitor.com</b><span class="ln w80"></span></div><div class="res"><b>another-agency.in</b><span class="ln w70"></span></div>
<div class="res you"><b>yoursite.com</b><small>Page 3</small></div></div>'''),
 dict(stamp="Wednesday · Day 3", h="\u201cSend me the proposal.\u201d Nobody followed up.",
      b="Follow-ups live in someone's head. The deals that slip away quietly are the ones that were almost closed.",
      fix="AI automation", href="/services/ai-automation",
      mini='''<div class="mini m-time"><div class="tl ok"><span></span><b>Day 0</b><small>Great call ✓</small></div><div class="tl ok"><span></span><b>Day 1</b><small>"Will send the proposal"</small></div>
<div class="tl miss"><span></span><b>Day 3</b><small>No follow-up</small></div><div class="tl miss"><span></span><b>Day 7</b><small>Lead went quiet</small></div></div>'''),
 dict(stamp="Thursday · 4 pm", h="\u201cAny update on my project?\u201d Your team answers it 30 times a week.",
      b="Status questions, document requests and invoice reminders eat hours. A client portal or AI agent answers them before anyone asks.",
      fix="Client portal or AI agent", href="/services/custom-software",
      mini='''<div class="mini m-chat"><div class="bub">Any update on my project?<time>Mon</time></div><div class="bub">Hi, any update?<time>Wed</time></div><div class="bub">Just checking on the status 🙏<time>Fri</time></div><span class="count">×30 this week</span></div>'''),
]

def scenes():
    return "\n".join(f'''<article class="scene"><div class="scene-vis" aria-hidden="true">{x["mini"]}</div>
<div class="scene-body"><span class="stamp">{esc(x["stamp"])}</span><h3>{esc(x["h"])}</h3><p>{esc(x["b"])}</p>
<a class="fix" href="{x["href"]}">Fixed with <b>{esc(x["fix"])}</b><span aria-hidden="true">→</span></a></div></article>''' for x in SCENES)

def booking():
    return f'''<section class="sec booking" id="book"><div class="wrap book-grid">
<div class="book-side">
<span class="eyebrow">Let's talk</span>
<h2 class="h2" style="font-size:clamp(32px,4.2vw,50px);font-weight:800">Got an idea <span class="grad">worth building?</span></h2>
<p class="lead">Pick a time for a free 15-minute call, or send a short brief and get a written plan within 24 hours.</p>
<div class="host"><img src="/assets/komal-siddharth.png" alt="Komal Siddharth" width="52" height="52" loading="lazy"><div><b>You'll talk to Komal Siddharth</b><span>Founder of Celestl, not a sales team</span></div></div>
<ul class="expect">
<li>{icon("check")}<span>We talk through what you want to build, automate or fix</span></li>
<li>{icon("check")}<span>An honest view, even if the answer is "you don't need this"</span></li>
<li>{icon("check")}<span>Written scope and a fixed quote within 48 hours</span></li>
<li>{icon("check")}<span>NDA available before you share details</span></li>
</ul>
<p class="dim" style="font-size:14.5px">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
<div class="book-panel">
<div class="tabs" role="tablist">
<button role="tab" id="tab-call" aria-selected="true" aria-controls="panel-call">{icon("calendar")}Book a call</button>
<button role="tab" id="tab-brief" aria-selected="false" aria-controls="panel-brief">{icon("edit")}Send a brief</button>
</div>
<div id="panel-call" role="tabpanel" aria-labelledby="tab-call" class="cal-box">
<div class="cal-fallback" id="cal-fallback">{icon("calendar")}<span>Loading the calendar…</span><a class="btn btn-primary btn-sm" href="{CAL}" target="_blank" rel="noopener" data-track="book_call_fallback">Open booking page</a></div>
<div id="cal-inline" data-cal-link="komal-siddharth-ott6vg/15min"></div>
</div>
<div id="panel-brief" role="tabpanel" aria-labelledby="tab-brief" hidden>
<span id="brief" style="position:relative;top:-120px"></span>
<form class="form" id="contact-form" novalidate>
<div class="field"><label for="cf-name">Name</label><input id="cf-name" name="name" required type="text" autocomplete="name" placeholder="Your name"></div>
<div class="field"><label for="cf-email">Work email</label><input id="cf-email" name="email" required type="email" autocomplete="email" placeholder="you@company.com"></div>
<div class="field full"><label for="cf-company">Company or website</label><input id="cf-company" name="company" type="text" placeholder="company.com"></div>
<div class="field full"><label for="cf-project">What do you want to build or automate?</label><textarea id="cf-project" name="project" required rows="5" placeholder="A few lines about the idea, process or problem"></textarea></div>
<div class="field"><label for="cf-budget">Budget</label><select id="cf-budget" name="budget"><option value="">Select</option><option>Under ₹50k / $600</option><option>₹50k–2L / $600–2.5k</option><option>₹2L–5L / $2.5k–6k</option><option>₹5L+ / $6k+</option><option>Not sure yet</option></select></div>
<div class="field"><label for="cf-timeline">Timeline</label><select id="cf-timeline" name="timeline"><option value="">Select</option><option>ASAP</option><option>This month</option><option>1–3 months</option><option>Just exploring</option></select></div>
<input type="text" name="botcheck" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">
<div class="full"><button class="btn btn-primary" type="submit" style="width:100%;height:52px">Send project details</button></div>
<p class="form-status full" id="form-status" role="status"></p>
</form></div>
</div>
</div></section>'''

def build():
    body = f'''
<section class="hero"><div class="wrap hero-c">
<span class="eyebrow">AI automation · Custom software · SaaS MVPs · Websites</span>
<h1>You bring the opportunity, <span class="grad">we build the technology.</span></h1>
<p class="lead">We turn ideas and business problems into production-ready software, AI automations and websites. Founder-led, fixed price, and you own everything we build.</p>
<div class="hero-ctas"><a class="btn btn-primary" href="#book" data-track="hero_book">Book a 15-min call</a><a class="btn btn-ghost" href="/case-studies">See our work</a></div>
<form class="ask" id="ask-form" aria-label="Describe what you want to build">
{icon("sparkle")}<input id="ask-input" type="text" aria-label="What do you want to build or automate?" placeholder="What do you want to build or automate?">
<button class="btn btn-primary btn-sm" type="submit" data-track="hero_plan">Get a free plan</button>
</form>
<div class="chips" aria-label="Examples">
<button type="button" class="chip" data-fill="Automate our lead handling: score new leads, add them to our CRM and alert sales on WhatsApp">Automate lead follow-ups</button>
<button type="button" class="chip" data-fill="Build an MVP for my SaaS idea with sign-up, payments and an AI feature">Build my SaaS MVP</button>
<button type="button" class="chip" data-fill="A custom internal tool or client portal to replace the spreadsheets we run on">Replace our spreadsheets</button>
<button type="button" class="chip" data-fill="A fast, SEO-ready website for my business that brings in enquiries">New business website</button>
</div>
<div class="hero-tools"><small>Built with the tools behind modern AI products</small><div class="tools">
<span class="tool">OpenAI</span><span class="tool">Claude</span><span class="tool">Python</span><span class="tool">FastAPI</span><span class="tool">React</span><span class="tool">Next.js</span><span class="tool">n8n</span><span class="tool">PostgreSQL</span></div></div>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><span class="eyebrow">Sound familiar?</span><h2 class="h2">The quiet problems that cost you clients.</h2>
<p class="lead">Six moments we hear about on almost every discovery call, and what fixes each one.</p></div>
<div class="scenes">{scenes()}</div>
<div class="scenes-cta"><p class="muted">We've solved these for real businesses.</p><a class="btn btn-primary" href="/case-studies">See real projects we've built</a><a class="btn btn-ghost" href="#services">What we build</a></div>
</div></section>

<section class="sec sec-alt" id="services"><div class="wrap">
<div class="head-row"><div class="sec-head"><span class="eyebrow">What we build</span><h2 class="h2">Four things, done properly.</h2>
<p class="lead">One founder accountable for every project, from first call to final deploy.</p></div>
<a class="btn btn-ghost" href="/services">All services</a></div>
<div class="grid g4">{service_cards()}</div>
<p class="muted" style="margin-top:26px;font-size:15px">Agency or consultant? We also work as your <a href="/white-label">white-label development team</a>, under your brand and NDA.</p>
</div></section>

<section class="sec sec-alt" id="process"><div class="wrap">
<div class="head-row"><div class="sec-head"><span class="eyebrow">How it works</span><h2 class="h2">From first call to live, without surprises.</h2></div>
<a class="btn btn-ghost" href="/pricing">Pricing &amp; packages</a></div>
<div class="process">
<div class="pstep"><span class="when">Day 0</span><h3>15-minute call</h3><p>Tell us what you want to build, automate or fix.</p></div>
<div class="pstep"><span class="when">Within 48 hours</span><h3>Scope &amp; fixed quote</h3><p>A written plan, timeline and one fixed price. No hourly billing.</p></div>
<div class="pstep"><span class="when">Days to weeks</span><h3>Build with demos</h3><p>Regular demos and a live preview link, so you always see progress.</p></div>
<div class="pstep"><span class="when">Launch</span><h3>Handover &amp; support</h3><p>Live on your accounts, with documentation and a fix period after launch.</p></div>
</div></div></section>

<section class="sec" id="faq"><div class="wrap narrow">
<div class="sec-head"><span class="eyebrow">FAQ</span><h2 class="h2">Questions before you start.</h2></div>
{faq_html(HOME_FAQS, open_first=True)}
<p class="muted" style="margin-top:22px;font-size:15px">More answers on the <a href="/pricing">pricing page</a>.</p>
</div></section>

{booking()}
'''
    from data import FAQS
    schemas = [ORG, PERSON,
               {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "Celestl", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
               {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Celestl", "url": SITE + "/", "image": SITE + "/assets/og-image.png",
                "logo": SITE + "/assets/icon-512.png", "email": EMAIL, "priceRange": "$$", "areaServed": "Worldwide",
                "address": {"@type": "PostalAddress", "addressCountry": "IN"},
                "serviceType": ["AI automation", "AI agent development", "SaaS MVP development", "Custom software development", "Website development", "White-label development"]},
               faq_schema(HOME_FAQS)]
    page("/", "Celestl | AI Automation, Custom Software, SaaS MVP & Website Development",
         "Celestl is a founder-led studio building AI automations and agents, custom software, SaaS MVPs and fast SEO-ready websites. Fixed quote, fast delivery, you own the code.",
         body, schemas, priority="1.0", active="/")
