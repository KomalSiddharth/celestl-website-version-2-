"""/white-label: service page optimised for 'white label development partner India'."""
from layout import *
from icons import icon
from cases import CASES
from home import case_cards

def build_white_label():
    cr = [("Home", "/"), ("White-label for agencies", "/white-label")]
    outsource = [
        ("globe", "Websites & landing pages", "Business websites, campaign landing pages and redesigns, built fast and SEO-ready, ready for your client's review.", "/services/website-development"),
        ("rocket", "SaaS MVPs & web apps", "Sign-up, payments, dashboards and AI features for your clients' product ideas, on a codebase they own.", "/services/mvp-development"),
        ("blocks", "Custom CRMs & client portals", "Internal tools, admin panels and portals that replace your clients' spreadsheets.", "/services/custom-software"),
        ("zap", "AI automation & n8n workflows", "Lead routing, CRM sync, WhatsApp follow-ups and reporting, the automation your clients keep asking for.", "/services/ai-automation"),
        ("bot", "AI agents & chatbots", "Support agents, WhatsApp bots and assistants trained on your client's documents.", "/services/ai-agents"),
        ("plug", "Integrations & APIs", "Connect CRMs, payment gateways, forms and third-party tools so data flows without manual work.", "/services/custom-software"),
    ]
    who = [("megaphone", "Marketing & growth agencies", "Offer websites, automation and AI agents to existing clients without hiring developers."),
           ("palette", "Design & branding studios", "Hand over approved designs and get pixel-accurate builds, web apps and integrations back."),
           ("briefcase", "Consultants & fractional CXOs", "Deliver the CRMs, dashboards and automations your recommendations depend on."),
           ("code", "Software agencies at capacity", "Overflow help for automation, MVPs and AI features when your own team is fully booked.")]
    checklist = [
        ("Real project examples", "Ask to see shipped work and how problems were handled, not just a portfolio of screenshots.", "Case studies with the problem, build and outcome, plus a public workflow library."),
        ("NDA and confidentiality", "Your client list is your business. The partner should sign an NDA before seeing a brief.", "Mutual NDA before you share anything. Your client work never appears in our portfolio."),
        ("Source code ownership", "Code, repositories and accounts should transfer to you or your client on payment.", "Full ownership on final payment. Repos and hosting can sit in your or your client's accounts from day one."),
        ("Clear pricing", "You need a fixed cost to quote your client with confidence and protect your margin.", "Fixed scope and fixed price per project, agreed before work starts."),
        ("Communication and time zones", "Delays usually come from slow answers, not slow code.", "Shared Slack or WhatsApp channel, async updates, and working hours that overlap with the UK, Europe and the Middle East, plus early US hours."),
        ("Support after launch", "Clients come back with changes. Someone has to handle them.", "A fix period after every launch, then optional monthly support you can resell."),
    ]
    models = [
        ("Pilot project", "Testing a new partner", "One small, fixed-price project to check quality, communication and fit before committing to more."),
        ("Per project", "Agencies with irregular demand", "Fixed quote per project based on scope. You add your margin and quote your client."),
        ("Monthly capacity", "Agencies with recurring work", "A reserved number of build days every month on a simple retainer, used across your clients."),
    ]
    compare = [
        ("Upfront cost", "Recruitment, onboarding and salary from day one", "Pay only for scoped projects"),
        ("Time to start", "Weeks to months to hire", "Usually within days of a confirmed scope"),
        ("Skills covered", "Limited to the people you hire", "Websites, MVPs, custom software and AI automation"),
        ("Quiet months", "Salary continues with no billable work", "No cost when there's no project"),
        ("Busy months", "Team gets overloaded, deadlines slip", "Extra capacity without new hires"),
        ("Management", "You manage people, tools and reviews", "You manage one partner and one channel"),
    ]
    steps = [("Share the brief", "Send the client brief, designs or a voice note. We ask the technical questions your client didn't think of."),
             ("Scope and fixed cost", "Within 48 hours you get a written scope, timeline and fixed partner price."),
             ("Agree milestones", "Payment milestones, review points and the delivery date are agreed upfront."),
             ("Build under your brand", "Demos, preview links and documentation are unbranded or carry your agency's brand."),
             ("Review and launch", "You review first, then we launch to your client's accounts."),
             ("Support", "A fix period after launch, then optional ongoing support you can resell.")]
    faqs = [
        ("What is white-label development?", "White-label development means a specialist team builds websites, software or automations that your agency delivers to clients under your own brand. Your client sees your name on the work, and the development partner stays invisible."),
        ("How much does a white-label development partner cost in India?", "It depends on scope: the number of pages or screens, integrations, AI features and design readiness. Celestl gives a fixed partner price per project within 48 hours of receiving a brief, so you know your cost before you quote your client."),
        ("Can a marketing agency outsource development under its own brand?", "Yes. That is exactly how white-label works. You keep the client relationship and pricing, and we deliver the build under your brand and NDA."),
        ("Who owns the source code in a white-label project?", "On full payment, ownership of the code, workflows and designs transfers to you or your client, whichever you prefer. Nothing is held back."),
        ("Will my client know Celestl built it?", "No, unless you want them to. We never contact your client without permission and never show your client's work in our portfolio."),
        ("Do you join client calls?", "Only if you want us to. Some agencies bring us in as their technical lead; others keep all communication through them."),
        ("How do we communicate during a project?", "Through a shared Slack or WhatsApp channel, a simple project board and short demo videos you can forward to your client."),
        ("Can we start with a small project first?", "Yes. Many agencies start with a pilot project to test quality and communication before sending larger work."),
    ]
    out_html = "".join(f'<a class="card" href="{h}"><div class="icon-box">{icon(i)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p><div class="bottom"><span class="link-arrow">See the service</span></div></a>' for i, t, d, h in outsource)
    who_html = "".join(f'<div class="card"><div class="icon-box">{icon(i)}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in who)
    check_html = "".join(f'<tr><td><b>{esc(a)}</b><span>{esc(b)}</span></td><td><div class="ok">{icon("check")}<span>{esc(c)}</span></div></td></tr>' for a, b, c in checklist)
    models_html = "".join(f'<div class="card{" pkg featured" if k == 1 else ""}"><span class="tag">{esc(b)}</span><h3>{esc(a)}</h3><p>{esc(c)}</p></div>' for k, (a, b, c) in enumerate(models))
    cmp_html = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in compare)
    steps_html = "".join(f'<li><span class="snum">{k+1:02d}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></li>' for k, (t, d) in enumerate(steps))

    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(cr)}<span class="eyebrow">White-label for agencies</span>
<h1 style="margin-top:14px">White-label development partner for agencies, <span class="grad">built in India.</span></h1>
<p class="lead">Sell websites, SaaS MVPs, custom software and AI automation to your clients under your own brand. Celestl builds it, you keep the client, the credit and the margin.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="/#book" data-track="book_call_whitelabel">Book a partner call</a><a class="btn btn-ghost" href="/#brief">Send a client brief</a></div>
<ul class="hero-points"><li>{icon("lock")}NDA before you share anything</li><li>{icon("shield")}Never shown in our portfolio</li><li>{icon("card")}Fixed partner pricing</li><li>{icon("code")}You own the code</li></ul>
</div></section>

<section class="sec"><div class="wrap split" style="align-items:start">
<div class="sec-head" style="margin:0"><span class="eyebrow">The short answer</span><h2 class="h2">What is white-label development?</h2></div>
<div class="prose"><p class="answer-box"><strong>White-label development</strong> means a specialist team builds the websites, software or automations that your agency delivers to clients under your own brand. Your client sees your agency's name on the work, and the development partner stays invisible.</p>
<p>It is different from regular outsourcing. With outsourcing, a vendor often works directly with the end client. With white-label delivery, <strong>you own the client relationship, the pricing and the brand</strong>, and the partner works only through you.</p>
<p>Agencies use a white-label partner when clients ask for something the in-house team doesn't build, when demand is too uneven to justify hiring, or when the team is simply fully booked.</p></div>
</div></section>

<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><span class="eyebrow">What you can outsource</span><h2 class="h2">Everything your clients ask for that you don't build in-house.</h2></div>
<div class="grid g3">{out_html}</div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">Who it's for</span><h2 class="h2">Built for agencies and consultants.</h2></div>
<div class="grid g4">{who_html}</div></div></section>

<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><span class="eyebrow">Pricing</span><h2 class="h2">How white-label pricing works.</h2>
<p class="lead">Every project gets a fixed partner price based on scope, so you can add your margin and quote your client with confidence. No hourly billing.</p></div>
<div class="grid g3">{models_html}</div>
<div class="callout" style="margin-top:24px"><b>What affects the price:</b> number of pages or screens, integrations, AI features, whether designs are ready, and the delivery timeline. Send a brief and get your fixed cost within 48 hours.</div>
</div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">Partner vs hiring</span><h2 class="h2">White-label partner or in-house developers?</h2></div>
<div class="table-wrap"><table class="cmp-table"><thead><tr><th></th><th>Hiring in-house</th><th>Celestl as white-label partner</th></tr></thead><tbody>{cmp_html}</tbody></table></div>
<p class="muted" style="margin-top:18px;font-size:15px">Hiring makes sense once you have steady, full-time demand for one skill. Until then, a partner keeps your costs tied to real projects.</p>
</div></section>

<section class="sec sec-alt"><div class="wrap"><div class="sec-head"><span class="eyebrow">How to choose a partner</span><h2 class="h2">Six things to check, and how we handle each.</h2></div>
<div class="table-wrap"><table class="check-table"><thead><tr><th>What to check</th><th>How Celestl handles it</th></tr></thead><tbody>{check_html}</tbody></table></div>
</div></section>

<section class="sec"><div class="wrap split" style="align-items:start">
<div class="sec-head" style="margin:0"><span class="eyebrow">How we work with agencies</span><h2 class="h2">From client brief to handover.</h2><p class="lead">One founder-led team, one channel, and no surprises for you or your client.</p>
<a class="btn btn-primary" href="/#book" style="align-self:flex-start">Book a partner call</a></div>
<ol class="steps-list">{steps_html}</ol>
</div></section>

<section class="sec sec-alt"><div class="wrap"><div class="head-row"><div class="sec-head"><span class="eyebrow">Proof</span><h2 class="h2">Work we've delivered.</h2></div><a class="btn btn-ghost" href="/case-studies">All case studies</a></div>
<div class="grid g2">{case_cards(CASES[:2])}</div></div></section>

<section class="sec"><div class="wrap narrow"><h2 class="h2" style="font-size:30px;margin-bottom:16px">White-label questions</h2>{faq_html(faqs, open_first=True)}
{cta_band("Have a client project your team can't take on?", "Send the brief. Get a scoped, fixed partner price within 48 hours.", "Book a partner call")}</div></section>'''

    svc = {"@context": "https://schema.org", "@type": "Service", "name": "White-label development partner for agencies",
           "serviceType": "White-label web, software and AI automation development", "provider": {"@id": SITE + "/#org"},
           "areaServed": ["IN", "GB", "US", "AE", "Worldwide"], "url": url("/white-label"),
           "audience": {"@type": "BusinessAudience", "audienceType": "Marketing agencies, design studios, consultants and software agencies"},
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "White-label services", "itemListElement": [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t}} for _, t, _, _ in outsource]}}
    page("/white-label", "White-Label Development Partner in India for Agencies | Celestl",
         "Celestl is a white-label development partner in India for agencies: websites, SaaS MVPs, custom software and AI automation under your brand. NDA, fixed partner pricing, you own the code.",
         body, [crumbs_schema(cr), svc, faq_schema(faqs)], priority="0.9")
