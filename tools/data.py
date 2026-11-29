"""Content shared across pages. Edit here, then run python3 tools/build.py"""

SERVICES = [
    dict(slug="ai-automation", icon="zap", tag="Automate", name="AI automation & agents",
         short="Workflows and AI agents that handle leads, CRM updates, follow-ups, reports and support, built on n8n, OpenAI or custom code.",
         ticks=["Lead routing, CRM and inbox sync", "AI support and WhatsApp agents", "Reports and alerts on Slack or WhatsApp"]),
    dict(slug="mvp-development", icon="rocket", tag="Launch", name="SaaS & MVP development",
         short="From idea to a launched product with sign-up, payments, dashboards and AI features, on a codebase you own.",
         ticks=["Scoped to launch in 4–8 weeks", "Auth, payments, admin, AI features", "Weekly demos, you own the code"]),
    dict(slug="custom-software", icon="blocks", tag="Build", name="Custom software",
         short="Internal tools, dashboards, client portals and integrations that replace spreadsheets and fit the way your business works.",
         ticks=["Internal tools and admin panels", "Client and partner portals", "APIs and system integrations"]),
    dict(slug="website-development", icon="globe", tag="Grow", name="Website development",
         short="Fast, SEO-ready business websites and landing pages designed to turn visitors into enquiries.",
         ticks=["Custom design, mobile first", "SEO, analytics and schema built in", "Forms connected to your CRM"]),
]

PACKAGES = [
    # Add a real starting price in "price" when you're ready, e.g. "From ₹40,000" or "From $600".
    dict(name="Automation Sprint", price="Fixed quote", when="Live in 5–10 days", featured=False,
         who="One painful manual process or AI agent, done end to end.",
         items=["1 workflow or AI agent", "Connects the tools you already use", "Loom walkthrough + handover doc", "2 weeks of fixes after launch"]),
    dict(name="MVP Build", price="Fixed quote", when="Launch in 4–8 weeks", featured=True,
         who="A real product your first users can sign up for and pay.",
         items=["Scoped feature list and plan", "Auth, payments, admin, AI features", "Weekly demos, you own the code", "Deployed to production"]),
    dict(name="Custom Software", price="Fixed quote", when="Delivered in stages", featured=False,
         who="Internal tools, portals and integrations built around your process.",
         items=["Process mapping workshop", "Dashboards, portals or admin tools", "Integrations with your systems", "Documentation and training"]),
    dict(name="Business Website", price="Fixed quote", when="Live in 2–3 weeks", featured=False,
         who="A fast, SEO-ready site that brings in enquiries.",
         items=["Custom design, up to 8 pages", "SEO, schema, sitemap, analytics", "Contact forms connected to email/CRM", "Easy to update after launch"]),
]

RETAINER = "Already live? Ongoing support, new features and automations every month on a simple retainer."

FAQS = [
    ("What does Celestl do?", "Celestl is a founder-led technology studio. We build AI automations and agents, SaaS MVPs, custom software and business websites for founders, agencies and growing businesses."),
    ("How much does a project cost?", "Every project gets a fixed quote after a 15-minute call, so you know the full price before work starts. Price depends on scope: the number of features, screens or workflow steps, and the systems we connect. There is no hourly billing."),
    ("How fast can you deliver?", "A single automation is usually live in 5 to 10 days, a business website in 2 to 3 weeks and an MVP in 4 to 8 weeks. Custom software is delivered in stages. You get a timeline along with your quote."),
    ("Who owns the workflows and code?", "You do. Everything runs on your accounts, and you get the code, workflow files and a handover walkthrough."),
    ("What technologies do you work with?", "n8n, Make, Zapier, OpenAI, Claude and Gemini, HubSpot, Zoho, Pipedrive, Google Workspace, Slack, WhatsApp Business, Stripe, Razorpay, and for software and websites: Next.js, React, Python, FastAPI and PostgreSQL."),
    ("What happens when the AI is unsure or wrong?", "We design for it. Agents and workflows flag low-confidence cases to a human instead of guessing, and every run is logged so mistakes are easy to spot and fix."),
    ("Is my data safe?", "Workflows run on your own accounts or a private server. We can sign an NDA, and client work is never shown publicly without permission."),
    ("Do you work with agencies?", "Yes. We work as a white-label development team behind agencies and consultants: under your brand, under NDA, with you owning the client relationship. See the white-label page for details."),
    ("Do you offer support after launch?", "Yes. Every build includes a fix period after launch, and ongoing support is available on a monthly retainer."),
]

# The 6 questions shown on the homepage (all of FAQS are used on /pricing)
HOME_FAQS = [FAQS[i] for i in (1, 2, 3, 5, 7, 8)]
