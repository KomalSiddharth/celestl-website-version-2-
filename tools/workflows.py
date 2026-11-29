"""Workflow library. Add one dict per workflow (newest first), then run python3 tools/build.py.
Every field is plain text except 'body', which is HTML.
Tip: post the hook on LinkedIn, put the link to /workflows/<slug>?utm_source=linkedin&utm_medium=social&utm_campaign=workflows in the first comment."""

WORKFLOWS = [
 dict(slug="ai-lead-routing-n8n-openai", category="Sales & CRM", date="2026-11-29",
  card_title="AI lead routing: score, tag and assign every lead",
  title="AI Lead Routing Workflow with n8n and OpenAI: Score, Tag and Assign Every Lead",
  seo_title="AI Lead Routing Workflow in n8n + OpenAI (Step-by-Step) | Celestl",
  desc="A real n8n + OpenAI workflow that reads every new lead, scores it, tags it hot, warm or not a fit, updates your CRM and alerts the right person. Nodes, setup, edge cases and cost.",
  summary="Reads every new lead, scores intent with OpenAI, updates the CRM and pings the right person in seconds.",
  tools=["n8n", "OpenAI", "HubSpot / any CRM", "Gmail", "Slack or WhatsApp"],
  time_saved="Hours of manual sorting every week",  # TODO: replace with a measured number when you have one
  run_cost="Roughly $5–15/month (n8n hosting + AI usage), depending on volume",
  difficulty="Intermediate", setup_time="2–4 hours",
  loom="",  # TODO: paste a Loom/YouTube link to show the demo video
  json_download="",  # TODO: link to the exported workflow JSON (e.g. a GitHub gist) to offer it as a download
  case_study="/case-studies/lead-workflow-automation", service="/services/ai-automation",
  faqs=[("Can I use this without HubSpot?", "Yes. Swap the HubSpot node for Zoho, Pipedrive, Salesforce, Airtable or Google Sheets. The scoring logic stays the same."),
        ("Which OpenAI model should I use?", "A small, fast model is enough for reading and tagging leads and keeps the cost low. Use a larger model only if your leads are long or complex."),
        ("What if the AI tags a lead wrongly?", "The workflow asks the model for a confidence level. Anything below your threshold goes to a human with a note, instead of being auto-tagged."),
        ("Can it reply to the lead automatically?", "Yes. Add a reply step that drafts an email from your templates. Many teams start with drafts for review and switch to auto-send once they trust it.")],
  body='''
<h2 id="problem">The problem this solves</h2>
<p>Most service businesses don't have a lead problem. They have a sorting problem. Enquiries arrive all day from the website form, email and DMs, and someone has to read each one, decide if it matters, pass it to the right person and type it into the CRM. That someone is usually the person who should be closing deals.</p>
<p>While a human is in the loop for every message, good leads wait hours for a reply and some are never logged at all.</p>

<h2 id="what-it-does">What the workflow does</h2>
<ul>
<li><strong>Input:</strong> a new lead from a website form, a webhook or a new email.</li>
<li><strong>Processing:</strong> OpenAI extracts name, company, need, budget and urgency, then scores intent against rules you define.</li>
<li><strong>Output:</strong> a tagged CRM record, an alert to the right person with a one-line summary, and unclear leads flagged for review.</li>
</ul>

<h2 id="nodes">Node by node</h2>
<ol>
<li><strong>Trigger (Webhook / Form / Gmail):</strong> catches every lead in one place, so nothing depends on someone checking an inbox.</li>
<li><strong>Clean &amp; merge (Set node):</strong> normalises fields from different sources into one shape: name, email, message, source.</li>
<li><strong>Extract &amp; score (OpenAI node):</strong> a prompt with your scoring rules and 5–10 real past examples returns JSON with <code>need</code>, <code>budget</code>, <code>urgency</code>, <code>tag</code> and <code>confidence</code>.</li>
<li><strong>Confidence check (IF node):</strong> if confidence is low or fields are missing, the lead goes to a review path instead of being auto-tagged.</li>
<li><strong>Route (Switch node):</strong> hot leads go to sales, partnership enquiries to the founder, support questions to support.</li>
<li><strong>CRM upsert (HubSpot node):</strong> creates or updates the contact and deal, with the original message and AI summary attached.</li>
<li><strong>Notify (Slack / WhatsApp node):</strong> sends the owner a short summary: who, what they need, why it's hot and a link to the record.</li>
</ol>

<h3>The scoring prompt (simplified)</h3>
<pre><code>You are a lead qualifier for {{company}}.
Rules: HOT = clear need + budget or timeline mentioned + fits our services.
WARM = clear need, no budget/timeline. NOT_A_FIT = job seekers, vendors, spam.
Return JSON: {"need": "", "budget": "", "urgency": "low|medium|high",
"tag": "HOT|WARM|NOT_A_FIT", "confidence": 0-1, "reason": ""}
If you are unsure, set confidence below 0.6 and explain why.</code></pre>

<blockquote>The goal was never to replace the team. It was to make sure the first thing they touch is a conversation, not a spreadsheet.</blockquote>

<h2 id="setup">Setup in 5 steps</h2>
<ol>
<li>Create the trigger: point your website form or email inbox at an n8n webhook or Gmail trigger.</li>
<li>Add your OpenAI credentials and paste the scoring prompt with your own rules and examples.</li>
<li>Connect your CRM and map the fields (name, email, tag, summary, source).</li>
<li>Connect Slack or WhatsApp and choose who gets which alerts.</li>
<li>Run it in parallel with your team for a few days, compare tags, adjust the rules, then switch off the manual routine.</li>
</ol>

<h2 id="edge-cases">Edge cases and what broke</h2>
<p>The first version was too confident. It tagged every lead, even vague ones, and a couple of half-written enquiries were marked hot. The fix was giving the model permission to say it wasn't sure. Low-confidence leads now go to a person with a note explaining why, and that one change did more for the team's trust in the system than anything else.</p>
<ul>
<li><strong>Duplicate leads:</strong> search the CRM by email before creating a new contact.</li>
<li><strong>Empty or spam messages:</strong> filter them before they reach the AI step to save cost.</li>
<li><strong>Multiple languages:</strong> ask the model to return the summary in English regardless of input language.</li>
</ul>

<h2 id="customise">Ways to extend it</h2>
<ul>
<li>Auto-draft a personalised first reply from your templates.</li>
<li>Enrich leads with company size and website data before scoring.</li>
<li>Send a daily digest of all leads and their tags to the founder.</li>
<li>Trigger a follow-up sequence if a hot lead hasn't been contacted in 30 minutes.</li>
</ul>

<h2 id="who">Who this is for (and who it isn't)</h2>
<p><strong>Good fit:</strong> agencies, consultancies, clinics, real estate, coaching and B2B service businesses getting 10+ enquiries a week from more than one channel.</p>
<p><strong>Not a fit yet:</strong> if you get two leads a month, a shared inbox and a reminder are enough.</p>
'''),
]
