"""Blog posts (builds, guides, new tech). Founder-journey posts stay on Substack.
Newest first. 'body' is HTML."""

POSTS = [
 dict(slug="ai-agents-vs-automation", tag="New tech", date="2026-11-29", read="7 min",
  title="AI Agents vs Simple Automation: Which One Does Your Business Need?",
  seo_title="AI Agents vs Automation: Which Does Your Business Need? (2026 Guide) | Celestl",
  desc="A plain-language guide to choosing between rule-based automation, AI-assisted workflows and AI agents, with real examples, costs and a simple decision checklist.",
  summary="A plain-language way to decide, with examples of when each one is the right tool.",
  faqs=[("Is an AI agent better than automation?", "Not always. If the steps are the same every time, plain automation is cheaper, faster and more reliable. Agents are worth it when the input is messy and the next step depends on judgement."),
        ("Can I combine automation and AI agents?", "Yes, and most good systems do. A workflow handles the fixed steps and calls an AI step or agent only where judgement is needed."),
        ("What is cheaper to run?", "Rule-based automation is the cheapest. AI-assisted steps add a small cost per run. Agents cost the most because they make several model calls per task.")],
  body='''
<p>"We want an AI agent" is one of the most common things I hear on discovery calls. About half the time, what the business actually needs is a simple automation, and it would cost a fraction of the price and break far less often.</p>
<p>Here's how to tell the difference, in plain language.</p>

<h2 id="three-levels">The three levels</h2>
<table>
<thead><tr><th>Level</th><th>What it does</th><th>Example</th></tr></thead>
<tbody>
<tr><td><strong>1. Rule-based automation</strong></td><td>Follows fixed steps: when X happens, do Y.</td><td>New Razorpay payment → add a row to Sheets → send a WhatsApp confirmation.</td></tr>
<tr><td><strong>2. AI-assisted workflow</strong></td><td>Fixed steps, with one or two AI steps for reading or writing.</td><td>New lead → AI scores it → CRM updated → sales alerted.</td></tr>
<tr><td><strong>3. AI agent</strong></td><td>Decides which steps to take, uses tools, and loops until the task is done.</td><td>Support agent that searches docs, checks an order status and decides whether to refund or escalate.</td></tr>
</tbody>
</table>

<h2 id="when-automation">When simple automation is the right answer</h2>
<ul>
<li>The input is structured: forms, orders, payments, calendar events.</li>
<li>The steps are the same every time.</li>
<li>A mistake would be expensive, so you want 100% predictable behaviour.</li>
</ul>
<p>Invoice reminders, order notifications, syncing a form to a CRM, weekly reports: none of these need AI. Adding it only adds cost and new ways to fail.</p>

<h2 id="when-ai-step">When you need an AI step</h2>
<p>Add AI when a step needs <strong>reading or writing</strong> that rules can't handle: understanding a free-text enquiry, summarising a call, categorising a support ticket or drafting a reply. The workflow is still fixed. AI just does the part a human used to read.</p>
<p>This is where most businesses get the best return. The <a href="/workflows/ai-lead-routing-n8n-openai">AI lead routing workflow</a> is a good example: fixed steps, one AI step that reads and scores the lead.</p>

<h2 id="when-agent">When an AI agent is worth it</h2>
<ul>
<li>The task has many possible paths and the next step depends on what it finds.</li>
<li>It needs to use several tools: search docs, look up an order, check a calendar.</li>
<li>There is a safe fallback: a human it can hand over to.</li>
</ul>
<p>Customer support, research assistants and internal "ask anything about our company" copilots are good agent use cases.</p>

<h2 id="checklist">A 30-second checklist</h2>
<ol>
<li>Can you write the steps as a flowchart with no "it depends"? <strong>Use automation.</strong></li>
<li>Is there one step where a person reads or writes free text? <strong>Add an AI step.</strong></li>
<li>Does the path change based on what it discovers, across several tools? <strong>Consider an agent.</strong></li>
</ol>

<blockquote>Start with the simplest thing that works. You can always add intelligence to a reliable workflow. It's much harder to make an unreliable agent dependable.</blockquote>

<h2 id="cost">What about cost?</h2>
<p>Rule-based workflows cost almost nothing to run beyond the tool subscription. AI-assisted workflows add a small cost per run, often fractions of a cent with a small model. Agents make several model calls per task, so they cost more and need monitoring. Build cost follows the same order.</p>

<h2 id="next">Not sure which you need?</h2>
<p>Describe the process on a 15-minute call and I'll tell you honestly which level fits, even if the answer is "you don't need AI for this".</p>
'''),
 dict(slug="how-to-scope-an-mvp", tag="Guide", date="2026-11-28", read="6 min",
  title="How to Scope an MVP So It Actually Ships Fast",
  seo_title="How to Scope an MVP That Ships in Weeks, Not Months | Celestl",
  desc="A practical guide for founders on scoping an MVP: find the one core job, cut features ruthlessly, choose a boring stack and launch in 4 to 8 weeks.",
  summary="What to build first, what to leave out, and how to avoid the features nobody uses.",
  faqs=[("How long should an MVP take to build?", "Most well-scoped MVPs can launch in 4 to 8 weeks. If your plan needs six months, the scope is probably too big."),
        ("What should an MVP include?", "The one core job your user is paying for, sign-up, payments if you charge from day one, and a simple way to collect feedback. Everything else can wait."),
        ("Should I use no-code for my MVP?", "It can be a good choice for testing demand. If you already know people will pay and need custom logic or AI features, a lean custom build often saves a rewrite later.")],
  body='''
<p>Most MVPs don't fail because the code is bad. They fail because they take six months to ship, and by then the founder has spent the budget and the motivation on features nobody asked for.</p>
<p>Here's the scoping process I use with founders so the first version ships in weeks.</p>

<h2 id="core-job">1. Write the one core job</h2>
<p>Finish this sentence: <strong>"A [specific user] uses this to [one job] so they can [outcome]."</strong> If you need "and" more than once, the scope is already too big.</p>

<h2 id="user-flow">2. Map the shortest path to that job</h2>
<p>List the screens a user needs from sign-up to getting the outcome. Usually that's 4 to 7 screens. Anything not on that path goes on a "later" list.</p>

<h2 id="cut">3. Cut ruthlessly</h2>
<table>
<thead><tr><th>Build now</th><th>Later</th></tr></thead>
<tbody>
<tr><td>Email or Google sign-in</td><td>Teams, roles and permissions</td></tr>
<tr><td>The core workflow</td><td>Dashboards and analytics</td></tr>
<tr><td>Payments (if you charge from day one)</td><td>Multiple plans and coupons</td></tr>
<tr><td>One AI feature that does the job</td><td>Five AI features that impress in a demo</td></tr>
<tr><td>A simple admin view</td><td>Native mobile apps</td></tr>
</tbody>
</table>

<h2 id="stack">4. Choose a boring stack</h2>
<p>For most MVPs: Next.js or React, a Python or Node backend, PostgreSQL, managed auth and Stripe or Razorpay. Boring tools are well documented, easy to hire for and won't surprise you at launch.</p>

<h2 id="fake-it">5. Do things manually first</h2>
<p>If something happens rarely, do it by hand for the first 50 users. Manual onboarding, reports sent by email and admin tasks in a spreadsheet are all fine. Automate them once you know they matter.</p>

<blockquote>An MVP is a question you ask the market. Build only enough product to get a clear answer.</blockquote>

<h2 id="timeline">6. Fix the timeline, flex the scope</h2>
<p>Pick a launch date 4 to 8 weeks out and protect it. When something takes longer than planned, cut a feature, don't move the date.</p>

<h2 id="checklist">MVP scope checklist</h2>
<ul>
<li>One core job, written in one sentence</li>
<li>A user flow of 7 screens or fewer</li>
<li>A "later" list longer than the "now" list</li>
<li>A launch date on the calendar</li>
<li>A way to talk to your first users every week</li>
</ul>

<h2 id="next">Want a second pair of eyes?</h2>
<p>Send me your feature list and I'll help you cut it down to a version that can launch this quarter, with a fixed quote to build it.</p>
'''),
 dict(slug="ai-lead-routing-workflow-n8n-openai", tag="Project build", date="2026-11-20", read="4 min",
  title="How I Built an AI Lead-Routing Workflow with n8n and OpenAI",
  seo_title="How I Built an AI Lead-Routing Workflow with n8n and OpenAI | Celestl",
  desc="The story behind building an AI workflow that reads, tags and routes leads and updates the CRM, including what broke in the first version and what I'd tell founders.",
  summary="The full build: what worked, what broke, and what I would do differently.",
  faqs=[],
  body='''
<p>Most service businesses I talk to don't have a lead problem. They have a sorting problem. Enquiries come in all day, and someone has to read each one, decide if it matters, pass it on and log it. That someone is usually the person who should be closing deals.</p>
<p>This is how I replaced that routine with a workflow that runs on its own, and the mistake I made in the first version. For the full node-by-node breakdown, setup steps and prompt, see the <a href="/workflows/ai-lead-routing-n8n-openai">workflow page</a>.</p>
<h2 id="problem">The problem in one line</h2>
<p>Good leads were waiting hours for a reply because a human had to touch every message before anything happened.</p>
<h2 id="steps">The workflow, step by step</h2>
<ol>
<li><strong>Catch every lead in one place.</strong> Website form, email and messages all feed into a single n8n workflow, so nothing depends on someone checking an inbox.</li>
<li><strong>Let the model read it.</strong> OpenAI pulls out the basics from each message: who it is, what they need, how urgent it sounds and whether a budget is mentioned.</li>
<li><strong>Tag with rules, not vibes.</strong> I wrote down what the team already meant by a hot lead and gave the model those rules with real past examples. The tags became consistent.</li>
<li><strong>Route and notify.</strong> Each lead goes to the right person with a short summary, so they can reply without opening five tabs.</li>
<li><strong>Write it to the CRM.</strong> The record is created or updated automatically, with the original message attached.</li>
</ol>
<blockquote>The goal was never to replace the team. It was to make sure the first thing they touch is a conversation, not a spreadsheet.</blockquote>
<h2 id="broke">What broke in the first version</h2>
<p>The first version was too confident. It tagged every lead, even the vague ones, and a couple of half-written enquiries were marked as hot. The fix was simple: I gave the model permission to say it wasn't sure. Unclear leads now go to a person with a note explaining why.</p>
<p>That one change did more for the team's trust in the system than anything else I built.</p>
<h2 id="advice">What I would tell a founder</h2>
<p>Start by writing down how your team decides things today. If you can explain your rules to a new hire, you can explain them to a workflow. The technology is the easy part. The clear rules are the real work.</p>
'''),
]
