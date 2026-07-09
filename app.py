import streamlit as st

st.set_page_config(
    page_title="Opportunity Pipeline — AI Business Enablement Case Study",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# STYLE — consulting-deck aesthetic: light, navy/slate, restrained gold accent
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
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
}}
.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 980px;
}}
#MainMenu, footer, header {{visibility: hidden;}}

h1, h2, h3 {{
    font-family: 'Source Serif 4', serif;
    color: {NAVY};
}}
.eyebrow {{
    text-transform: uppercase;
    letter-spacing: 0.12em;
    font-size: 0.72rem;
    font-weight: 700;
    color: {ACCENT};
    margin-bottom: 0.3rem;
}}
.subhead {{
    color: {SLATE};
    font-size: 0.95rem;
    font-style: italic;
}}
.hr {{
    border: none;
    border-top: 1px solid {BORDER};
    margin: 1.4rem 0;
}}
.card {{
    background: {LIGHT};
    border: 1px solid {BORDER};
    border-radius: 6px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 0.9rem;
}}
.metric-card {{
    background: {LIGHT};
    border: 1px solid {BORDER};
    border-radius: 6px;
    padding: 1.1rem 0.5rem;
    text-align: center;
}}
.metric-value {{
    font-family: 'Source Serif 4', serif;
    font-size: 2.0rem;
    font-weight: 700;
    color: {NAVY};
}}
.metric-caption {{
    color: {SLATE};
    font-size: 0.8rem;
    margin-top: 0.2rem;
}}
.quote-block {{
    border-left: 3px solid {ACCENT};
    padding: 0.5rem 0 0.5rem 1rem;
    font-style: italic;
    color: {SLATE};
    margin: 0.8rem 0;
}}
.section-label {{
    text-transform: uppercase;
    letter-spacing: 0.08em;
    font-size: 0.75rem;
    font-weight: 700;
    color: {NAVY};
    margin-top: 1.4rem;
    margin-bottom: 0.4rem;
}}
.pill {{
    display: inline-block;
    padding: 0.15rem 0.6rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    color: white;
}}
.pill-low {{ background: {GREEN}; }}
.pill-med {{ background: {AMBER}; }}
.pill-high {{ background: {RED}; }}
.small-muted {{
    color: #8a8f98;
    font-size: 0.78rem;
    font-style: italic;
}}
div.stButton > button {{
    width: 100%;
    border-radius: 4px;
    border: 1px solid {BORDER};
    background: white;
    color: {SLATE};
    font-weight: 600;
    font-size: 0.85rem;
    padding: 0.5rem 0.3rem;
}}
div.stButton > button:hover {{
    border-color: {NAVY};
    color: {NAVY};
}}
.nav-active button {{
    background: {NAVY} !important;
    color: white !important;
    border-color: {NAVY} !important;
}}
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------------
STAKEHOLDERS = [
    dict(name="Dana", role="VP, Personal Banking Lending Ops",
         priority="Reduce loan processing turnaround time without adding headcount.",
         quote="I don't need a model that decides anything. I need the right document in front of the right person faster.",
         worry="Worried about AI making credit-adjacent decisions without a human check."),
    dict(name="Marc", role="VP, Commercial Credit Risk",
         priority="Faster, more consistent credit memo review across deal sizes.",
         quote="Two analysts reading the same file shouldn't produce two different summaries.",
         worry="Skeptical about model consistency across deal complexity."),
    dict(name="Priya", role="VP, Contact Centre (Retail)",
         priority="Reduce average handle time without hurting customer experience.",
         quote="If it saves five minutes but makes the call feel like a form, I don't want it.",
         worry="Worried about losing the human feel in sensitive calls like disputes or denials."),
]

OPPORTUNITIES = [
    dict(id="triage", name="Loan document intake triage",
         problem="Manual sorting of personal lending documents across 5 intake channels.",
         value="$1.2M/yr", value_label="illustrative processing time saved",
         impact=4, confidence=4, effort=2, risk="Low",
         readiness="Ready"),
    dict(id="memo", name="Commercial credit memo summarization",
         problem="Underwriters manually condense borrower financials for every submission.",
         value="30%", value_label="faster submission review (est.)",
         impact=4, confidence=3, effort=3, risk="Medium",
         readiness="Needs discovery"),
    dict(id="callsum", name="Contact centre call summarization",
         problem="Reps manually draft post-call notes after every retail banking call.",
         value="$400K/yr", value_label="illustrative time saved",
         impact=3, confidence=4, effort=2, risk="Low",
         readiness="Ready"),
    dict(id="earlywarn", name="Early-warning credit risk signal surfacing",
         problem="Distress patterns in commercial accounts surface too late for proactive action.",
         value="$800K/yr", value_label="illustrative earlier-detection value",
         impact=5, confidence=2, effort=4, risk="Medium-High",
         readiness="Blocked (data access)"),
    dict(id="renewal", name="Mortgage renewal proactive outreach",
         problem="Renewal outreach is generic and manually triggered, not personalized.",
         value="15%", value_label="uplift in early renewal engagement (est.)",
         impact=3, confidence=3, effort=2, risk="Low",
         readiness="Ready"),
]

RISK_PILL = {
    "Low": ("pill-low", "LOW"),
    "Medium": ("pill-med", "MEDIUM"),
    "Medium-High": ("pill-high", "MED-HIGH"),
}

GOV_URL = "https://ai-ml-governance-app.streamlit.app"

SECTIONS = ["Home", "Stakeholders", "Pipeline", "Scoring", "Deep Dive", "Patterns", "Roadmap"]

# ----------------------------------------------------------------------------
# NAV
# ----------------------------------------------------------------------------
if "section" not in st.session_state:
    st.session_state.section = "Home"

st.markdown(f"""
<div class="eyebrow">AI BUSINESS ENABLEMENT · CASE STUDY</div>
<h1 style="margin-bottom:0.1rem;">Opportunity Pipeline</h1>
<div class="subhead">Personal & Commercial Banking · Northbridge Financial Group (illustrative)</div>
""", unsafe_allow_html=True)

nav_cols = st.columns(len(SECTIONS))
for i, s in enumerate(SECTIONS):
    with nav_cols[i]:
        if st.session_state.section == s:
            st.markdown('<div class="nav-active">', unsafe_allow_html=True)
        if st.button(s, key=f"nav_{s}"):
            st.session_state.section = s
        if st.session_state.section == s:
            st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="hr">', unsafe_allow_html=True)

section = st.session_state.section

# ----------------------------------------------------------------------------
# HOME
# ----------------------------------------------------------------------------
if section == "Home":
    st.markdown("""
An AI Business Enablement lead partners with three business leaders across
Personal & Commercial Banking over a six-week discovery sprint — sourcing,
sizing, and staging AI opportunities into a pipeline ready for delivery intake.
This artifact walks through that process end to end.
""")

    with st.expander("About this artifact"):
        st.markdown("""
**Northbridge Financial Group** and its stakeholders are fictional. The
opportunities, quantified value hypotheses, and scoring are illustrative.

The methodology — stakeholder-sourced problem framing, ICE-scored prioritization,
a business case for the flagship opportunity, and a Now/Next/Later roadmap — is
the same approach I'd bring to a real sub-segment.

**Built by** Mahesh Kumar · AI Product & Governance Leader
[LinkedIn](#) · [GitHub](#) · [Contact](#)
""")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-card"><div class="metric-value">5</div>'
                     '<div class="metric-caption">Opportunities scoped this sprint</div></div>',
                     unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><div class="metric-value">$5.6M</div>'
                     '<div class="metric-caption">Illustrative combined value hypothesis</div></div>',
                     unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><div class="metric-value">3 wks</div>'
                     '<div class="metric-caption">Flagship POC timeline</div></div>',
                     unsafe_allow_html=True)

    st.markdown('<div class="section-label">Read in this order</div>', unsafe_allow_html=True)
    order = [
        ("Stakeholders", "Three VP personas — priorities, pain points, and what they're skeptical about."),
        ("Pipeline", "Five opportunities sourced from those conversations, each with a quantified value hypothesis and risk tier."),
        ("Scoring", "An adjustable ICE model — impact, confidence, effort — that stack-ranks the pipeline live."),
        ("Deep Dive", "The flagship opportunity taken to a one-page business case and a 3-week POC plan."),
        ("Patterns", "Where this same opportunity shape shows up in other divisions."),
        ("Roadmap", "A Now / Next / Later view — what ships, what's queued, what's a bigger bet."),
    ]
    for name, desc in order:
        st.markdown(f"**{name}** — {desc}")

# ----------------------------------------------------------------------------
# STAKEHOLDERS
# ----------------------------------------------------------------------------
elif section == "Stakeholders":
    st.markdown('<div class="section-label">Who I sat with</div>', unsafe_allow_html=True)
    st.write("Three business leaders, three different definitions of success. If an idea "
             "doesn't map to a sentence one of them actually said, it doesn't make the pipeline.")

    for s in STAKEHOLDERS:
        st.markdown(f"""
<div class="card">
<b>{s['name']}</b> — {s['role']}<br>
<span class="small-muted">Priority: {s['priority']}</span>
<div class="quote-block">&ldquo;{s['quote']}&rdquo;</div>
<span class="small-muted">Skeptical about: {s['worry']}</span>
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# PIPELINE
# ----------------------------------------------------------------------------
elif section == "Pipeline":
    st.markdown('<div class="section-label">Five opportunities, sourced and sized</div>', unsafe_allow_html=True)
    st.write("Each opportunity below traces back to a specific stakeholder conversation, "
             "with an illustrative value hypothesis and a governance risk tier.")

    for o in OPPORTUNITIES:
        pill_class, pill_text = RISK_PILL[o["risk"]]
        st.markdown(f"""
<div class="card">
<div style="display:flex; justify-content:space-between; align-items:center;">
<b>{o['name']}</b>
<span class="pill {pill_class}">{pill_text} RISK</span>
</div>
<span class="small-muted">{o['problem']}</span><br><br>
<span class="metric-value" style="font-size:1.3rem;">{o['value']}</span>
<span class="small-muted"> — {o['value_label']}</span><br>
<span class="small-muted">Readiness: {o['readiness']}</span>
</div>
""", unsafe_allow_html=True)

    st.markdown(
        '<p class="small-muted">Note on early-warning credit risk signal surfacing: this one flags '
        'Medium-High risk because the model influences investigation decisions, not just document '
        'routing — that\'s the system doing its job. Flagging it here means it\'s a program conversation, '
        'not a quick POC.</p>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# SCORING
# ----------------------------------------------------------------------------
elif section == "Scoring":
    st.markdown('<div class="section-label">ICE scoring — adjust the weights, watch it re-rank</div>', unsafe_allow_html=True)
    st.markdown("**Score = (Impact × Confidence) / Effort** — each factor scored 1–5. "
                "Move the sliders to see how the stack rank shifts under different assumptions.")

    wc1, wc2, wc3 = st.columns(3)
    with wc1:
        w_impact = st.slider("Weight: Impact", 0.5, 2.0, 1.0, 0.1)
    with wc2:
        w_conf = st.slider("Weight: Confidence", 0.5, 2.0, 1.0, 0.1)
    with wc3:
        w_effort = st.slider("Weight: Effort (penalty)", 0.5, 2.0, 1.0, 0.1)

    scored = []
    for o in OPPORTUNITIES:
        score = (o["impact"] * w_impact * o["confidence"] * w_conf) / (o["effort"] * w_effort)
        scored.append((score, o))
    scored.sort(key=lambda x: x[0], reverse=True)

    for rank, (score, o) in enumerate(scored, start=1):
        st.markdown(f"""
<div class="card">
<div style="display:flex; justify-content:space-between; align-items:center;">
<b>#{rank} — {o['name']}</b>
<span class="metric-value" style="font-size:1.2rem;">{score:.1f}</span>
</div>
<span class="small-muted">Impact {o['impact']} · Confidence {o['confidence']} · Effort {o['effort']}</span>
</div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# DEEP DIVE
# ----------------------------------------------------------------------------
elif section == "Deep Dive":
    st.markdown('<div class="eyebrow">FLAGSHIP OPPORTUNITY</div>', unsafe_allow_html=True)
    st.markdown("## Loan Document Intake Triage")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="metric-card"><div class="metric-value">$1.2M/yr</div>'
                     '<div class="metric-caption">Illustrative time saved</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-card"><div class="metric-value">3 weeks</div>'
                     '<div class="metric-caption">POC to first result</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-card"><div class="metric-value">Low</div>'
                     '<div class="metric-caption">Governance risk tier</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">The problem</div>', unsafe_allow_html=True)
    st.write("Loan documents arrive through five channels — branch, broker, online, mail, fax — "
             "and are manually sorted before processing begins. This is a triage problem, not a "
             "decisioning problem, which is exactly why it clears a governance bar quickly.")

    st.markdown('<div class="quote-block">&ldquo;I don\'t need a model that decides anything. I need the '
                'right document in front of the right person faster.&rdquo; — Dana, VP Personal Banking '
                'Lending Ops</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">POC plan — 3 weeks, not a quarter</div>', unsafe_allow_html=True)
    st.markdown("""
**Week 1** — pull a historical document sample, confirm classification categories with ops.
**Week 2** — build and test the classifier against the historical sample.
**Week 3** — pilot on one live, low-volume channel; measure time saved and error rate.

**What we'll know after 3 weeks:** whether classification accuracy is high enough to reduce
manual sorting time without increasing misrouted documents — the one question that determines
whether this scales.
""")

    st.markdown('<div class="section-label">Governance</div>', unsafe_allow_html=True)
    st.write("Risk tier: Low. The model classifies and routes — it does not make or influence a "
             "credit decision. A human reviews every low-confidence case. POC validates the "
             "hypothesis; a risk review gates production rollout before scale-up.")

    st.markdown('<div class="section-label">Delivery handoff</div>', unsafe_allow_html=True)
    st.write("What an AI Solutions team needs to pick this up: the historical document sample, "
             "the confirmed classification taxonomy, and the kill criteria — if week 2 accuracy "
             "comes in below the manual-sort baseline, the POC stops there rather than proceeding "
             "to a live pilot.")

# ----------------------------------------------------------------------------
# PATTERNS
# ----------------------------------------------------------------------------
elif section == "Patterns":
    st.markdown('<div class="section-label">Where else this shape shows up</div>', unsafe_allow_html=True)
    st.write("Part of this role is cross-vertical pattern recognition — noticing when a solution "
             "shape from one division is reusable in another, rather than re-discovering it from scratch.")

    st.markdown("""
<div class="card">
<b>Insurance — Claims intake</b><br>
<span class="small-muted">The same document-triage pattern applies to claims documents —
comparable volume, comparable structure, comparable time savings.</span>
</div>
<div class="card">
<b>Wealth Management — Client onboarding</b><br>
<span class="small-muted">The same summarization pattern applies to onboarding document review —
condensing lengthy client files for advisor sign-off.</span>
</div>
""", unsafe_allow_html=True)

    st.markdown('<div class="section-label">What I resist</div>', unsafe_allow_html=True)
    st.write("The temptation here is to propose a single enterprise-wide \"document AI platform\" "
             "on day one. Nobody asked for that. If I show up in week one pitching a platform, "
             "none of the divisions care — they care about their own queue. The platform, if there "
             "is one, gets earned after three separate teams have each seen their own version work.")

# ----------------------------------------------------------------------------
# ROADMAP
# ----------------------------------------------------------------------------
elif section == "Roadmap":
    st.markdown('<div class="section-label">Now / Next / Later</div>', unsafe_allow_html=True)
    st.write("The Now column earns the right to the Next column. Nothing moves left because a "
             "VP wants it to — it moves left because the prior column produced evidence.")

    now, nxt, later = st.columns(3)
    with now:
        st.markdown("**NOW — 3-week POC**")
        st.markdown('<div class="card">Loan document intake triage</div>', unsafe_allow_html=True)
    with nxt:
        st.markdown("**NEXT — quarter-scoped**")
        st.markdown('<div class="card">Commercial credit memo summarization</div>', unsafe_allow_html=True)
        st.markdown('<div class="card">Contact centre call summarization</div>', unsafe_allow_html=True)
        st.markdown('<div class="card">Mortgage renewal outreach assistant</div>', unsafe_allow_html=True)
    with later:
        st.markdown("**LATER — bigger bet**")
        st.markdown('<div class="card">Early-warning credit risk signal surfacing '
                     '<span class="small-muted">(needs data access + program-level review)</span></div>',
                     unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown('<hr class="hr">', unsafe_allow_html=True)
st.markdown(f"""
<p class="small-muted">
This is a fictional case study prepared for portfolio purposes. Company, stakeholders, and
figures are illustrative. Risk tiering here follows the same framework used in my
<a href="{GOV_URL}" target="_blank">AI &amp; ML Governance Command Centre</a>.
</p>
""", unsafe_allow_html=True)
