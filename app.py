"""
Northbridge Financial — AI Opportunity Pipeline
A Streamlit port of the case-study web app.

Run with:
    pip install streamlit pandas
    streamlit run app.py

Single-file, no external assets. Mirrors the seven views of the site:
Engagement · Stakeholders · Pipeline · Scoring · Deep Dive · Patterns · Roadmap
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Literal

import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------------
# Page config + palette (RBC-nod: deep navy + muted gold)
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Northbridge — AI Opportunity Pipeline",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#00205B"
GOLD = "#C8A63A"
INK = "#1F2937"
MUTED = "#5B6472"
RULE = "#D6D3CE"
PAPER = "#FAF8F3"
READY = "#2E6B44"        # darkened from #3E8E5A — 4.02:1 failed WCAG AA (4.5:1) on white; now 6.36:1
DISCOVERY = "#8C6416"    # darkened from #C79A2E — 2.60:1 failed badly; now 5.32:1
BLOCKED = "#A8402D"      # darkened from #C0533F — 4.62:1 passed but thin margin; now 6.11:1

st.markdown(
    f"""
    <style>
      .stApp {{ background: {PAPER}; }}
      h1, h2, h3, h4 {{ color: {NAVY}; font-family: Georgia, 'Times New Roman', serif; font-weight: 500; }}
      p, li, div, span {{ color: {INK}; }}
      .eyebrow {{
        font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        font-size: 0.72rem; letter-spacing: 0.14em; text-transform: uppercase;
        color: {MUTED}; margin-bottom: 0.25rem;
      }}
      .lede {{ font-size: 1.05rem; color: {INK}; line-height: 1.55; max-width: 46rem; }}
      .card {{
        border: 1px solid {RULE}; background: white; border-radius: 6px;
        padding: 1.25rem 1.25rem; margin-bottom: 0.75rem;
      }}
      .card-gold {{ border-top: 2px solid {GOLD}; }}
      .stat-value {{ font-family: Georgia, serif; font-size: 2.4rem; color: {NAVY}; line-height: 1; }}
      .stat-sub   {{ color: {MUTED}; font-size: 0.85rem; margin-top: 0.4rem; }}
      .quote {{
        border-left: 3px solid {NAVY}; padding-left: 1rem;
        font-family: Georgia, serif; font-size: 1.05rem; color: {NAVY};
        line-height: 1.4; margin: 0.5rem 0;
      }}
      .pill {{
        display: inline-block; padding: 2px 10px; border-radius: 999px;
        font-size: 0.72rem; font-family: ui-monospace, monospace;
        text-transform: uppercase; letter-spacing: 0.08em;
        border: 1px solid {RULE};
      }}
      .rule-line {{ border-top: 1px solid {RULE}; padding-top: 1rem; margin-top: 1rem; }}
      .num {{ font-family: Georgia, serif; color: {NAVY}; }}
      .footer-note {{ color: {MUTED}; font-size: 0.85rem; font-style: italic; }}
      section[data-testid="stSidebar"] {{ background: white; border-right: 1px solid {RULE}; }}
    </style>
    """,
    unsafe_allow_html=True,
)


def header(eyebrow: str, title: str, lede: str) -> None:
    st.markdown(f'<div class="eyebrow">{eyebrow}</div>', unsafe_allow_html=True)
    st.markdown(f"# {title}")
    st.markdown(f'<p class="lede">{lede}</p>', unsafe_allow_html=True)
    st.markdown("---")


# Maps each page to its place in the 6-week narrative, so a reader always
# knows where they are in the story arc, not just which page is open.
WEEK_MAP = {
    "Engagement": 0,
    "Stakeholders": 1,
    "Pipeline": 3,
    "Scoring": 4,
    "Deep Dive": 5,
    "Patterns": 5,
    "Roadmap": 6,
}


def progress_stepper(current_page: str) -> None:
    step = WEEK_MAP.get(current_page, 0)
    labels = ["Start", "Wk 1-2", "Wk 3", "Wk 4", "Wk 4", "Wk 5", "Wk 6"]
    dots = ""
    for i in range(7):
        filled = i <= step
        color = NAVY if filled else RULE
        size = "10px" if i == step else "7px"
        ring = "box-shadow:0 0 0 3px rgba(0,32,91,0.15);" if i == step else ""
        dots += (
            '<div style="display:flex;flex-direction:column;align-items:center;flex:1;">'
            f'<div style="height:{size};width:{size};border-radius:50%;background:{color};{ring}"></div>'
            '</div>'
        )
    st.sidebar.markdown(
        f"""
        <div style="margin: 0.5rem 0 0.75rem;">
          <div style="display:flex;align-items:center;gap:2px;">{dots}</div>
          <div style="font-family:ui-monospace,monospace;font-size:0.65rem;color:{MUTED};
                      text-align:center;margin-top:0.35rem;letter-spacing:0.05em;">
            {labels[step]} of 6
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def stat_card(label: str, value: str, sub: str) -> str:
    return (
        f'<div class="card card-gold">'
        f'<div class="eyebrow">{label}</div>'
        f'<div class="stat-value">{value}</div>'
        f'<div class="stat-sub">{sub}</div>'
        f"</div>"
    )


# ---------------------------------------------------------------------------
# Data model (mirrors src/lib/opportunities.ts)
# ---------------------------------------------------------------------------

Readiness = Literal["Ready", "Needs discovery", "Blocked"]
RiskTier = Literal["Low", "Medium", "Medium-High", "High"]


@dataclass
class Opportunity:
    id: str
    title: str
    owner: str
    problem: str
    value_hypothesis: str
    value_number: str
    feasibility: str
    feasibility_rating: str
    readiness: Readiness
    risk_tier: RiskTier
    impact: int
    confidence: int
    effort: int
    readiness_note: str = ""


OPPORTUNITIES: list[Opportunity] = [
    Opportunity(
        id="loan-intake-triage",
        title="Loan document intake triage",
        owner="Personal Banking",
        problem=(
            "Personal lending files arrive as mixed packets — pay stubs, T4s, bank statements, void cheques, "
            "correspondence. Fulfilment officers spend the first 12–18 minutes of each file sorting and tagging "
            "before they can start adjudication."
        ),
        value_hypothesis=(
            "Auto-classify document type and route to the correct queue. Recover ~10 minutes per file across "
            "~220k personal lending files/yr."
        ),
        value_number="~$1.4M / yr",
        feasibility=(
            "Document corpus already in ECM. Class definitions are inconsistent across regions — needs a "
            "2-week labelling sprint. Vendor + in-house both viable."
        ),
        feasibility_rating="High",
        readiness="Ready",
        risk_tier="Low",
        impact=4, confidence=4, effort=2,
    ),
    Opportunity(
        id="credit-memo-summarization",
        title="Commercial credit memo summarization",
        owner="Commercial Credit",
        problem=(
            "Commercial credit memos run 25–60 pages: borrower financials, industry context, covenant history, "
            "risk factors. Adjudicators read end-to-end to extract 10–15 key elements before a recommendation."
        ),
        value_hypothesis=(
            "Draft a structured memo summary with exception flags surfaced. Cut review time by ~30% on "
            "mid-market files."
        ),
        value_number="~30% faster review",
        feasibility=(
            "Extraction + RAG is well-understood. Adjudicator trust is the real gate — needs human-in-loop UI, "
            "audit trail, and a labelled eval set we don't have yet."
        ),
        feasibility_rating="Medium",
        readiness="Needs discovery",
        readiness_note="Eval set + human-in-loop UX unresolved.",
        risk_tier="Medium",
        impact=4, confidence=3, effort=3,
    ),
    Opportunity(
        id="call-summaries",
        title="Contact centre call summarization",
        owner="Contact Centre",
        problem=(
            "Retail banking agents spend 90–120 sec after each call typing wrap-up notes. AHT and note quality "
            "both suffer, and coaching pulls from inconsistent transcripts."
        ),
        value_hypothesis=(
            "Auto-draft a structured post-call note the agent edits. Recover ~2 min per call across ~600k calls/yr."
        ),
        value_number="~$400K / yr",
        feasibility=(
            "Voice transcription already licensed. Integration into agent desktop and CRM is the main lift."
        ),
        feasibility_rating="High",
        readiness="Ready",
        risk_tier="Low",
        impact=3, confidence=4, effort=2,
    ),
    Opportunity(
        id="early-warning-credit",
        title="Early-warning credit risk signal surfacing",
        owner="Commercial Credit",
        problem=(
            "Portfolio managers see distress signals late — by the time a watchlist trigger fires, options have "
            "narrowed. Soft signals live in unstructured docs, transactions, and news, and rarely get connected."
        ),
        value_hypothesis=(
            "Surface anomaly clusters (deposit velocity, covenant proximity, sector news, filing patterns) at "
            "the analyst's desktop weeks earlier."
        ),
        value_number="~$3.2M / yr (loss avoided)",
        feasibility=(
            "Data assembly is heavy and cross-system. Model influences credit decisions — this is a program with "
            "a governance workstream in parallel, not a POC."
        ),
        feasibility_rating="Low-Medium",
        readiness="Blocked",
        readiness_note="Blocked on cross-system data access + risk sign-off.",
        risk_tier="Medium-High",
        impact=5, confidence=2, effort=5,
    ),
    Opportunity(
        id="mortgage-renewal-outreach",
        title="Mortgage renewal proactive outreach assistant",
        owner="Personal Banking",
        problem=(
            "Advisors handle renewal outreach in bulk with templated emails. Personalization is minimal, response "
            "rates are flat, and at-risk renewals get the same message as loyal ones."
        ),
        value_hypothesis=(
            "Draft a personalized renewal note per client — advisor reviews and sends. Lift response rate on the "
            "top-quartile churn-risk segment."
        ),
        value_number="~$650K / yr (retained NIM)",
        feasibility=(
            "CRM + rate + product data are readily available. Compliance review on outbound comms templates is "
            "the main gate."
        ),
        feasibility_rating="Medium",
        readiness="Ready",
        risk_tier="Low",
        impact=3, confidence=3, effort=3,
    ),
]


def score(impact: int, confidence: int, effort: int) -> float:
    return round((impact * confidence) / max(effort, 1) * 10) / 10


READINESS_COLOR = {"Ready": READY, "Needs discovery": DISCOVERY, "Blocked": BLOCKED}


def readiness_pill(r: str) -> str:
    c = READINESS_COLOR.get(r, MUTED)
    return f'<span class="pill" style="border-color:{c};color:{c};">● {r}</span>'


def risk_pill(r: str) -> str:
    return f'<span class="pill" style="color:{MUTED};">Risk · {r}</span>'


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def page_engagement() -> None:
    header(
        "Engagement Brief · Weeks 1–6",
        "A quantified AI opportunity pipeline for Personal & Commercial Banking.",
        "I'm embedded as the AI Business Enablement lead partnering with the VPs of Personal Banking Lending "
        "Ops, Commercial Credit Risk, and the Retail Contact Centre at Northbridge Financial Group. Over a "
        "six-week discovery sprint I take the sub-segment from a wishlist of ideas to a scored, "
        "hypothesis-driven pipeline that a delivery team can pick up on Monday.",
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(stat_card("Opportunities surfaced", str(len(OPPORTUNITIES)), "from 11 raw ideas"), unsafe_allow_html=True)
    with c2:
        st.markdown(stat_card("Illustrative annual value", "≈ $5.6M / yr", "stack-ranked, not summed"), unsafe_allow_html=True)
    with c3:
        st.markdown(stat_card("Ready today", "3", "two shipped as 3-week POCs in Now"), unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="eyebrow">About this artifact</div>', unsafe_allow_html=True)
    st.markdown("## Fictional company. Real methodology.")
    st.markdown(
        "Northbridge Financial Group, its divisions, its VPs, the value estimates, and the specific opportunities "
        "are invented for this case study. Nothing here is affiliated with any real financial institution."
    )
    st.markdown(
        "What *is* real: the shape of the discovery process, the ICE scoring model, the way I frame a POC as "
        "\"weeks not quarters\", and the delivery-handoff notes. This is how I actually run the first six weeks "
        "with a new business partner."
    )
    st.caption(
        "Every dollar figure is labelled `illustrative estimate`. The scoring model on the Scoring page is "
        "interactive — adjust the sliders and watch the rank reorder."
    )

    st.markdown('<div class="rule-line"></div>', unsafe_allow_html=True)
    left, right = st.columns([2, 1])
    with left:
        st.markdown('<div class="eyebrow">Byline</div>', unsafe_allow_html=True)
        st.markdown("### An AI Business Enablement case study by Mahesh Kumar")
        st.caption("I lead AI opportunity discovery and delivery handoff for financial-services business partners.")
        st.markdown(
            '<div class="quote">This is a methodology artifact. The real engagements it\'s modelled on are '
            "covered in my résumé and available to discuss under NDA.</div>",
            unsafe_allow_html=True,
        )
    with right:
        st.markdown('<div class="eyebrow">Get in touch</div>', unsafe_allow_html=True)
        st.markdown("[mahesh.mahto@gmail.com](mailto:mahesh.mahto@gmail.com)")
        st.markdown("[linkedin.com/in/maheshkumar3](https://www.linkedin.com/in/maheshkumar3/)")


def page_stakeholders() -> None:
    header(
        "Week 1–2 · Discovery Interviews",
        "What the three VPs actually want from me.",
        "Before scoring anything, I need to hear the business in the room's language. These are the three "
        "partners I'm embedded with, what they measure themselves on, and — just as important — where they push "
        "back on AI.",
    )

    people = [
        dict(
            vp="VP, Personal Banking Lending Ops",
            name="Dana Whitcomb",
            fn="Owns fulfilment and adjudication for personal lending. Reports into COO, Personal Banking.",
            priority="Reduce loan processing turnaround time by 20% without adding headcount.",
            pain="\"My fulfilment officers spend the first 15 minutes of every file figuring out what they're even looking at. That's not adjudication — that's mailroom work.\"",
            skeptical="Anything AI-driven that touches credit decisions. She wants AI in the pre- and post-decision workflow, not making the call.",
        ),
        dict(
            vp="VP, Commercial Credit Risk",
            name="Marc Levasseur",
            fn="Adjudication authority for mid-market commercial credit. Reports into Chief Risk Officer.",
            priority="Faster, more consistent credit memo review; hold or improve loss rates.",
            pain="\"A 45-page memo lands on an adjudicator's desk. Two hours later they've pulled twelve fields. That's the whole job — reading.\"",
            skeptical="Model consistency across deal sizes. A summary that's crisp on a $2M file and vague on a $25M file is worse than no summary at all.",
        ),
        dict(
            vp="VP, Contact Centre (Retail)",
            name="Priya Ranganathan",
            fn="Retail banking contact centre and digital service. Reports into Chief Customer Officer.",
            priority="Reduce AHT without hurting CX or first-contact resolution.",
            pain="\"Our agents spend two minutes wrapping every call. On a denial or a dispute, the last thing I want is a bot-sounding note in the file.\"",
            skeptical="Losing the human feel in sensitive calls. She'd rather draft nothing on a denial than draft the wrong tone.",
        ),
    ]

    cols = st.columns(3)
    for col, p in zip(cols, people):
        with col:
            st.markdown(
                f"""
                <div class="card">
                  <div class="eyebrow">{p['vp']}</div>
                  <h3 style="margin:0.15rem 0 0.1rem;">{p['name']}</h3>
                  <div style="color:{MUTED};font-size:0.85rem;margin-bottom:1rem;">{p['fn']}</div>
                  <div class="eyebrow">Priority this year</div>
                  <div style="margin-bottom:0.75rem;">{p['priority']}</div>
                  <div class="eyebrow">Stated pain</div>
                  <div class="quote">{p['pain']}</div>
                  <div class="eyebrow" style="margin-top:0.75rem;">Skeptical about</div>
                  <div>{p['skeptical']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(
        f"""
        <div class="card" style="background:#F1EEE7;max-width:48rem;">
          <div class="eyebrow">Working note</div>
          <p>The three pain quotes above did most of the work of generating the pipeline. Every opportunity on
          the next page traces back to one of them. If I can't map an idea to a sentence a VP actually said, it
          doesn't make the list.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_pipeline() -> None:
    header(
        "Week 3–4 · Opportunity Framing",
        "Five opportunities, each traced to a stakeholder pain.",
        "Each concept below started as a sentence one of the three VPs said out loud. The value hypothesis is "
        "illustrative — the point is not the dollar figure, it's the shape of the argument and whether the "
        "number is defensible.",
    )

    st.caption("Sorted by default ICE score. Adjust weights on the Scoring page.")

    ranked = sorted(
        OPPORTUNITIES,
        key=lambda o: score(o.impact, o.confidence, o.effort),
        reverse=True,
    )

    for i, o in enumerate(ranked, start=1):
        s = score(o.impact, o.confidence, o.effort)
        st.markdown(
            f"""
            <div class="card">
              <div style="display:flex;justify-content:space-between;gap:1rem;align-items:baseline;flex-wrap:wrap;">
                <div>
                  <span class="num" style="color:{MUTED};margin-right:0.5rem;" aria-hidden="true">{i:02d}</span>
                  <h4 style="display:inline;font-family:Georgia,serif;font-size:1.25rem;color:{NAVY};font-weight:500;margin:0;">{o.title}</h4>
                  &nbsp; {risk_pill(o.risk_tier)} &nbsp; {readiness_pill(o.readiness)}
                </div>
                <div style="text-align:right;">
                  <div class="num" style="font-size:1.5rem;">{o.value_number}</div>
                  <div style="font-family:ui-monospace,monospace;font-size:0.65rem;text-transform:uppercase;
                              letter-spacing:0.14em;color:{MUTED};">illustrative estimate · ICE {s}</div>
                </div>
              </div>
              <div style="color:{MUTED};margin-top:0.5rem;max-width:50rem;">{o.problem}</div>
              <div style="margin-top:0.75rem;"><span class="eyebrow">Value</span> {o.value_hypothesis}</div>
              <div style="margin-top:0.35rem;"><span class="eyebrow">Feasibility</span> {o.feasibility}</div>
              <div style="margin-top:0.35rem;"><span class="eyebrow">Owner</span> {o.owner}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.caption(
        "Note — Fraud-signal / early-warning surfacing scores lower on ICE than its raw value would suggest, "
        "because effort is high and confidence is low. That's the model doing its job: flagging that this is a "
        "program conversation, not a POC."
    )


def page_scoring() -> None:
    header(
        "Week 4 · Prioritization",
        "The scoring model, out in the open.",
        "ICE is a deliberate choice: it forces a partner conversation about the three variables I care about "
        "most. The formula is visible, the inputs are editable, and the rank updates live — so debates happen "
        "against a shared model instead of a shared opinion.",
    )

    left, right = st.columns([3, 2])
    with left:
        st.markdown(
            f"""
            <div class="card card-gold">
              <div class="eyebrow">Formula</div>
              <div style="font-family:Georgia,serif;font-size:1.5rem;color:{NAVY};">
                Score = <span style="color:{INK};">( Impact × Confidence ) ÷ Effort</span>
              </div>
              <p style="margin-top:0.75rem;">
                Each input is <span class="num">1–5</span>. Impact = business value if it works. Confidence =
                how sure we are the hypothesis holds. Effort = relative build + delivery effort. Effort in the
                denominator is the whole point — it forces cheap-and-likely to beat expensive-and-heroic.
              </p>
              <div style="font-family:ui-monospace,monospace;font-size:0.7rem;text-transform:uppercase;
                          letter-spacing:0.14em;color:{MUTED};margin-top:0.5rem;">
                Range: 0.2 (worst) → 25.0 (best)
              </div>
              <div class="rule-line">
                <span class="eyebrow">Why ICE</span>
                <span style="font-style:italic;">I use ICE over RICE or WSJF at this stage because Reach and
                Cost of Delay are noisy signals inside a 6-week discovery sprint — they invite false precision.
                Once we're past pilot and into program-scale prioritization, I'd swap the model.</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            f"""
            <div class="card" style="background:#F1EEE7;">
              <div class="eyebrow">How to use this page</div>
              <p>Drag any slider. The ranked list below reorders live. This is exactly the working session I
              run with a VP in week 4.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Reset to baseline"):
            for o in OPPORTUNITIES:
                for k in ("impact", "confidence", "effort"):
                    st.session_state.pop(f"{o.id}-{k}", None)
            st.rerun()

    st.write("")
    adjust_col, rank_col = st.columns([3, 2])

    with adjust_col:
        st.markdown('<div class="eyebrow">Adjust</div>', unsafe_allow_html=True)
        for o in OPPORTUNITIES:
            impact = st.session_state.get(f"{o.id}-impact", o.impact)
            confidence = st.session_state.get(f"{o.id}-confidence", o.confidence)
            effort = st.session_state.get(f"{o.id}-effort", o.effort)
            s = score(impact, confidence, effort)
            baseline_s = score(o.impact, o.confidence, o.effort)
            is_adjusted = (impact, confidence, effort) != (o.impact, o.confidence, o.effort)
            with st.container(border=True):
                h1, h2 = st.columns([3, 1])
                with h1:
                    adjusted_tag = (
                        f'<span class="pill" style="color:{GOLD};border-color:{GOLD};margin-left:0.5rem;">edited</span>'
                        if is_adjusted else ""
                    )
                    st.markdown(
                        f"<h4 style='display:inline;font-family:Georgia,serif;font-size:1.1rem;color:{NAVY};font-weight:500;margin:0;'>{o.title}</h4>"
                        f"{adjusted_tag}<br>"
                        f"<div style='color:{MUTED};font-size:0.8rem;'>{o.owner}</div>",
                        unsafe_allow_html=True,
                    )
                with h2:
                    delta = s - baseline_s
                    delta_txt = ""
                    if is_adjusted:
                        arrow = "\u25b2" if delta > 0 else ("\u25bc" if delta < 0 else "\u2014")
                        delta_color = READY if delta > 0 else (BLOCKED if delta < 0 else MUTED)
                        delta_txt = f"<div style='font-size:0.75rem;color:{delta_color};'>{arrow} {delta:+.1f} vs baseline</div>"
                    st.markdown(
                        f"<div style='text-align:right;'><div class='num' style='font-size:1.7rem;'>{s}</div>"
                        f"<div class='eyebrow'>ICE score</div>{delta_txt}</div>",
                        unsafe_allow_html=True,
                    )
                s1, s2, s3 = st.columns(3)
                with s1:
                    st.slider("Impact", 1, 5, impact, key=f"{o.id}-impact")
                with s2:
                    st.slider("Confidence", 1, 5, confidence, key=f"{o.id}-confidence")
                with s3:
                    st.slider("Effort (lower = better)", 1, 5, effort, key=f"{o.id}-effort")

    with rank_col:
        ranked = sorted(
            OPPORTUNITIES,
            key=lambda o: score(
                st.session_state.get(f"{o.id}-impact", o.impact),
                st.session_state.get(f"{o.id}-confidence", o.confidence),
                st.session_state.get(f"{o.id}-effort", o.effort),
            ),
            reverse=True,
        )
        rows = ""
        for i, o in enumerate(ranked, start=1):
            s = score(
                st.session_state.get(f"{o.id}-impact", o.impact),
                st.session_state.get(f"{o.id}-confidence", o.confidence),
                st.session_state.get(f"{o.id}-effort", o.effort),
            )
            rows += (
                f"<li style='display:flex;gap:0.75rem;margin:0.5rem 0;'>"
                f"<span class='num' style='width:1.5rem;'>{i:02d}</span>"
                f"<span style='flex:1;'>{o.title}</span>"
                f"<span class='num'>{s}</span></li>"
            )
        st.markdown(
            f"""
            <div class="card card-gold" style="position:sticky;top:1rem;">
              <div class="eyebrow">Live stack rank</div>
              <ol style="list-style:none;padding:0;margin:0.5rem 0 0;">{rows}</ol>
              <div class="rule-line" style="font-size:0.75rem;color:{MUTED};">
                Rank changes are stored in session only. Reset anytime.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_deep_dive() -> None:
    header(
        "Week 5 · Business Case",
        "Loan document intake triage — taken to a business case.",
        "I'm choosing this one first because it's the cleanest example of the pipeline's logic: a real pain in "
        "Personal Banking Lending Ops, a defensible number, and a scope I can prove or kill inside three weeks.",
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(stat_card("Illustrative annual value", "~$1.4M", "Recovered fulfilment time, PY1"), unsafe_allow_html=True)
    with c2:
        st.markdown(stat_card("POC scope", "3 weeks", "Not 3 months"), unsafe_allow_html=True)
    with c3:
        st.markdown(stat_card("Decision gate", "72% F1", "On top-6 document classes"), unsafe_allow_html=True)

    st.markdown('<div class="eyebrow">Problem & hypothesis</div>', unsafe_allow_html=True)
    st.markdown(
        "Every personal lending file arrives as a mixed packet: pay stubs, T4s, bank statements, void cheques, "
        "credit bureau responses, correspondence. Today a fulfilment officer spends 12–18 minutes sorting and "
        "tagging before adjudicating. Across ~220k files/yr on personal lending, that's a meaningful floor on "
        "turnaround — and it's the least valuable thing an officer does."
    )
    st.markdown(
        "The redesign: a classifier over the top six document types auto-tags and routes the packet, and the "
        "fulfilment workflow itself gets rebuilt around a residual queue so officers only touch what the model "
        "isn't confident on. Even a conservative 60% deflection recovers ~9 min per file. At a loaded fulfilment "
        "cost of ~$58/hr, that's the ~$1.4M/yr headline — illustrative, but the shape holds under sensitivity."
    )

    left, right = st.columns(2)
    with left:
        st.markdown('<div class="eyebrow">Proposed approach</div>', unsafe_allow_html=True)
        st.markdown(
            "1. Assemble a labelled corpus of ~4k documents from the last 12 months of funded files.\n"
            "2. Fine-tune a small vision-language classifier; benchmark against a zero-shot baseline.\n"
            "3. Wire into the intake queue behind a feature flag, officer override always available.\n"
            "4. Human-in-the-loop review of low-confidence predictions feeds the next training round."
        )
    with right:
        st.markdown('<div class="eyebrow">Success metric</div>', unsafe_allow_html=True)
        st.markdown(
            "Primary: **F1 ≥ 0.72** across the top six classes on a held-out set. Secondary: measurable "
            "reduction in *time-from-submission-to-first-touch* for files routed by the classifier vs. a "
            "matched control. If we hit F1 but not turnaround, the problem was workflow — not the model — and "
            "we know what to fix next."
        )

    st.markdown("### POC framing plan — weeks, not quarters.")
    w1, w2, w3 = st.columns(3)
    weeks = [
        ("Week 1", "Data & baseline", "Pull the corpus. Agree the six target classes with Lending Ops. Stand up a zero-shot baseline so we know what \"free\" already gets us before we spend a dollar training anything."),
        ("Week 2", "Model & evaluation", "Fine-tune. Build a held-out eval set with officer-adjudicated labels. Ship a confidence-calibrated classifier behind an internal API."),
        ("Week 3", "Shadow & decide", "Run the classifier in shadow mode on live intake. Compare against officer tagging. Write the go/no-go memo: production pilot, iterate, or shelve."),
    ]
    for col, (n, t, body) in zip((w1, w2, w3), weeks):
        with col:
            st.markdown(
                f"""
                <div style="border-left:3px solid {NAVY};padding-left:1rem;">
                  <div class="eyebrow">{n}</div>
                  <div style="font-family:Georgia,serif;font-size:1.1rem;color:{NAVY};margin-bottom:0.4rem;">{t}</div>
                  <div style="font-size:0.9rem;">{body}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<div class="rule-line"></div>', unsafe_allow_html=True)
    st.markdown('<div class="eyebrow">What we\'ll know after three weeks</div>', unsafe_allow_html=True)
    st.markdown(
        "Whether a classifier of this shape hits **F1 ≥ 0.72** on our documents, what it costs to run per file "
        "at lending volume, and a defensible pilot design for the next 90 days. If any of the three is a \"no\", "
        "we don't scale it — and the sprint has still paid for itself in avoided commitment."
    )
    st.caption("POC validates the hypothesis; a risk review gates production rollout before scale-up.")

    st.markdown('<div class="eyebrow">Delivery handoff notes</div>', unsafe_allow_html=True)
    st.markdown(
        "- **From AI Solutions:** classifier training + eval harness + confidence calibration. Small model, on-prem inference target.\n"
        "- **From Data Engineering:** tap on the ECM intake queue, labelled corpus assembly, PII redaction on the training set.\n"
        "- **From Lending Ops:** named fulfilment officer reviewer pool (4 people, 2 hrs/wk) for shadow-mode adjudication.\n"
        "- **From Risk / Compliance:** sign-off on data use for training; model-card requirements agreed up front.\n"
        "- **From me:** weekly steering with Dana (VP Lending Ops), go/no-go memo authored end of week 3. Kill triggers: labels miss end of week 1, or the six classes get relitigated mid-sprint."
    )


def page_patterns() -> None:
    header(
        "Week 5 · Horizontal Reuse",
        "Two primitives. Three divisions.",
        "A Director's job isn't to hand delivery a stack of one-offs — it's to notice when the same primitive "
        "shows up in three different corners of the enterprise. Here are the two patterns from this sub-segment "
        "that clearly reappear elsewhere in Northbridge Financial Group.",
    )

    callouts = [
        dict(
            index="01",
            primitive="Document triage",
            anchor="Loan document intake triage (Personal Banking)",
            headline="The same document-triage pattern applies to Insurance claims intake.",
            body="Comparable volume, comparable structure, comparable time savings. The classifier taxonomy changes; the classifier, confidence gate, and human-in-loop workflow do not. A single reusable triage service could serve both divisions on the same operational rhythm.",
            division="Insurance",
        ),
        dict(
            index="02",
            primitive="Structured summarization",
            anchor="Commercial credit memo summarization (Commercial Credit)",
            headline="The same summarization pattern applies to Wealth Management client onboarding document review.",
            body="Long, mixed-format packets. A trained reviewer extracting a fixed set of fields. Same extraction + RAG shape, same human-in-loop UI, different content model and different sign-off authority.",
            division="Wealth Management",
        ),
    ]
    cols = st.columns(2)
    for col, c in zip(cols, callouts):
        with col:
            st.markdown(
                f"""
                <div class="card card-gold">
                  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:0.75rem;">
                    <span class="num" style="font-size:1.5rem;">{c['index']}</span>
                    <span style="font-family:ui-monospace,monospace;font-size:0.7rem;text-transform:uppercase;
                                 letter-spacing:0.14em;color:{MUTED};">→ {c['division']}</span>
                  </div>
                  <div class="eyebrow">Primitive · {c['primitive']}</div>
                  <div style="font-size:0.8rem;color:{MUTED};margin-bottom:0.75rem;">Anchor use case: {c['anchor']}</div>
                  <h3 style="margin:0.25rem 0 0.5rem;">{c['headline']}</h3>
                  <p style="font-size:0.9rem;">{c['body']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    left, right = st.columns(2)
    with left:
        st.markdown(
            f"""
            <div class="card" style="background:#F1EEE7;">
              <div class="eyebrow">What this unlocks</div>
              <p>Two shared services — a document-triage service and a structured-summarization service — owned
              by AI Solutions, consumed across Personal &amp; Commercial Banking, Insurance, and Wealth Management.
              That's an argument for platform investment I can take to the CTO in month two, grounded in three
              concrete demand signals rather than a diagram.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            f"""
            <div class="card">
              <div class="eyebrow">What I resist</div>
              <p>Leading with the platform. If I show up in week one proposing a "document AI platform", none
              of the divisions care. If I show up in month three with working POCs in Banking and named
              follow-ons in Insurance and Wealth, the platform sells itself.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_roadmap() -> None:
    header(
        "Week 6 · Program Framing",
        "Now, next, later — in one glance.",
        "This is the single slide I hand the exec sponsor at the end of the sprint. Everything above collapses "
        "into three columns: what ships now, what's scoped for next quarter, and what's a real bet — sequenced "
        "honestly, not aspirationally.",
    )

    NOW = [
        dict(title="Loan document intake triage", owner="Personal Banking", scope="3-week POC · F1 ≥ 0.72 decision gate", note="Anchor. See deep dive."),
        dict(title="Contact centre call summaries", owner="Contact Centre", scope="3-week POC · shadow mode on 2 queues", note=""),
    ]
    NEXT = [
        dict(title="Commercial credit memo summarization", owner="Commercial Credit", scope="Q-next · 8-week pilot with 6 adjudicators", note="Depends on human-in-loop UI patterns from the intake POC."),
        dict(title="Mortgage renewal outreach assistant", owner="Personal Banking", scope="Q-next · compliance review on templates first", note="Blocked on outbound-comms review — that's the real Q-next work."),
    ]
    LATER = [
        dict(title="Early-warning credit risk signals", owner="Commercial Credit / Risk", scope="Program, not POC · governance workstream in parallel", note="Right ambition, wrong tempo for weeks 1–6."),
        dict(title="Shared triage + summarization services", owner="AI Solutions", scope="Emerges from Now + Next reuse, not built up-front", note=""),
    ]

    def column(tag: str, caption: str, items: list[dict], color: str):
        rows = ""
        for it in items:
            note_html = f'<div style="font-size:0.75rem;color:{MUTED};font-style:italic;margin-top:0.4rem;">{it["note"]}</div>' if it["note"] else ""
            rows += (
                f'<li style="border-top:1px solid {RULE};padding-top:0.75rem;margin-top:0.75rem;list-style:none;">'
                f'<h4 style="font-family:Georgia,serif;font-size:1.05rem;color:{NAVY};font-weight:500;margin:0;">{it["title"]}</h4>'
                f'<div style="font-family:ui-monospace,monospace;font-size:0.7rem;text-transform:uppercase;letter-spacing:0.12em;color:{MUTED};margin-top:0.25rem;">{it["owner"]}</div>'
                f'<div style="font-size:0.9rem;margin-top:0.4rem;">{it["scope"]}</div>'
                f"{note_html}</li>"
            )
        return f"""
        <div class="card">
          <div style="display:flex;align-items:center;gap:0.5rem;">
            <span style="height:0.5rem;width:0.5rem;border-radius:50%;background:{color};"></span>
            <span class="eyebrow">{caption}</span>
          </div>
          <h2 style="margin:0.1rem 0 0.75rem;">{tag}</h2>
          <ul style="padding:0;margin:0;">{rows}</ul>
        </div>
        """

    c1, c2, c3 = st.columns(3)
    with c1: st.markdown(column("Now", "Ships in 6 weeks", NOW, READY), unsafe_allow_html=True)
    with c2: st.markdown(column("Next", "Next quarter", NEXT, DISCOVERY), unsafe_allow_html=True)
    with c3: st.markdown(column("Later", "Bigger bets", LATER, BLOCKED), unsafe_allow_html=True)

    st.write("")
    p1, p2, p3 = st.columns(3)
    principles = [
        ("Sequenced honestly", "The Now column earns the right to the Next column. Nothing moves left because a VP wants it to — it moves left when the prior column has produced evidence."),
        ("Small ships, then scale", "Two 3-week POCs before any 8-week pilot. If I can't fit an idea into three weeks of learning, I haven't framed it tightly enough yet."),
        ("Platform is emergent", "Shared triage + summarization services aren't in Now. They show up in Later because they're the compounding return on the first two POCs — not a prerequisite to them."),
    ]
    for col, (t, body) in zip((p1, p2, p3), principles):
        with col:
            st.markdown(f'<div class="eyebrow">{t}</div>', unsafe_allow_html=True)
            st.markdown(f"<p style='font-size:0.9rem;'>{body}</p>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Nav
# ---------------------------------------------------------------------------

PAGES = {
    "Engagement": page_engagement,
    "Stakeholders": page_stakeholders,
    "Pipeline": page_pipeline,
    "Scoring": page_scoring,
    "Deep Dive": page_deep_dive,
    "Patterns": page_patterns,
    "Roadmap": page_roadmap,
}

with st.sidebar:
    st.markdown(f"<h3 style='color:{NAVY};margin-bottom:0;'>Northbridge Financial</h3>", unsafe_allow_html=True)
    st.caption("AI Business Enablement — 6-week discovery sprint")
    choice = st.radio(
        "Navigate", list(PAGES.keys()),
        label_visibility="collapsed",
        help="Move through the sprint in order, or jump to any section.",
    )
    progress_stepper(choice)
    st.markdown("---")
    st.caption("A methodology artifact by Mahesh Kumar")
    st.markdown("[mahesh.mahto@gmail.com](mailto:mahesh.mahto@gmail.com)")
    st.markdown("[LinkedIn](https://www.linkedin.com/in/maheshkumar3/)")

PAGES[choice]()
