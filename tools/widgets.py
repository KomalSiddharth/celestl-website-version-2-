from icons import icon

def flow_card():
    steps = [("inbox", "New lead arrives", "Website form · \"Need a quote for 3 sites\"", "0.0s"),
             ("brain", "AI reads &amp; scores it", "Intent: high · Budget: mentioned · Tag: Hot", "1.2s"),
             ("database", "CRM updated", "Contact + deal created in HubSpot", "1.9s"),
             ("mail", "Personal reply sent", "Drafted from your templates, sent from your inbox", "3.4s"),
             ("bell", "Sales team alerted", "WhatsApp: \"Hot lead, reply within 10 min\"", "3.8s")]
    li = "".join(f'<li class="step"><span class="ico">{icon(i)}</span><span><b>{t}</b><small>{s}</small></span><span class="t">{tm}</span></li>' for i, t, s, tm in steps)
    return f'''<div class="flow" aria-label="Example: AI lead reply workflow">
<div class="flow-top"><span class="flow-title">Lead reply agent</span><span class="flow-live">RUNNING</span></div>
<ol class="steps flow-steps">{li}</ol>
<div class="flow-foot"><span>n8n · OpenAI · HubSpot · WhatsApp</span><span>Example flow, sample data</span></div></div>'''

def feed():
    items = [("inbox", "New lead from website form → scored <b>Hot</b> → assigned to sales", "09:02"),
             ("message", "WhatsApp question answered from docs, no human needed", "09:14"),
             ("chart", "Daily sales summary posted to Slack", "09:30"),
             ("card", "Invoice matched to payment in Razorpay → marked paid", "10:05"),
             ("clock", "Follow-up email sent to 6 leads who went quiet", "11:20"),
             ("users", "New client added → portal account created, welcome email sent", "12:41"),
             ("file", "Call notes summarised and saved to the CRM", "14:10"),
             ("alert", "Unclear request flagged to a human with context", "15:32"),
             ("trend", "Weekly report generated from Sheets and emailed", "18:00")]
    row = "".join(f'<div class="feed-item">{icon(i)}<span>{t}</span><span class="t">{tm}</span></div>' for i, t, tm in items)
    return f'<div class="feed" aria-hidden="true"><div class="feed-track">{row}{row}</div></div>'
