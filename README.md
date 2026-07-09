# Opportunity Pipeline
### An AI Business Enablement case study — Personal & Commercial Banking

**Live demo (Lovable build):** [ai-enable-mahesh.lovable.app](https://ai-enable-mahesh.lovable.app)
**This repo:** Streamlit version of the same case study — deploy via [Streamlit Community Cloud](https://share.streamlit.io)
**Built by:** Mahesh Kumar — [LinkedIn](#) · [Contact](#)

---

## The situation

This is a simulation of the work a Director on an AI Business Enablement team actually does: partner with senior business stakeholders, source and size AI transformation opportunities, and stage them into a pipeline ready for delivery intake — not a wishlist, a prioritized, quantified case.

**The fictional context:** Northbridge Financial Group, a fictional Canadian bank. The sub-segment is Personal & Commercial Banking. Three VP stakeholders — Lending Ops, Commercial Credit Risk, and Retail Contact Centre — over a simulated six-week discovery sprint.

Everything here — the company, the stakeholders, the quotes, the dollar figures — is illustrative. The methodology (stakeholder-sourced framing, ICE-scored prioritization, a real business case, a Now/Next/Later roadmap) is the same approach I'd bring to a real sub-segment.

---

## What's in it

| Section | Purpose |
|---|---|
| Stakeholders | Three VP personas — priorities, pain points, and what they're skeptical about |
| Pipeline | Five opportunity concepts, each with a quantified value hypothesis and a governance risk tier |
| Scoring | An adjustable ICE model (Impact × Confidence / Effort) — move the sliders, watch the stack rank reorder live |
| Deep Dive | The flagship opportunity (loan document intake triage) taken to a one-page business case and a 3-week POC plan |
| Patterns | Where the same opportunity shape shows up in other divisions — cross-vertical pattern recognition |
| Roadmap | A Now / Next / Later view of the pipeline |

A thin governance layer runs through the whole thing — a risk tier tag on every opportunity, one line noting a governance gate before scale-up, and a footer link to my [AI & ML Governance Command Centre](https://ai-ml-governance-app.streamlit.app), which uses the same risk-tiering framework in more depth.

---

## Why it's built this way

I approached this as a business problem before a code problem — the same discovery loop I'd run on any real engagement: **frame the problem → source it from actual stakeholder conversations → score it against a transparent model → validate the top pick with a scoped POC, not a platform.**

A few deliberate choices that came out of that:

- **ICE scoring is interactive, not asserted.** Anyone can adjust the weights and watch the pipeline re-rank — the point is to show the reasoning is checkable, not just the conclusion.
- **The flagship opportunity is the most boring one on purpose.** Loan document triage isn't flashy, but it's low-risk, quantifiable, and clears a governance bar quickly. That's usually the right first opportunity in a real pipeline, not the most ambitious one.
- **The "Patterns" section resists over-reaching.** It flags where a pattern is reusable across divisions, but doesn't jump straight to pitching a platform — a single sub-segment's problem earns the next conversation before an enterprise-wide one does.

---

## Running it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploying

Push this repo to GitHub, then deploy free via [Streamlit Community Cloud](https://share.streamlit.io) — same pattern as my AI & ML Governance Command Centre.

---

## What this is (and isn't)

A portfolio artifact demonstrating how I'd approach an AI Business Enablement engagement: stakeholder-grounded opportunity sourcing, transparent prioritization, and risk-aware business case framing — not a production tool and not a real client engagement.

If you're evaluating AI Business Enablement, AI product management, or AI governance-adjacent roles and want to talk through how I'd approach a real version of this — [reach out](#).
