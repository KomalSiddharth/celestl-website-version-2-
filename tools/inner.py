from layout import *
from data import SERVICES, PACKAGES, RETAINER
from cases import CASES
from workflows import WORKFLOWS
from blog import POSTS
from services import SERVICE_PAGES
from home import case_cards, wf_cards, packages_html
from icons import icon
from widgets import flow_card, feed
from data import FAQS
from legal import build_legal
import datetime

def nice_date(d): return datetime.date.fromisoformat(d).strftime("%b %d, %Y")
CASE = {c["slug"]: c for c in CASES}
WF = {w["slug"]: w for w in WORKFLOWS}

def hero(crumbs, eyebrow, h1, lead, extra=""):
    return f'''<section class="page-hero"><div class="wrap">{crumbs_html(crumbs)}<span class="eyebrow">{esc(eyebrow)}</span>
<h1 style="margin-top:14px">{h1}</h1><p class="lead">{lead}</p>{extra}</div></section>'''

def services():
    cr = [("Home", "/"), ("Services", "/services")]
    cards = "\n".join(f'''<a class="card" href="/services/{s['slug']}"><div class="icon-box">{icon(s['icon'])}</div><h3>{esc(s['name'])}</h3><p>{esc(s['short'])}</p>
<ul class="ticks">{''.join(f'<li>{esc(t)}</li>' for t in s['ticks'])}</ul><div class="bottom"><span class="link-arrow">Explore</span></div></a>''' for s in SERVICES)
    body = hero(cr, "Services", "What we build, end to end.", "AI automation and agents, SaaS MVPs, custom software and websites, built by one accountable founder with a fixed quote.") + \
        f'''<section class="sec"><div class="wrap"><div class="grid g2">{cards}</div>
<div class="grid g2" style="margin-top:22px"><a class="card" href="/services/ai-agents"><span class="tag">Also</span><h3>AI agents &amp; chatbots</h3><p>Support agents, WhatsApp bots and internal copilots trained on your own docs.</p><span class="link-arrow">Explore</span></a>
<a class="card" href="/white-label"><span class="tag warm">For agencies</span><h3>White-label development</h3><p>Your behind-the-scenes build team for automation, software and websites, under your brand.</p><span class="link-arrow">Partner with us</span></a></div>
{cta_band()}</div></section>'''
    page("/services", "Services: AI Automation, Custom Software, MVP & Website Development | Celestl",
         "Explore Celestl's services: AI automation and agents, SaaS MVP development, custom software, website development and white-label development for agencies.",
         body, [crumbs_schema(cr)], active="/services", priority="0.9")
    for s in SERVICE_PAGES:
        cr2 = cr + [(s["name"], f"/services/{s['slug']}")]
        who = "".join(f"<li>{esc(w)}</li>" for w in s["who"])
        probs = "".join(f"<div>{icon('alert')}<span>{esc(p)}</span></div>" for p in s["problems"])
        uses = "".join(f'<div class="card"><div class="icon-box">{icon(i)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in s["uses"])
        proc = "".join(f'<div class="pstep"><span class="when">Step {k+1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for k, (t, d) in enumerate(s["process"]))
        cost = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in s["cost"])
        rel = []
        if s["related_case"]: rel.append(case_cards([CASE[s["related_case"]]]))
        if s["related_wf"]: rel.append(wf_cards([WF[s["related_wf"]]]))
        rel_html = f'''<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">Proof</span><h2 class="h2">See it in action.</h2></div>
<div class="grid g2" style="align-items:start">{"".join(rel)}</div></div></section>''' if rel else ""
        widget = f'''<section class="sec sec-alt"><div class="wrap split"><div class="sec-head" style="margin:0"><span class="eyebrow">What it looks like</span><h2 class="h2">Work that gets done without anyone touching it.</h2>
<p class="lead">A lead comes in, gets scored, lands in the CRM and the right person is alerted, in seconds. Anything unclear goes to a human.</p><a class="link-arrow" href="/workflows">Browse the workflow library</a></div>{flow_card()}</div></section>''' if s.get("widget") else ""
        others = "".join(f'<a class="card" href="/services/{o["slug"]}"><div class="icon-box">{icon(o["icon"])}</div><h3>{esc(o["name"])}</h3><span class="link-arrow">Explore</span></a>' for o in SERVICE_PAGES if o["slug"] != s["slug"])
        body = hero(cr2, s["name"], esc(s["h1"]), esc(s["lead"]),
                    f'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="/#book" data-track="book_call_service">Book a 15-minute call</a><a class="btn btn-ghost" href="/pricing">See pricing</a></div>') + f'''
<section class="sec"><div class="wrap split" style="align-items:start">
<div class="sec-head" style="margin:0"><span class="eyebrow">Who it's for</span><h2 class="h2" style="font-size:clamp(26px,3vw,36px)">Built for teams like yours.</h2><ul class="ticks" style="font-size:16px">{who}</ul></div>
<div><span class="eyebrow">Sound familiar?</span><div class="problem-list" style="margin-top:18px">{probs}</div></div>
</div></section>
{widget}
<section class="sec{"" if widget else " sec-alt"}"><div class="wrap"><div class="sec-head"><span class="eyebrow">What we build</span><h2 class="h2">Common projects.</h2></div>
<div class="grid g3">{uses}</div></div></section>
{rel_html}
<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><span class="eyebrow">How a project runs</span><h2 class="h2">Clear steps, no surprises.</h2></div><div class="process">{proc}</div></div></section>
<section class="sec"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">What affects the price</span><h2 class="h2" style="font-size:clamp(26px,3vw,36px);margin:14px 0 20px">One fixed quote, based on scope.</h2>
<table class="cost-table">{cost}</table>
<p class="dim" style="margin-top:18px;font-size:14.5px"><b style="color:var(--text)">Tech we use:</b> {esc(s["tech"])}</p></div>
<div><span class="eyebrow">FAQ</span><div style="margin-top:20px">{faq_html(s["faqs"])}</div></div>
</div><div class="wrap">{cta_band()}</div></section>
<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><h2 class="h2" style="font-size:28px">Other services</h2></div><div class="grid g4">{others}</div></div></section>'''
        svc = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
               "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide", "url": url(f"/services/{s['slug']}"), "description": s["desc"]}
        page(f"/services/{s['slug']}", s["seo_title"], s["desc"], body, [crumbs_schema(cr2), svc, faq_schema(s["faqs"])], active="/services", priority="0.9")

def case_studies():
    cr = [("Home", "/"), ("Case studies", "/case-studies")]
    body = hero(cr, "Case studies", "Real projects, explained.", "The problem, what we built and what changed, for automation, AI agent and software projects.") + \
        f'<section class="sec"><div class="wrap"><div class="grid g2">{case_cards(CASES)}</div>{cta_band()}</div></section>'
    page("/case-studies", "Case Studies: AI Automation, AI Agents & Software Projects | Celestl",
         "Celestl case studies: AI lead routing and CRM automation for a service business, and an AI support agent trained on product docs.", body, [crumbs_schema(cr)], active="/case-studies", priority="0.8")
    for c in CASES:
        cr2 = cr + [(c["card_title"], f"/case-studies/{c['slug']}")]
        facts = "".join(f"<div><span>{esc(k)}</span><b>{esc(v)}</b></div>" for k, v in c["facts"] if v)
        cols = len([1 for k, v in c["facts"] if v])
        approach = "".join(f"<li><strong>{esc(a)}</strong> {esc(b)}</li>" for a, b in c["approach"])
        built = "".join(f"<li>{esc(b)}</li>" for b in c["built_list"])
        results = "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in c["results"])
        quote = f'<blockquote>"{esc(c["quote"][0])}"<br><small class="dim" style="font-family:var(--fb);font-size:14px">{esc(c["quote"][1])}</small></blockquote>' if c["quote"] else ""
        links = []
        if c["related_workflow"]: links.append(f'<a class="link-arrow" href="{c["related_workflow"]}">See the workflow breakdown</a>')
        links.append(f'<a class="link-arrow" href="{c["service"]}">Explore the service</a>')
        more = case_cards([x for x in CASES if x["slug"] != c["slug"]])
        body = hero(cr2, c["tag"], esc(c["title"]), esc(c["intro"])) + f'''
<section class="sec" style="padding-top:0"><div class="wrap narrow">
<div class="facts" style="grid-template-columns:repeat({cols},1fr)">{facts}</div>
<img src="/assets/{c['img']}" alt="{esc(c['img_alt'])}" width="1200" height="750" style="border-radius:16px;border:1px solid var(--line2);width:100%">
<div class="prose" style="margin-top:12px">
<h2>The challenge</h2>{"".join(f"<p>{esc(p)}</p>" for p in c["challenge"])}
<h2>Our approach</h2><ol>{approach}</ol>
<h2>What we built</h2><ul>{built}</ul>
<h2>Results</h2></div>
<div class="results" style="margin-top:20px">{results}</div>
<div class="prose" style="margin-top:20px"><p>{esc(c["results_note"])}</p>{quote}
<h2>Is this right for your business?</h2><p>{esc(c["fit"])}</p></div>
<div style="display:flex;gap:24px;flex-wrap:wrap;margin-top:24px">{"".join(links)}</div>
<h2 class="h2" style="font-size:28px;margin:56px 0 16px">Common questions</h2>{faq_html(c["faqs"])}
{cta_band()}
</div></section>
<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><h2 class="h2" style="font-size:30px">More case studies</h2></div><div class="grid g2">{more}</div></div></section>'''
        art = {"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["desc"],
               "image": SITE + "/assets/" + c["img"], "author": {"@id": SITE + "/#komal", "@type": "Person", "name": "Komal Siddharth"},
               "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": url(f"/case-studies/{c['slug']}")}
        page(f"/case-studies/{c['slug']}", c["seo_title"], c["desc"], body, [crumbs_schema(cr2), art, faq_schema(c["faqs"])], active="/case-studies", og_type="article")

def workflows():
    cr = [("Home", "/"), ("Workflows", "/workflows")]
    cats = sorted({w["category"] for w in WORKFLOWS})
    filt = '<div class="filters" id="wf-filters"><button class="active" data-f="all">All</button>' + "".join(f'<button data-f="{esc(c)}">{esc(c)}</button>' for c in cats) + "</div>"
    body = hero(cr, "Workflow library", 'Automations we\'ve built, <span class="grad">step by step.</span>',
                "Real n8n and AI workflows with the nodes, prompts, setup steps, edge cases and running cost. Use them yourself, or let us set them up for you.",
                f'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="/#book">Get one built for you</a><a class="btn btn-ghost" href="{LINKEDIN}">New workflows on LinkedIn</a></div>') + f'''
<section class="sec sec-alt"><div class="wrap split"><div class="sec-head" style="margin:0"><span class="eyebrow">While you sleep</span><h2 class="h2">Work that gets done without anyone touching it.</h2>
<p class="lead">This is what a day looks like once workflows are live: leads answered, data synced, reports sent, and anything unclear passed to a human.</p><p class="dim" style="font-size:13px">Example activity, for illustration.</p></div>{feed()}</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">The library</span><h2 class="h2">Pick a workflow.</h2></div>{filt}<div class="grid g3" id="wf-grid">{wf_cards(WORKFLOWS)}</div>
<div class="callout" style="margin-top:32px"><b>New workflows every week.</b> I build and break down a new automation regularly. Follow on <a href="{LINKEDIN}">LinkedIn</a> or <a href="{SUBSTACK}">subscribe on Substack</a> to get them first.</div>
{cta_band("Want a workflow like this, set up for you?", "Tell us the process. Fixed quote, usually live in 5–10 days.")}</div></section>'''
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Celestl workflow library", "url": url("/workflows"),
            "hasPart": [{"@type": "TechArticle", "headline": w["title"], "url": url(f"/workflows/{w['slug']}")} for w in WORKFLOWS]}
    page("/workflows", "n8n & AI Workflow Library: Real Automations, Step by Step | Celestl",
         "Real n8n and AI automation workflows broken down step by step: lead routing, CRM sync, support agents and reporting, with nodes, prompts, setup and costs.",
         body, [crumbs_schema(cr), coll], active="/workflows", priority="0.9")
    for w in WORKFLOWS:
        cr2 = cr + [(w["card_title"].split(":")[0], f"/workflows/{w['slug']}")]
        tools = "".join(f"<span>{esc(t)}</span>" for t in w["tools"])
        video = ""
        if w["loom"]:
            video = f'<div class="demo-embed" data-video-url="{esc(w["loom"])}" style="position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden;border:1px solid var(--line2);background:#000;margin-bottom:28px"></div>'
        dl = f'<a class="btn btn-ghost" style="width:100%" href="{esc(w["json_download"])}" data-track="wf_download">Download workflow JSON</a>' if w["json_download"] else ""
        side = f'''<aside class="sticky">
<div class="card" style="gap:14px"><span class="tag">At a glance</span>
<div><span class="dim" style="font-size:13px">Tools</span><div class="wf-nodes" style="margin-top:6px">{tools}</div></div>
<div><span class="dim" style="font-size:13px">Saves</span><br><b style="font-size:15px">{esc(w["time_saved"])}</b></div>
<div><span class="dim" style="font-size:13px">Cost to run</span><br><b style="font-size:15px">{esc(w["run_cost"])}</b></div>
<div><span class="dim" style="font-size:13px">Difficulty · Setup</span><br><b style="font-size:15px">{esc(w["difficulty"])} · {esc(w["setup_time"])}</b></div>
{dl}<a class="btn btn-primary" style="width:100%" href="{CAL}" data-track="wf_setup">Set this up for me</a></div>
{f'<a class="card" href="{w["case_study"]}"><span class="tag">Case study</span><b>See it running for a real client</b><span class="link-arrow">Read</span></a>' if w["case_study"] else ""}
</aside>'''
        body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(cr2)}<span class="tag warm">{esc(w["category"])} · Updated {nice_date(w["date"])}</span>
<h1 style="margin-top:14px">{esc(w["title"])}</h1><p class="lead">{esc(w["summary"])}</p>
<div class="byline"><img src="/assets/komal-siddharth.png" alt="" width="42" height="42"><div><b>Komal Siddharth</b>Built and tested by the founder of Celestl</div></div></div></section>
<section class="sec" style="padding-top:56px"><div class="wrap two-col"><article>{video}<div class="prose">{w["body"]}</div>
<h2 class="h2" style="font-size:28px;margin:56px 0 16px">FAQ</h2>{faq_html(w["faqs"])}
{cta_band("Want this workflow running in your business?", "We set it up on your tools, test it on your data and hand it over. Fixed quote.")}</article>{side}</div></section>'''
        art = {"@context": "https://schema.org", "@type": "TechArticle", "headline": w["title"], "description": w["desc"],
               "datePublished": w["date"], "dateModified": w["date"], "author": {"@type": "Person", "@id": SITE + "/#komal", "name": "Komal Siddharth"},
               "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/assets/og-image.png", "mainEntityOfPage": url(f"/workflows/{w['slug']}"), "proficiencyLevel": w["difficulty"]}
        page(f"/workflows/{w['slug']}", w["seo_title"], w["desc"], body, [crumbs_schema(cr2), art, faq_schema(w["faqs"])], active="/workflows", og_type="article", priority="0.8")

def blog():
    # Empty until real SEO articles are ready. Add posts in tools/blog.py and restore the listing.
    cr = [("Home", "/"), ("Blog", "/blog")]
    body = hero(cr, "Blog", 'Notes from <span class="grad">the build.</span>', "Practical guides on AI automation, custom software, MVPs and websites are on the way.") + f'''
<section class="sec"><div class="wrap narrow" style="text-align:center">
<div class="card" style="align-items:center;padding:48px 32px"><div class="icon-box">{icon("edit")}</div><h3>First articles coming soon</h3>
<p>Meanwhile, browse real automations in the <a href="/workflows">workflow library</a>, or read founder notes on Substack.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:8px"><a class="btn btn-primary" href="/workflows">Workflow library</a><a class="btn btn-ghost" href="{SUBSTACK}">Founder notes on Substack</a></div></div>
</div></section>'''
    page("/blog", "Blog | Celestl", "Guides on AI automation, custom software, SaaS MVPs and websites from Celestl.", body, [crumbs_schema(cr)], active="/blog", noindex=True, sitemap=False)

def pricing():
    cr = [("Home", "/"), ("Pricing", "/pricing")]
    faqs = [("Why don't you show exact prices?", "Every business connects different tools and has different volumes, so a fixed quote after a 15-minute call is fairer than a generic price list. You'll know the full price before any work starts."),
            ("How do payments work?", "Typically 50% to start and 50% at launch for smaller builds, and milestone-based payments for larger projects. We accept bank transfer, UPI and international payments."),
            ("What affects the price?", "Scope: the number of screens, features or workflow steps, the systems we connect, how much AI is involved, and design depth. Each service page lists its main cost drivers."),
            ("Are there ongoing costs?", "Only the tools and hosting you run on, which you pay directly with no markup. Ongoing support from us is optional, on a monthly retainer.")] + [FAQS[i] for i in (2, 3, 4)]
    body = hero(cr, "Pricing", "Simple, fixed-price projects.", "No hourly billing and no surprises. Pick a starting point and get one fixed price after a 15-minute call.") + f'''
<section class="sec"><div class="wrap"><div class="grid g4">{packages_html()}</div>
<div class="grid g2" style="margin-top:28px"><div class="callout"><b>Ongoing support &amp; retainer.</b> {esc(RETAINER)}</div><div class="callout"><b>Agencies.</b> White-label projects are quoted per project or as monthly capacity. <a href="/white-label">See the partnership</a></div></div>
</div></section>
<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><span class="eyebrow">How it works</span><h2 class="h2">From first call to live.</h2></div>
<div class="process">
<div class="pstep"><span class="when">Day 0</span><h3>15-minute call</h3><p>We talk through what you want to build or fix, and whether we're the right fit.</p></div>
<div class="pstep"><span class="when">Within 48 hours</span><h3>Scope &amp; fixed quote</h3><p>A written scope, timeline, payment milestones and one fixed price.</p></div>
<div class="pstep"><span class="when">Build</span><h3>Demos as we go</h3><p>Regular demos on a live preview link. Changes inside scope are included.</p></div>
<div class="pstep"><span class="when">Launch</span><h3>Handover &amp; support</h3><p>Deployed on your accounts with docs, a walkthrough and a fix period.</p></div>
</div></div></section>
<section class="sec"><div class="wrap"><div class="narrow" style="margin:0 auto"><h2 class="h2" style="font-size:30px;margin-bottom:16px">Pricing questions</h2>{faq_html(faqs)}{cta_band("Get your fixed quote", "Tell us what you need on a 15-minute call. Quote within 48 hours.", "Book a call")}</div>
</div></section>'''
    page("/pricing", "Pricing: Fixed-Price Automation, Software, MVPs & Websites | Celestl",
         "Fixed-price AI automation, SaaS MVP, custom software and website projects. No hourly billing: get one clear quote after a 15-minute call.",
         body, [crumbs_schema(cr), faq_schema(faqs)], active="/pricing", priority="0.8")

def about():
    cr = [("Home", "/"), ("About", "/about")]
    body = hero(cr, "About", "One founder. Every build. Full accountability.", "Celestl is an independent AI and software studio founded by Komal Siddharth, helping founders and teams turn ideas and manual processes into working technology: automations, custom software, SaaS products and websites.") + f'''
<section class="sec"><div class="wrap founder">
<img src="/assets/komal-siddharth.png" alt="Komal Siddharth, founder of Celestl" width="280" height="280">
<div class="prose"><h2 style="margin-top:0">Hi, I'm Komal.</h2>
<p>I started Celestl to be the technical partner I wish more founders had: someone who understands the business problem, builds the solution end to end and stays accountable for it.</p>
<p>When you work with Celestl, you work with me directly, from the first call to the final deploy. No account managers, no hand-offs to a junior team, and no surprise invoices.</p>
<p>I build in public. Every week I share real automations and AI builds on <a href="{LINKEDIN}">LinkedIn</a> and in the <a href="/workflows">workflow library</a>, and I write honest notes on building a company on <a href="{SUBSTACK}">Substack</a>.</p>
<h2>What Celestl builds</h2><ul><li><a href="/services/ai-automation">AI automation &amp; agents</a> that take repetitive work off your team.</li><li><a href="/services/mvp-development">SaaS MVPs</a> for founders who want to launch in weeks, not months.</li><li><a href="/services/custom-software">Custom software</a>: internal tools, portals and integrations.</li><li><a href="/services/website-development">Websites</a> that load fast, rank and bring in enquiries.</li></ul>
<h2>Why founder-led?</h2><p>Agencies often sell with a senior person and deliver with a junior team. At Celestl, the person who scopes your project is the person who builds it, so nothing gets lost between the call and the code.</p>
<h2>How I work</h2><ul><li><strong>Fixed scope, fixed price.</strong> You know the cost before work starts.</li><li><strong>Simple before clever.</strong> I use AI only where it adds real value.</li><li><strong>You own everything.</strong> Code, workflows and accounts are yours.</li><li><strong>Built to be handed over.</strong> Every build comes with documentation and a walkthrough.</li><li><strong>Honest advice.</strong> If you don't need custom software or AI, I'll tell you.</li></ul>
<div class="socials" style="margin-top:28px"><a class="btn btn-ghost btn-sm" href="{LINKEDIN}" rel="me">LinkedIn</a><a class="btn btn-ghost btn-sm" href="{X}" rel="me">X</a><a class="btn btn-ghost btn-sm" href="{SUBSTACK}">Substack</a></div>
</div></div><div class="wrap">{cta_band("Let's talk about your project", "15 minutes, no pitch. Just an honest view on what's worth building.")}</div></section>'''
    page("/about", "About Celestl & Founder Komal Siddharth | Founder-Led Software Studio",
         "Celestl is a founder-led studio by Komal Siddharth building AI automations, custom software, SaaS MVPs and websites. Work directly with the founder, fixed price, you own everything.",
         body, [crumbs_schema(cr), PERSON, ORG], active="/about", priority="0.7")

def legal():
    upd = "Last updated: 29 November 2026"
    priv = f'''<h2>Who we are</h2><p>Celestl ("we", "us") is an AI automation and software studio based in India, run by Komal Siddharth. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What we collect</h2><ul><li><strong>Information you give us:</strong> name, email, company, budget, timeline and project details when you fill in a form, email us or book a call.</li>
<li><strong>Usage data:</strong> pages visited, device, browser, approximate location and referral source, collected through analytics tools such as Google Analytics and Microsoft Clarity, which use cookies.</li></ul>
<h2>How we use it</h2><ul><li>To reply to your enquiry and prepare proposals.</li><li>To deliver and support projects you hire us for.</li><li>To understand how the website is used and improve it.</li><li>To send occasional updates if you subscribe. You can unsubscribe at any time.</li></ul>
<p>We do not sell your personal data.</p>
<h2>Service providers</h2><p>We use trusted third parties to run this website and our business, including hosting (Vercel), analytics (Google Analytics, Microsoft Clarity), scheduling (Cal.com), form handling and email. They process data on our behalf under their own privacy terms.</p>
<h2>Client project data</h2><p>Data you share with us during a project is used only to deliver that project, kept confidential and covered by any NDA we sign. Client work is never shown publicly without permission.</p>
<h2>Cookies</h2><p>Analytics cookies help us understand traffic. You can block or delete cookies in your browser settings; the site will still work.</p>
<h2>Retention</h2><p>We keep enquiry data for as long as needed to respond and for reasonable business records, and project data for the duration of the engagement plus any period required by law.</p>
<h2>Your rights</h2><p>You can ask us to access, correct or delete your personal data, or withdraw consent, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. Depending on where you live, laws such as India's Digital Personal Data Protection Act, 2023 and the EU/UK GDPR may give you additional rights.</p>
<h2>Changes</h2><p>We may update this policy. The date at the top shows the latest version.</p>'''
    terms = f'''<h2>About these terms</h2><p>These terms apply to your use of celestl.in, operated by Celestl, India. Project work is governed by the proposal or agreement we sign with you, which takes priority over these terms.</p>
<h2>Use of the website</h2><p>You may use this website for lawful purposes. Content, including workflow breakdowns and articles, is provided for information and may be used for your own business. Please don't republish it as your own.</p>
<h2>Workflows and guides</h2><p>Workflows, prompts and guides are shared as-is, without warranty. Test them carefully before using them with real customer data, and review the terms of any third-party tools you connect.</p>
<h2>Projects</h2><p>Scope, price, timeline, payment terms, ownership and support for client projects are set out in each written proposal. Unless agreed otherwise, ownership of delivered code and workflows transfers to the client on full payment.</p>
<h2>Third-party services</h2><p>Our builds often rely on third-party platforms (for example OpenAI, n8n, HubSpot, Vercel or WhatsApp). Their availability, pricing and terms are outside our control.</p>
<h2>Limitation of liability</h2><p>To the extent permitted by law, Celestl is not liable for indirect or consequential losses arising from the use of this website or the information on it.</p>
<h2>Governing law</h2><p>These terms are governed by the laws of India.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>'''
    for path, t, h, content, d in [("/privacy", "Privacy Policy | Celestl", "Privacy Policy", priv, "How Celestl collects, uses and protects personal data from website visitors and clients."),
                                   ("/terms", "Terms of Use | Celestl", "Terms of Use", terms, "Terms for using the Celestl website, workflow library and guides.")]:
        cr = [("Home", "/"), (h, path)]
        body = hero(cr, "Legal", h, upd) + f'<section class="sec" style="padding-top:56px"><div class="wrap narrow"><div class="prose">{content}</div></div></section>'
        page(path, t, d, body, [crumbs_schema(cr)], priority="0.3")

def white_label():
    cr = [("Home", "/"), ("White-label", "/white-label")]
    faqs = [("Will my client know you built it?", "No, unless you want them to. We work under your brand and NDA, never contact your client directly without your permission, and never list your client's work publicly."),
            ("Do you talk to our clients?", "Only if you want us to. Some agencies bring us into calls as 'our tech lead'; others keep all communication through them. Both work."),
            ("How is white-label work priced?", "Fixed price per project, agreed before work starts, so you can add your margin with confidence. Regular partners can also book monthly development capacity."),
            ("Who owns the code?", "On full payment, ownership transfers to you or your client, whichever you choose. We keep nothing back."),
            ("How do we communicate?", "A shared Slack or WhatsApp group, a project board and regular demo videos you can forward to your client."),
            ("Can you help us scope and quote client projects?", "Yes. Send us the brief and we'll help you scope it and give you a fixed cost, usually within 48 hours, before you quote your client.")]
    who = [("megaphone", "Marketing & growth agencies", "Offer automation, AI agents, landing pages and websites to your clients without hiring developers."),
           ("palette", "Design & web agencies", "Hand off complex builds, web apps and integrations you don't want to do in-house."),
           ("briefcase", "Consultants & fractional CXOs", "Deliver the tech your recommendations need: CRMs, dashboards and automations."),
           ("code", "Software agencies at capacity", "Overflow capacity for automation, MVPs and AI features when your team is fully booked.")]
    what = ["AI automations and agents (n8n, OpenAI, custom)", "SaaS MVPs and web apps", "Custom software, dashboards and portals", "Business websites and landing pages", "Integrations, APIs and AI features"]
    how = [("Brief", "Send the client brief. We ask the right technical questions."),
           ("Fixed cost in 48 hrs", "You get our scope and cost, then add your margin and quote your client."),
           ("Build under your brand", "Demos, docs and videos are unbranded or carry your brand."),
           ("Handover", "We deliver to you or your client, with documentation and support.")]
    who_html = "".join(f'<div class="card"><div class="icon-box">{icon(i)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in who)
    how_html = "".join(f'<div class="pstep"><span class="when">Step {k+1}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for k, (t, d) in enumerate(how))
    body = hero(cr, "White-label for agencies", 'Your behind-the-scenes <span class="grad">development team.</span>',
                "Sell automation, AI agents, software and websites to your clients under your own brand. We build it, you own the relationship.",
                f'<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="/#book" data-track="book_call_whitelabel">Book a partner call</a><a class="btn btn-ghost" href="/#brief">Send a client brief</a></div>') + f'''
<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">Who it's for</span><h2 class="h2">Built for agencies and consultants.</h2></div>
<div class="grid g4">{who_html}</div></div></section>
<section class="sec sec-alt"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:56px">
<div class="sec-head" style="margin:0"><span class="eyebrow">What we deliver</span><h2 class="h2">Everything your clients ask for that you don't build in-house.</h2><ul class="ticks" style="font-size:16px">{"".join(f"<li>{esc(w)}</li>" for w in what)}</ul></div>
<div class="sec-head" style="margin:0"><span class="eyebrow">Our promise</span><h2 class="h2">Your client, your brand.</h2><ul class="ticks" style="font-size:16px"><li>NDA signed before you share anything</li><li>No direct client contact without your permission</li><li>Your work never shown in our portfolio</li><li>Fixed partner pricing, so your margin is protected</li><li>Unbranded demos, docs and videos</li></ul></div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">How it works</span><h2 class="h2">From client brief to handover.</h2></div><div class="process">{how_html}</div></div></section>
<section class="sec sec-alt"><div class="wrap narrow"><h2 class="h2" style="font-size:30px;margin-bottom:16px">Partner questions</h2>{faq_html(faqs)}
{cta_band("Have a client project right now?", "Send the brief and get a fixed cost within 48 hours.", "Book a partner call")}</div></section>'''
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "White-label development for agencies", "serviceType": "White-label software and automation development",
           "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide", "url": url("/white-label"), "audience": {"@type": "BusinessAudience", "audienceType": "Agencies and consultants"}}
    page("/white-label", "White-Label Development for Agencies: Automation, Software & Websites | Celestl",
         "Celestl is the white-label development partner for agencies and consultants: AI automation, SaaS MVPs, custom software and websites, under your brand and NDA, at fixed partner prices.",
         body, [crumbs_schema(cr), svc, faq_schema(faqs)], priority="0.8")

def notfound():
    body = f'''<section class="page-hero" style="min-height:60vh;display:flex;align-items:center"><div class="wrap" style="text-align:center">
<span class="eyebrow">404</span><h1 style="margin-top:14px">This page took a wrong turn.</h1>
<p class="lead" style="margin:18px auto 0">It may have moved. Try one of these instead.</p>
<div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="/">Home</a><a class="btn btn-ghost" href="/workflows">Workflows</a><a class="btn btn-ghost" href="/blog">Blog</a></div></div></section>'''
    page("/404", "Page not found | Celestl", "This page could not be found.", body, noindex=True, sitemap=False, file="404.html")

def build_all():
    services(); case_studies(); workflows(); blog(); pricing(); about(); white_label(); build_legal(); notfound()
