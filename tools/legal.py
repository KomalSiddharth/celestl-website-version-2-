"""Legal pages: privacy, cookies, terms. Review with a lawyer for larger contracts."""
from layout import *

UPDATED = "29 November 2026"

def _toc(sections):
    return "".join(f'<li><a href="#{sid}">{esc(t)}</a></li>' for sid, t, _ in sections)

def _body(sections):
    return "".join(f'<section id="{sid}" style="scroll-margin-top:96px"><h2><span class="sec-num">{i+1:02d}</span>{esc(t)}</h2>{html}</section>' for i, (sid, t, html) in enumerate(sections))

def legal_page(path, title, seo_title, desc, summary, sections):
    tabs = "".join(f'<a href="{p}"{" aria-current=\"page\"" if p == path else ""}>{n}</a>' for n, p in [("Privacy Policy", "/privacy"), ("Cookie Policy", "/cookies"), ("Terms & Conditions", "/terms")])
    cr = [("Home", "/"), (title, path)]
    body = f'''<section class="page-hero"><div class="wrap">{crumbs_html(cr)}<span class="eyebrow">Legal</span>
<h1 style="margin-top:14px">{esc(title)}</h1><p class="lead">Last updated: {UPDATED} · {len(sections)} sections</p>
<nav class="legal-tabs" aria-label="Legal pages">{tabs}</nav></div></section>
<section class="sec" style="padding-top:56px"><div class="wrap two-col legal">
<article class="prose">
<div class="summary-box"><b>The short version</b><ul>{"".join(f"<li>{esc(x)}</li>" for x in summary)}</ul></div>
{_body(sections)}
<div class="callout" style="margin-top:48px"><b>Questions?</b> Email <a href="mailto:{EMAIL}">{EMAIL}</a> and Komal will reply within a few working days.</div>
</article>
<aside class="sticky"><div class="card toc-card"><span class="tag">On this page</span><ol>{_toc(sections)}</ol></div></aside>
</div></section>'''
    page(path, seo_title, desc, body, [crumbs_schema(cr)], priority="0.3")

def mail(): return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

def privacy():
    S = [
     ("who", "Who we are", f'''<p>Celestl ("Celestl", "we", "us") is a founder-led technology studio based in India, run by Komal Siddharth. We build AI automations, custom software, SaaS MVPs and websites for clients worldwide.</p>
<p>For website visitors and enquiries, Celestl is the <strong>data controller</strong> (in India's Digital Personal Data Protection Act, 2023 terms, the <strong>data fiduciary</strong>). Contact: {mail()} · Website: celestl.in</p>'''),
     ("collect", "Information we collect", '''<h3>A. Information you give us</h3><ul>
<li><strong>Enquiry and brief forms:</strong> name, work email, company or website, project details, budget range and timeline.</li>
<li><strong>Call bookings (Cal.com):</strong> name, email, the time you choose and anything you add to the booking notes.</li>
<li><strong>Email and messages:</strong> whatever you choose to send us, including attachments.</li>
<li><strong>Client projects:</strong> information needed to deliver the work, such as account access, documents and business data.</li></ul>
<h3>B. Information collected automatically</h3><ul>
<li><strong>Usage data:</strong> pages visited, time on page, clicks, referring site and campaign tags (UTMs).</li>
<li><strong>Device data:</strong> browser, operating system, screen size and approximate location (city/country, from a shortened IP address).</li>
<li><strong>Cookies and similar technologies:</strong> only if you accept analytics cookies. See our <a href="/cookies">Cookie Policy</a>.</li></ul>
<p>We do not knowingly collect data from children under 18, and we do not collect sensitive data such as health, financial account or government ID details through this website.</p>'''),
     ("use", "How we use your information", '''<table><thead><tr><th>Purpose</th><th>Data used</th><th>Legal basis</th></tr></thead><tbody>
<tr><td>Replying to enquiries and preparing proposals</td><td>Contact and project details</td><td>Your consent / steps before a contract</td></tr>
<tr><td>Scheduling and holding calls</td><td>Booking details</td><td>Steps before a contract</td></tr>
<tr><td>Delivering and supporting client projects</td><td>Project data, contact details</td><td>Performance of a contract</td></tr>
<tr><td>Invoicing, accounting and tax records</td><td>Billing details</td><td>Legal obligation</td></tr>
<tr><td>Understanding and improving the website</td><td>Usage and device data</td><td>Your consent (analytics cookies)</td></tr>
<tr><td>Occasional updates, if you subscribe</td><td>Email address</td><td>Your consent (unsubscribe anytime)</td></tr>
</tbody></table>
<p>We <strong>do not sell, rent or trade</strong> your personal data, and we do not use it for third-party advertising.</p>'''),
     ("processors", "Service providers we use", '''<p>We use trusted providers to run the website and our business. They process data on our behalf and under their own privacy terms.</p>
<table><thead><tr><th>Provider</th><th>What for</th></tr></thead><tbody>
<tr><td>Vercel</td><td>Website hosting and delivery</td></tr>
<tr><td>Google Analytics 4</td><td>Website analytics (only after cookie consent)</td></tr>
<tr><td>Microsoft Clarity</td><td>Anonymised heatmaps and session insights (only after cookie consent)</td></tr>
<tr><td>Cal.com</td><td>Call scheduling (embedded calendar)</td></tr>
<tr><td>Web3Forms</td><td>Delivering website form submissions to our inbox</td></tr>
<tr><td>Google Workspace / email provider</td><td>Email and documents</td></tr>
<tr><td>Google Fonts</td><td>Website typography</td></tr>
</tbody></table>
<p>During client projects we may also use tools such as n8n, OpenAI, Anthropic, Google Cloud or GitHub, as agreed with the client. Where AI providers are used, we use API access under terms where data is not used to train public models.</p>'''),
     ("sharing", "When we share data", '''<ul><li>With the service providers listed above, only as needed to provide their service.</li>
<li>With professional advisers (such as accountants or lawyers) under confidentiality.</li>
<li>If required by law, court order or a government authority.</li>
<li>In connection with a business transfer, with notice to you.</li></ul>
<p>Client project data is never shared publicly or used in our portfolio without written permission.</p>'''),
     ("transfers", "International transfers", '''<p>We are based in India, and some providers store data in other countries, including the United States and the EU. When data moves across borders, we rely on providers that offer appropriate safeguards, such as standard contractual clauses.</p>'''),
     ("retention", "How long we keep data", '''<table><thead><tr><th>Data</th><th>Kept for</th></tr></thead><tbody>
<tr><td>Enquiries that don't become projects</td><td>Up to 24 months, then deleted</td></tr>
<tr><td>Client project data</td><td>The project duration plus up to 12 months, unless the contract says otherwise</td></tr>
<tr><td>Invoices and accounting records</td><td>As required by Indian tax law (currently up to 8 years)</td></tr>
<tr><td>Analytics data</td><td>14 months (Google Analytics setting)</td></tr>
</tbody></table>'''),
     ("rights", "Your rights", f'''<p>Depending on where you live, you can:</p><ul>
<li>Access the personal data we hold about you, and get a copy</li><li>Correct inaccurate or incomplete data</li><li>Ask us to delete your data</li>
<li>Withdraw consent at any time (for example, for analytics cookies or emails)</li><li>Object to or restrict certain processing</li><li>Ask for your data in a portable format</li>
<li>Nominate someone to exercise your rights (India DPDP Act)</li><li>Complain to a data protection authority, such as the Data Protection Board of India or your local EU/UK regulator</li></ul>
<p>To use any of these rights, email {mail()}. We reply within 30 days.</p>'''),
     ("security", "Security", '''<p>We use HTTPS across the website, strong access controls, two-factor authentication on key accounts, and give access to client systems only as needed for a project. No method of transmission or storage is 100% secure, but we take reasonable steps to protect your data and will notify you and the authorities of a breach where the law requires.</p>'''),
     ("links", "Links to other websites", '''<p>Our website links to sites such as LinkedIn, X, Substack and Cal.com. Their privacy practices are their own; please read their policies.</p>'''),
     ("changes", "Changes to this policy", '''<p>We may update this policy as our services or the law change. The "Last updated" date at the top shows the latest version. Significant changes will be highlighted on this page.</p>'''),
     ("grievance", "Contact and grievance officer", f'''<p>For any privacy question, request or complaint, contact our grievance officer:</p><p><strong>Komal Siddharth</strong>, Founder, Celestl<br>Email: {mail()}</p>'''),
    ]
    legal_page("/privacy", "Privacy Policy", "Privacy Policy | Celestl",
               "How Celestl collects, uses, shares and protects personal data from website visitors, enquiries and clients, and your rights under India's DPDP Act and GDPR.",
               ["We collect only what we need to reply to you, deliver projects and improve the site.", "We never sell your data or use it for advertising.", "Analytics cookies load only if you accept them.", "Client work stays confidential and is never shown without permission.", "Email us any time to access or delete your data."], S)

def cookies():
    S = [
     ("what", "What cookies are", '''<p>Cookies are small text files stored in your browser. Similar technologies, such as local storage, work in a similar way. They help websites remember settings and understand how pages are used.</p>'''),
     ("how", "How we use them", '''<p>We use a small number of cookies, in two groups:</p><ul>
<li><strong>Essential:</strong> needed for the site to work or to remember your choices. Always on.</li>
<li><strong>Analytics:</strong> help us understand which pages are useful. Only set if you click <em>Accept</em> on the cookie banner.</li></ul>
<p>We do <strong>not</strong> use advertising or cross-site tracking cookies.</p>'''),
     ("list", "Cookies on this website", '''<table><thead><tr><th>Name</th><th>Provider</th><th>Type</th><th>Purpose</th><th>Duration</th></tr></thead><tbody>
<tr><td><code>cookie_consent</code></td><td>Celestl (local storage)</td><td>Essential</td><td>Remembers your cookie choice</td><td>Until cleared</td></tr>
<tr><td><code>theme</code></td><td>Celestl (local storage)</td><td>Essential</td><td>Remembers light or dark mode</td><td>Until cleared</td></tr>
<tr><td><code>_ga</code>, <code>_ga_*</code></td><td>Google Analytics</td><td>Analytics</td><td>Distinguishes visitors and sessions</td><td>Up to 2 years</td></tr>
<tr><td><code>_clck</code>, <code>_clsk</code>, <code>CLID</code></td><td>Microsoft Clarity</td><td>Analytics</td><td>Session insights and heatmaps</td><td>1 day to 1 year</td></tr>
<tr><td>Cal.com cookies</td><td>Cal.com</td><td>Functional</td><td>Run the embedded booking calendar</td><td>Session / set by Cal.com</td></tr>
</tbody></table>'''),
     ("manage", "Managing your choice", '''<p>You can change your choice at any time with the <button type="button" class="linklike" data-cookie-reset>cookie settings</button> button, which shows the banner again. You can also block or delete cookies in your browser settings. The website still works without analytics cookies.</p>
<p>To opt out of Google Analytics on all websites, you can use the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>.</p>'''),
     ("more", "More information", '''<p>For how we handle personal data in general, see our <a href="/privacy">Privacy Policy</a>.</p>'''),
    ]
    legal_page("/cookies", "Cookie Policy", "Cookie Policy | Celestl",
               "Which cookies the Celestl website uses, why, how long they last, and how to change your cookie choice.",
               ["Essential storage only remembers your theme and cookie choice.", "Analytics cookies (Google Analytics, Microsoft Clarity) load only after you accept.", "No advertising or cross-site tracking cookies.", "You can change your choice any time."], S)

def terms():
    S = [
     ("about", "About these terms", '''<p>These terms apply to your use of celestl.in and to projects you engage Celestl for. By using the website or accepting a proposal, you agree to them. If a signed proposal or contract says something different, the proposal or contract takes priority.</p>'''),
     ("website", "Using the website", '''<ul><li>Use the website lawfully and don't try to disrupt, scrape at scale or gain unauthorised access to it.</li>
<li>Website content, design, text and graphics belong to Celestl. You may share links and quote short parts with credit.</li>
<li>Workflow breakdowns, prompts and guides may be used inside your own business. Please don't republish or resell them as your own.</li></ul>'''),
     ("info", "Information is not professional advice", '''<p>Articles, workflows and examples are shared for general information, as-is and without warranty. Test anything carefully before using it with real customer data, and check the terms of any third-party tools you connect.</p>'''),
     ("proposals", "Proposals and scope", '''<ul><li>Every project starts with a written proposal that sets out the scope, deliverables, timeline, price and payment milestones.</li>
<li>Quotes are fixed for the agreed scope and valid for 30 days unless stated otherwise.</li>
<li>Requests outside the agreed scope are treated as change requests and quoted separately before any work starts.</li></ul>'''),
     ("client", "Your responsibilities", '''<ul><li>Provide timely access to accounts, content, data and feedback needed for the project.</li>
<li>Make sure you have the rights to any content, data or materials you give us.</li>
<li>Pay for third-party tools, hosting, domains, APIs and subscriptions used by your project, which are billed to you directly.</li>
<li>Review and test deliverables within the agreed review period.</li></ul>
<p>Delays in access or feedback may move the timeline accordingly.</p>'''),
     ("payments", "Fees, payments and refunds", '''<ul><li>Unless the proposal says otherwise, smaller projects are billed 50% upfront and 50% at delivery, and larger projects by milestone.</li>
<li>Invoices are due within 7 days. Prices exclude applicable taxes (such as GST), which are added where required.</li>
<li>We may pause work if an invoice is more than 14 days overdue.</li>
<li><strong>Refunds:</strong> upfront payments cover planning and work already started, so they are non-refundable once work begins. If a project is cancelled midway, you pay for work completed up to that point and receive the deliverables for it.</li>
<li>Monthly retainers are billed in advance and can be cancelled with 30 days' notice.</li></ul>'''),
     ("ip", "Ownership of work", '''<ul><li>Once paid in full, you own the custom code, workflows, designs and content we create for your project.</li>
<li>We keep ownership of our pre-existing tools, templates, know-how and general-purpose code, and grant you a perpetual licence to use them within your project.</li>
<li>Open-source and third-party components remain under their own licences.</li>
<li>We may mention that we worked with you, without confidential details, unless you ask us not to. Case studies are only published with your permission.</li></ul>'''),
     ("confidentiality", "Confidentiality", '''<p>We keep your business information, data and project details confidential and use them only to deliver your project. We're happy to sign a mutual NDA before you share sensitive details.</p>'''),
     ("warranty", "Delivery, fixes and support", '''<ul><li>Each project includes a fix period after launch (stated in the proposal) to correct defects in the agreed scope at no extra cost.</li>
<li>After that, support and changes are available on a retainer or quoted separately.</li>
<li>We don't guarantee specific business results, such as revenue, rankings or lead numbers, because they depend on factors outside our control.</li></ul>'''),
     ("thirdparty", "Third-party services and AI", '''<p>Projects often rely on third-party platforms such as OpenAI, Anthropic, n8n, Google, Vercel, Stripe, Razorpay or WhatsApp. Their availability, pricing, policies and changes are outside our control. AI outputs can be wrong; we design systems with human review where it matters, and you remain responsible for how outputs are used in your business.</p>'''),
     ("liability", "Limitation of liability", '''<p>To the extent permitted by law, Celestl is not liable for indirect, incidental or consequential losses (such as lost profits or data), and our total liability for any project is limited to the fees you paid for that project in the 6 months before the claim.</p>'''),
     ("termination", "Ending a project", '''<p>Either party may end a project with written notice if the other materially breaches these terms and doesn't fix it within 14 days. You pay for work completed up to the end date, and we hand over that work.</p>'''),
     ("law", "Governing law", '''<p>These terms are governed by the laws of India. We'll always try to resolve disagreements by talking first; if that fails, disputes will be handled by the competent courts in India.</p>'''),
     ("changes", "Changes and contact", f'''<p>We may update these terms; the date at the top shows the latest version. Terms in a signed proposal stay as agreed for that project. Questions: {mail()}.</p>'''),
    ]
    legal_page("/terms", "Terms & Conditions", "Terms & Conditions | Celestl",
               "Terms for using the Celestl website and working with Celestl: proposals, payments and refunds, ownership of work, confidentiality, support and liability.",
               ["Every project gets a written proposal with a fixed price.", "You own the custom work once it's paid in full.", "Your information stays confidential, and NDAs are available.", "Upfront payments are non-refundable once work starts; cancellations are billed for work done.", "Indian law applies."], S)

def build_legal():
    privacy(); cookies(); terms()
