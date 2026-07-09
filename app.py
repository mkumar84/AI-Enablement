import streamlit as st

st.set_page_config(
    page_title="Opportunity Pipeline — AI Business Enablement Case Study",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# STYLE
# ----------------------------------------------------------------------------
NAVY = "#1F3864"
SLATE = "#44546A"
LIGHT = "#F5F6F8"
ACCENT = "#B08A2E"
BORDER = "#E3E6EA"
GREEN = "#3F7A50"
AMBER = "#B07A2E"
RED = "#A5473A"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap');

html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
.block-container {{ padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1000px; }}
#MainMenu, footer, header {{visibility: hidden;}}

h1, h2, h3 {{ font-family: 'Source Serif 4', serif; color: {NAVY}; }}

.eyebrow {{
    text-transform: uppercase; letter-spacing: 0.12em; font-size: 0.72rem;
    font-weight: 700; color: {ACCENT}; margin-bottom: 0.3rem;
}}
.subhead {{ color: {SLATE}; font-size: 0.95rem; font-style: italic; }}
.hr {{ border: none; border-top: 1px solid {BORDER}; margin: 1.3rem 0; }}
.card {{
    background: {LIGHT}; border: 1px solid {BORDER}; border-radius: 8px;
    padding: 1.1rem 1.3rem; margin-bottom: 0.9rem;
}}
.card-tight {{
    background: white; border: 1px solid {BORDER}; border-radius: 8px;
    padding: 0.9rem 1.1rem; margin-bottom: 0.6rem;
}}
.metric-card {{
    background: {LIGHT}; border: 1px solid {BORDER}; border-radius: 8px;
    padding: 1.0rem 0.5rem; text-align: center;
}}
.metric-value {{ font-family: 'Source Serif 4', serif; font-size: 1.9rem; font-weight: 700; color: {NAVY}; }}
.metric-caption {{ color: {SLATE}; font-size: 0.78rem; margin-top: 0.15rem; }}
.quote-block {{
    border-left: 3px solid {ACCENT}; padding: 0.4rem 0 0.4rem 1rem;
    font-style: italic; color: {SLATE}; margin: 0.6rem 0;
}}
.section-label {{
    text-transform: uppercase; letter-spacing: 0.08em; font-size: 0.75rem;
    font-weight: 700; color: {NAVY}; margin-top: 1.3rem; margin-bottom: 0.4rem;
}}
.week-tag {{
    display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 0.7rem;
    color: {ACCENT}; letter-spacing: 0.06em; margin-bottom: 0.2rem;
}}
.pill {{
    display: inline-block; padding: 0.14rem 0.6rem; border-radius: 999px;
    font-size: 0.7rem; font-weight: 700; color: white;
}}
.pill-low {{ background: {GREEN}; }}
.pill-med {{ background: {AMBER}; }}
.pill-high {{ background: {RED}; }}
.pill-neutral {{ background: {SLATE}; }}
.small-muted {{ color: #8a8f98; font-size: 0.78rem; font-style: italic; }}
.score-bar-bg {{ background: {BORDER}; border-radius: 4px; height: 10px; width: 100%; margin: 0.3rem 0 0.1rem 0; }}
.score-bar-fill {{ background: linear-gradient(90deg, {ACCENT}, {NAVY}); border-radius: 4px; height: 10px; }}
.rank-badge {{
    display: inline-flex; align-items: center; justify-content: center;
    width: 26px; height: 26px; border-radius: 50%; background: {NAVY}; color: white;
    font-weight: 700; font-size: 0.8rem; margin-right: 0.5rem;
}}
div.stButton > button {{
    border-radius: 4px; border: 1px solid {BORDER}; background: white; color: {SLATE};
    font-weight: 600; font-size: 0.85rem; padding: 0.5rem 0.3rem; width: 100%;
}}
div.stButton > button:hover {{ border-color: {NAVY}; color: {NAVY}; }}
.nav-active button {{ background: {NAVY} !important; color: white !important; border-color: {NAVY} !important; }}
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------------
STAKEHOLDERS = [
    dict(name="Dana Whitcomb", role="VP, Personal Banking Lending Ops",
         reports="Owns fulfilment and adjudication for personal lending. Reports into COO, Personal Banking.",
         priority="Reduce loan processing turnaround time by 20% without adding headcount.",
         quote="My fulfilment officers spend the first 15 minutes of every file figuring out what they're even looking at. That's not adjudication — that's mailroom work.",
         worry="Anything AI-driven that touches credit decisions. She wants AI in the pre- and post-decision workflow, not making the call."),
    dict(name="Marc Levasseur", role="VP, Commercial Credit Risk",
         reports="Adjudication authority for mid-market commercial credit. Reports into Chief Risk Officer.",
         priority="Faster, more consistent credit memo review; hold or improve loss rates.",
         quote="A 45-page memo lands on an adjudicator's desk. Two hours later they've pulled twelve fields. That's the whole job — reading.",
         worry="Model consistency across deal sizes. A summary that's crisp on a $2M file and vague on a $25M file is worse than no summary at all."),
    dict(name="Priya Ranganathan", role="VP, Contact Centre (Retail)",
         reports="Retail banking contact centre and digital service. Reports into Chief Customer Officer.",
         priority="Reduce AHT without hurting CX or first-contact resolution.",
         quote="Our agents spend two minutes wrapping every call. On a denial or a dispute, the last thing I want is a bot-sounding note in the file.",
         worry="Losing the human feel in sensitive calls. She'd rather draft nothing on a denial than draft the wrong tone."),
]

OPPORTUNITIES = [
    dict(id="triage", name="Loan document intake triage", owner="Personal Banking",
         risk="Low", readiness="Ready",
         problem="Personal lending files arrive as mixed packets — pay stubs, T4s, bank statements, void cheques, correspondence. Fulfilment officers spend the first 12–18 minutes of each file sorting and tagging before they can start adjudication.",
         value_desc="Auto-classify document type and route to the correct queue. Recover ~10 minutes per file across ~220k personal lending files/yr.",
         feasibility="Document corpus already in ECM. Class definitions are inconsistent across regions — needs a 2-week labelling sprint. Vendor + in-house both viable.",
         value="~$1.4M / yr", impact=4, confidence=4, effort=2),
    dict(id="callsum", name="Contact centre call summarization", owner="Contact Centre",
         risk="Low", readiness="Ready",
         problem="Retail banking agents spend 90–120 sec after each call typing wrap-up notes. AHT and note quality both suffer, and coaching pulls from inconsistent transcripts.",
         value_desc="Auto-draft a structured post-call note the agent edits. Recover ~2 min per call across ~600k calls/yr.",
         feasibility="Voice transcription already licensed. Integration into agent desktop and CRM is the main lift.",
         value="~$400K / yr", impact=3, confidence=4, effort=2),
    dict(id="memo", name="Commercial credit memo summarization", owner="Commercial Credit",
         risk="Medium", readiness="Needs discovery",
         problem="Commercial credit memos run 25–60 pages: borrower financials, industry context, covenant history, risk factors. Adjudicators read end-to-end to extract 10–15 key elements before a recommendation.",
         value_desc="Draft a structured memo summary with exception flags surfaced. Cut review time by ~30% on mid-market files.",
         feasibility="Extraction + RAG is well-understood. Adjudicator trust is the real gate — needs human-in-loop UI, audit trail, and a labelled eval set we don't have yet.",
         value="~30% faster review", impact=4, confidence=3, effort=3),
    dict(id="renewal", name="Mortgage renewal proactive outreach assistant", owner="Personal Banking",
         risk="Low", readiness="Ready",
         problem="Advisors handle renewal outreach in bulk with templated emails. Personalization is minimal, response rates are flat, and at-risk renewals get the same message as loyal ones.",
         value_desc="Draft a personalized renewal note per client — advisor reviews and sends. Lift response rate on the top-quartile churn-risk segment.",
         feasibility="CRM + rate + product data are readily available. Compliance review on outbound comms templates is the main gate.",
         value="~$650K / yr (retained NIM)", impact=3, confidence=3, effort=3),
    dict(id="earlywarn", name="Early-warning credit risk signal surfacing", owner="Commercial Credit",
         risk="Medium-High", readiness="Blocked",
         problem="Portfolio managers see distress signals late — by the time a watchlist trigger fires, options have narrowed. Soft signals live in unstructured docs, transactions, and news, and rarely get connected.",
         value_desc="Surface anomaly clusters (deposit velocity, covenant proximity, sector news, filing patterns) at the analyst's desktop weeks earlier.",
         feasibility="Data assembly is heavy and cross-system. Model influences credit decisions — this is a program with a governance workstream in parallel, not a POC.",
         value="~$3.2M / yr (loss avoided)", impact=5, confidence=2, effort=5),
]

RISK_PILL = {
    "Low": ("pill-low", "LOW RISK"),
    "Medium": ("pill-med", "MEDIUM RISK"),
    "Medium-High": ("pill-high", "MED-HIGH RISK"),
}
READY_PILL = {
    "Ready": ("pill-low", "READY"),
    "Needs discovery": ("pill-med", "NEEDS DISCOVERY"),
    "Blocked": ("pill-high", "BLOCKED"),
}

GOV_URL = "https://ai-ml-governance-app.streamlit.app"
LOVABLE_URL = "https://ai-enable-mahesh.lovable.app"

SECTIONS = ["Home", "Stakeholders", "Pipeline", "Scoring", "Deep Dive", "Patterns", "Roadmap"]

# ----------------------------------------------------------------------------
# SESSION STATE for interactive scoring
# ----------------------------------------------------------------------------
def init_scores():
    for o in OPPORTUNITIES:
        st.session_state.setdefault(f"impact_{o['id']}", o["impact"])
        st.session_state.setdefault(f"confidence_{o['id']}", o["confidence"])
        st.session_state.setdefault(f"effort_{o['id']}", o["effort"])

init_scores()

def reset_scores():
    for o in OPPORTUNITIES:
        st.session_state[f"impact_{o['id']}"] = o["impact"]
        st.session_state[f"confidence_{o['id']}"] = o["confidence"]
        st.session_state[f"effort_{o['id']}"] = o["effort"]

def current_score(o):
    i = st.session_state[f"impact_{o['id']}"]
    c = st.session_state[f"confidence_{o['id']}"]
    e = st.session_state[f"effort_{o['id']}"]
    return (i * c) / e

def score_bar(score, max_score=25.0):
    pct = min(100, max(2, (score / max_score) * 100))
    st.markdown(f"""
<div class="score-bar-bg"><div class="score-bar-fill" style="width:{pct}%;"></div></div>
""", unsafe_allow_html=True)

if "section" not in st.session_state:
    st.session_state.section = "Home"

# ----------------------------------------------------------------------------
# HEADER + NAV
# ----------------------------------------------------------------------------
st.markdown(f"""
<div class="eyebrow">AI BUSINESS ENABLEMENT · CASE STUDY</div>
<h1 style="margin-bottom:0.1rem;">Opportunity Pipeline</h1>
<div class="subhead">Personal & Commercial Banking · Northbridge Financial Group (illustrative)</div>
""", unsafe_allow_html=True)

nav_cols = st.columns(len(SECTIONS))
for i, s in enumerate(SECTIONS):
    with nav_cols[i]:
        active = st.session_state.section == s
        if active:
            st.markdown('<div class="nav-active">', unsafe_allow_html=True)
        if st.button(s, key=f"nav_{s}"):
            st.session_state.section = s
            st.rerun()
        if active:
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="hr">', unsafe_allow_html=True)
section = st.session_state.section

# ----------------------------------------------------------------------------
# HOME
# ----------------------------------------------------------------------------
if section == "Home":
    st.markdown('<div class="week-tag">ENGAGEMENT BRIEF · WEEKS 1–6</div>', unsafe_allow_html=True)
    st.markdown("## A quantified AI opportunity pipeline for Personal & Commercial Banking.")
    st.write(
        "I'm embedded as the AI Business Enablement lead partnering with the VPs of Personal "
        "Banking Lending Ops, Commercial Credit Risk, and the Retail Contact Centre at Northbridge "
        "Financial Group. Over a six-week discovery sprint I take the sub-segment from a wishlist "
        "of ideas to a scored, hypothesis-driven pipeline that a delivery team can pick up on Monday."
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-card"><div class="metric-value">5</div>'
                     '<div class="metric-caption">Opportunities surfaced<br>from 11 raw ideas</div></div>',
                     unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><div class="metric-value">≈ $5.6M/yr</div>'
                     '<div class="metric-caption">Illustrative annual value<br>stack-ranked, not summed</div></div>',
                     unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><div class="metric-value">3</div>'
                     '<div class="metric-caption">Ready today</div></div>', unsafe_allow_html=True)
    with c4:
        st.markdown('<div class="metric-card"><div class="metric-value">2</div>'
                     '<div class="metric-caption">Shipped as 3-week POCs in Now</div></div>',
                     unsafe_allow_html=True)

    with st.expander("About this artifact — fictional company, real methodology"):
        st.markdown("""
Northbridge Financial Group, its divisions, its VPs, the value estimates, and the specific
opportunities are invented for this case study. Nothing on this site is affiliated with any
real financial institution.

What **is** real: the shape of the discovery process, the ICE scoring model, the way I frame
a POC as "weeks not quarters", and the delivery-handoff notes. This is how I actually run the
first six weeks with a new business partner.

Every dollar figure is labelled an illustrative estimate. The scoring page is fully interactive
— adjust Impact, Confidence, and Effort for any opportunity and watch the rank reorder live.

**Built by** Mahesh Kumar · AI Product & Governance Leader
[LinkedIn](https://www.linkedin.com/in/maheshkumar3/) · mahesh.mahto@gmail.com
""")

    st.markdown('<div class="section-label">Read in this order</div>', unsafe_allow_html=True)
    order = [
        ("01", "Stakeholders", "Who I'm partnered with, and what they actually care about."),
        ("02", "Pipeline", "Five scored opportunities with quantified value hypotheses."),
        ("03", "Scoring", "Interactive ICE model — reweight and watch the stack reorder."),
        ("04", "Deep Dive", "Loan document intake triage taken to a one-page business case."),
        ("05", "Patterns", "Horizontal reuse across the enterprise."),
        ("06", "Roadmap", "Now / Next / Later program framing."),
    ]
    for num, name, desc in order:
        cols = st.columns([0.06, 0.94])
        with cols[0]:
            st.markdown(f"<span class='small-muted'>{num}</span>", unsafe_allow_html=True)
        with cols[1]:
            st.markdown(f"**{name}** — {desc}")

# ----------------------------------------------------------------------------
# STAKEHOLDERS
# ----------------------------------------------------------------------------
elif section == "Stakeholders":
    st.markdown('<div class="week-tag">WEEK 1–2 · DISCOVERY INTERVIEWS</div>', unsafe_allow_html=True)
    st.markdown("## What the three VPs actually want from me.")
    st.write("Before scoring anything, I need to hear the business in the room's language. These "
             "are the three partners I'm embedded with, what they measure themselves on, and — just "
             "as important — where they push back on AI.")

    for s in STAKEHOLDERS:
        st.markdown(f"""
<div class="card">
<div class="eyebrow">{s['role']}</div>
<h3 style="margin:0.1rem 0 0.3rem 0;">{s['name']}</h3>
<span class="small-muted">{s['reports']}</span><br><br>
<b>Priority this year</b><br>{s['priority']}
<div class="quote-block">&ldquo;{s['quote']}&rdquo;</div>
<b>Skeptical about</b><br><span class="small-muted">{s['worry']}</span>
</div>
""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">Working note</div>', unsafe_allow_html=True)
    st.write("The three pain quotes above did most of the work of generating the pipeline. Every "
             "opportunity on the next page traces back to one of them. If I can't map an idea to a "
             "sentence a VP actually said, it doesn't make the list.")

# ----------------------------------------------------------------------------
# PIPELINE
# ----------------------------------------------------------------------------
elif section == "Pipeline":
    st.markdown('<div class="week-tag">WEEK 3–4 · OPPORTUNITY FRAMING</div>', unsafe_allow_html=True)
    st.markdown("## Five opportunities, each traced to a stakeholder pain.")
    st.write("Each concept below started as a sentence one of the three VPs said out loud. The "
             "value hypothesis is illustrative — the point is not the dollar figure, it's the shape "
             "of the argument and whether the number is defensible.")
    st.caption("Sorted by default ICE score. Adjust weights on the Scoring page.")

    filter_choice = st.radio(
        "Filter by readiness", ["All", "Ready", "Needs discovery", "Blocked"],
        horizontal=True, label_visibility="collapsed",
    )

    ranked = sorted(OPPORTUNITIES, key=lambda o: current_score(o), reverse=True)
    for rank, o in enumerate(ranked, start=1):
        if filter_choice != "All" and o["readiness"] != filter_choice:
            continue
        risk_class, risk_text = RISK_PILL[o["risk"]]
        ready_class, ready_text = READY_PILL[o["readiness"]]
        st.markdown(f"""
<div class="card">
<div style="display:flex; justify-content:space-between; align-items:flex-start;">
  <div>
    <span class="rank-badge">{rank:02d}</span><b style="font-size:1.05rem;">{o['name']}</b>
    <div style="margin-top:0.3rem;">
      <span class="pill {risk_class}">{risk_text}</span>&nbsp;
      <span class="pill {ready_class}">{ready_text}</span>&nbsp;
      <span class="small-muted">{o['owner']}</span>
    </div>
  </div>
  <div style="text-align:right;">
    <div class="metric-value" style="font-size:1.5rem;">{current_score(o):.1f}</div>
    <div class="metric-caption">ICE score</div>
  </div>
</div>
<p style="margin-top:0.8rem;"><b>Problem</b> — {o['problem']}</p>
<p><b>Value</b> — {o['value_desc']}<br><span class="small-muted">{o['value']} · illustrative estimate</span></p>
<p><b>Feasibility</b> — <span class="small-muted">{o['feasibility']}</span></p>
</div>
""", unsafe_allow_html=True)

    st.markdown(
        '<p class="small-muted">Note — early-warning credit risk signal surfacing scores lower on '
        'ICE than its raw value would suggest, because effort is high and confidence is low. That\'s '
        'the model doing its job: flagging that this is a program conversation, not a POC.</p>',
        unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# SCORING — fully interactive, per-opportunity sliders
# ----------------------------------------------------------------------------
elif section == "Scoring":
    st.markdown('<div class="week-tag">WEEK 4 · PRIORITIZATION</div>', unsafe_allow_html=True)
    st.markdown("## The scoring model, out in the open.")
    st.write("ICE is a deliberate choice: it forces a partner conversation about the three variables "
             "I care about most. The formula is visible, the inputs are editable, and the rank "
             "updates live — so debates happen against a shared model instead of a shared opinion.")

    st.markdown(f"""
<div class="card">
<b>Formula</b> &nbsp; Score = ( Impact × Confidence ) ÷ Effort<br>
<span class="small-muted">Each input is 1–5. Impact = business value if it works. Confidence = how
sure we are the hypothesis holds. Effort = relative build + delivery effort. Effort in the
denominator is the whole point — it forces cheap-and-likely to beat expensive-and-heroic.
Range: 0.2 (worst) → 25.0 (best).</span>
</div>
""", unsafe_allow_html=True)

    left, right = st.columns([0.7, 0.3])
    with right:
        if st.button("Reset to baseline"):
            reset_scores()
            st.rerun()
    with left:
        st.write("**Drag any slider below.** The ranked list at the bottom reorders live — this is "
                  "exactly the working session I run with a VP in week 4.")

    st.markdown('<div class="section-label">Adjust</div>', unsafe_allow_html=True)
    for o in OPPORTUNITIES:
        st.markdown(f"**{o['name']}** &nbsp;<span class='small-muted'>{o['owner']}</span>", unsafe_allow_html=True)
        sc1, sc2, sc3, sc4 = st.columns([1, 1, 1, 0.6])
        with sc1:
            st.slider("Impact", 1, 5, key=f"impact_{o['id']}")
        with sc2:
            st.slider("Confidence", 1, 5, key=f"confidence_{o['id']}")
        with sc3:
            st.slider("Effort (lower = better)", 1, 5, key=f"effort_{o['id']}")
        with sc4:
            st.markdown(f"<div style='padding-top:1.7rem;'><span class='metric-value' style='font-size:1.4rem;'>"
                         f"{current_score(o):.1f}</span><div class='metric-caption'>ICE score</div></div>",
                         unsafe_allow_html=True)
        score_bar(current_score(o))
        st.markdown('<div class="hr"></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Live stack rank</div>', unsafe_allow_html=True)
    ranked = sorted(OPPORTUNITIES, key=lambda o: current_score(o), reverse=True)
    for rank, o in enumerate(ranked, start=1):
        st.markdown(f"""
<div class="card-tight">
<span class="rank-badge">{rank:02d}</span><b>{o['name']}</b>
<span style="float:right;" class="metric-value" style="font-size:1.1rem;">{current_score(o):.1f}</span>
</div>
""", unsafe_allow_html=True)

    st.caption("Rank changes are stored in your session only. Reset anytime.")

# ----------------------------------------------------------------------------
# DEEP DIVE
# ----------------------------------------------------------------------------
elif section == "Deep Dive":
    st.markdown('<div class="week-tag">WEEK 5 · BUSINESS CASE</div>', unsafe_allow_html=True)
    st.markdown("## Loan document intake triage — taken to a business case.")
    st.write("I'm choosing this one first because it's the cleanest example of the pipeline's "
              "logic: a real pain in Personal Banking Lending Ops, a defensible number, and a "
              "scope I can prove or kill inside three weeks. If it works, we scale it. If it "
              "doesn't, we've spent three weeks — not a quarter.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-card"><div class="metric-value">~$1.4M</div>'
                     '<div class="metric-caption">Recovered fulfilment time, PY1</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><div class="metric-value">3 weeks</div>'
                     '<div class="metric-caption">POC scope · not 3 months</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><div class="metric-value">72% F1</div>'
                     '<div class="metric-caption">Decision gate · top-6 document classes</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Problem & hypothesis</div>', unsafe_allow_html=True)
    st.write("Every personal lending file arrives as a mixed packet: pay stubs, T4s, bank "
              "statements, void cheques, credit bureau responses, correspondence. Today a "
              "fulfilment officer spends 12–18 minutes sorting and tagging before adjudicating. "
              "Across ~220k files/yr on personal lending, that's a meaningful floor on turnaround "
              "— and it's the least valuable thing an officer does.")
    st.write("A classifier over the top six document types can auto-tag and route with high enough "
              "precision that an officer only touches the residual. Even a conservative 60% "
              "deflection recovers ~9 min per file. At a loaded fulfilment cost of ~$58/hr, that's "
              "the ~$1.4M/yr headline — illustrative, but the shape holds under sensitivity.")

    st.markdown('<div class="section-label">Proposed approach</div>', unsafe_allow_html=True)
    st.markdown("""
1. Assemble a labelled corpus of ~4k documents from the last 12 months of funded files.
2. Fine-tune a small vision-language classifier; benchmark against a zero-shot baseline.
3. Wire into the intake queue behind a feature flag, officer override always available.
4. Human-in-the-loop review of low-confidence predictions feeds the next training round.
""")

    st.markdown('<div class="section-label">Success metric</div>', unsafe_allow_html=True)
    st.write("**Primary:** F1 ≥ 0.72 across the top six classes on a held-out set. **Secondary:** "
              "measurable reduction in time-from-submission-to-first-touch for files routed by the "
              "classifier vs. a matched control. If we hit F1 but not turnaround, the problem was "
              "workflow — not the model — and we know what to fix next.")

    st.markdown('<div class="section-label">POC framing plan — weeks, not quarters</div>', unsafe_allow_html=True)
    w1, w2, w3 = st.columns(3)
    with w1:
        st.markdown("""<div class="card"><b>Week 1 — Data & baseline</b><br><span class="small-muted">
Pull the corpus. Agree the six target classes with Lending Ops. Stand up a zero-shot baseline so
we know what "free" already gets us before we spend a dollar training anything.</span></div>""",
                     unsafe_allow_html=True)
    with w2:
        st.markdown("""<div class="card"><b>Week 2 — Model & evaluation</b><br><span class="small-muted">
Fine-tune. Build a held-out eval set with officer-adjudicated labels. Ship a confidence-calibrated
classifier behind an internal API.</span></div>""", unsafe_allow_html=True)
    with w3:
        st.markdown("""<div class="card"><b>Week 3 — Shadow & decide</b><br><span class="small-muted">
Run the classifier in shadow mode on live intake. Compare against officer tagging. Write the
go/no-go memo: production pilot, iterate, or shelve.</span></div>""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">What we\'ll know after three weeks</div>', unsafe_allow_html=True)
    st.write("Whether a classifier of this shape hits F1 ≥ 0.72 on our documents, what it costs to "
              "run per file at lending volume, and a defensible pilot design for the next 90 days. "
              "If any of the three is a \"no\", we don't scale it — and the sprint has still paid "
              "for itself in avoided commitment.")
    st.info("POC validates the hypothesis; a risk review gates production rollout before scale-up.")

    st.markdown('<div class="section-label">Delivery handoff notes</div>', unsafe_allow_html=True)
    st.markdown("""
- **From AI Solutions:** classifier training + eval harness + confidence calibration. Small model, on-prem inference target.
- **From Data Engineering:** tap on the ECM intake queue, labelled corpus assembly, PII redaction on the training set.
- **From Lending Ops:** named fulfilment officer reviewer pool (4 people, 2 hrs/wk) for shadow-mode adjudication.
- **From Risk / Compliance:** sign-off on data use for training; model-card requirements agreed up front.
- **From me:** weekly steering with Dana (VP Lending Ops), go/no-go memo authored end of week 3. Kill triggers: labels miss end of week 1, or the six classes get relitigated mid-sprint.
""")

# ----------------------------------------------------------------------------
# PATTERNS
# ----------------------------------------------------------------------------
elif section == "Patterns":
    st.markdown('<div class="week-tag">WEEK 5 · HORIZONTAL REUSE</div>', unsafe_allow_html=True)
    st.markdown("## Two primitives. Three divisions.")
    st.write("A Director's job isn't to hand delivery a stack of one-offs — it's to notice when "
              "the same primitive shows up in three different corners of the enterprise. Here are "
              "the two patterns from this sub-segment that clearly reappear elsewhere in Northbridge "
              "Financial Group.")

    st.markdown(f"""
<div class="card">
<div class="eyebrow">01 → INSURANCE · PRIMITIVE: DOCUMENT TRIAGE</div>
<span class="small-muted">Anchor use case: Loan document intake triage (Personal Banking)</span>
<h3 style="margin:0.3rem 0;">The same document-triage pattern applies to Insurance claims intake.</h3>
Comparable volume, comparable structure, comparable time savings. The classifier taxonomy
changes; the classifier, confidence gate, and human-in-loop workflow do not. A single reusable
triage service could serve both divisions on the same operational rhythm.
</div>
<div class="card">
<div class="eyebrow">02 → WEALTH MANAGEMENT · PRIMITIVE: STRUCTURED SUMMARIZATION</div>
<span class="small-muted">Anchor use case: Commercial credit memo summarization (Commercial Credit)</span>
<h3 style="margin:0.3rem 0;">The same summarization pattern applies to Wealth Management client onboarding document review.</h3>
Long, mixed-format packets. A trained reviewer extracting a fixed set of fields. Same
extraction + RAG shape, same human-in-loop UI, different content model and different sign-off
authority.
</div>
""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">What this unlocks</div>', unsafe_allow_html=True)
    st.write("Two shared services — a document-triage service and a structured-summarization "
              "service — owned by AI Solutions, consumed across Personal & Commercial Banking, "
              "Insurance, and Wealth Management. That's an argument for platform investment I can "
              "take to the CTO in month two, grounded in three concrete demand signals rather than "
              "a diagram.")

    st.markdown('<div class="section-label">What I resist</div>', unsafe_allow_html=True)
    st.write("Leading with the platform. If I show up in week one proposing a \"document AI "
              "platform\", none of the divisions care. If I show up in month three with working "
              "POCs in Banking and named follow-ons in Insurance and Wealth, the platform sells "
              "itself.")

# ----------------------------------------------------------------------------
# ROADMAP
# ----------------------------------------------------------------------------
elif section == "Roadmap":
    st.markdown('<div class="week-tag">WEEK 6 · PROGRAM FRAMING</div>', unsafe_allow_html=True)
    st.markdown("## Now, next, later — in one glance.")
    st.write("This is the single slide I hand the exec sponsor at the end of the sprint. Everything "
              "above collapses into three columns: what ships now, what's scoped for next quarter, "
              "and what's a real bet — sequenced honestly, not aspirationally.")

    now, nxt, later = st.columns(3)
    with now:
        st.markdown('<div class="eyebrow">SHIPS IN 6 WEEKS</div><h3>Now</h3>', unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Loan document intake triage</b><br>
<span class="small-muted">Personal Banking<br>3-week POC · F1 ≥ 0.72 decision gate<br>
Anchor. See deep dive.</span></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Contact centre call summaries</b><br>
<span class="small-muted">Contact Centre<br>3-week POC · shadow mode on 2 queues</span></div>""",
                     unsafe_allow_html=True)
    with nxt:
        st.markdown('<div class="eyebrow">NEXT QUARTER</div><h3>Next</h3>', unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Commercial credit memo summarization</b><br>
<span class="small-muted">Commercial Credit<br>Q-next · 8-week pilot with 6 adjudicators<br>
Depends on human-in-loop UI patterns from the intake POC.</span></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Mortgage renewal outreach assistant</b><br>
<span class="small-muted">Personal Banking<br>Q-next · compliance review on templates first<br>
Blocked on outbound-comms review — that's the real Q-next work.</span></div>""",
                     unsafe_allow_html=True)
    with later:
        st.markdown('<div class="eyebrow">BIGGER BETS</div><h3>Later</h3>', unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Early-warning credit risk signals</b><br>
<span class="small-muted">Commercial Credit / Risk<br>Program, not POC · governance workstream in parallel<br>
Right ambition, wrong tempo for weeks 1–6.</span></div>""", unsafe_allow_html=True)
        st.markdown("""<div class="card"><b>Shared triage + summarization services</b><br>
<span class="small-muted">AI Solutions<br>Emerges from Now + Next reuse, not built up-front</span></div>""",
                     unsafe_allow_html=True)

    st.markdown('<div class="section-label">Sequenced honestly</div>', unsafe_allow_html=True)
    st.write("The Now column earns the right to the Next column. Nothing moves left because a VP "
              "wants it to — it moves left when the prior column has produced evidence.")
    st.markdown('<div class="section-label">Small ships, then scale</div>', unsafe_allow_html=True)
    st.write("Two 3-week POCs before any 8-week pilot. If I can't fit an idea into three weeks of "
              "learning, I haven't framed it tightly enough yet.")
    st.markdown('<div class="section-label">Platform is emergent</div>', unsafe_allow_html=True)
    st.write("Shared triage + summarization services aren't in Now. They show up in Later because "
              "they're the compounding return on the first two POCs — not a prerequisite to them.")

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown('<hr class="hr">', unsafe_allow_html=True)
st.markdown(f"""
<p class="small-muted">
Case-study artifact · Fictional company & stakeholders · Methodology is real. Illustrative
estimates only — not actual figures. Risk tiering here follows the same framework used in my
<a href="{GOV_URL}" target="_blank">AI &amp; ML Governance Command Centre</a>. Also available as an
<a href="{LOVABLE_URL}" target="_blank">interactive Lovable build</a>.
</p>
""", unsafe_allow_html=True)
