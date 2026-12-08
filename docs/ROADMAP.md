# PerandamΨ Cosmic Galaxy Challenge — Pre-Launch Roadmap

## Purpose and ownership
Plan, validate and operate the December 2026 Founding Circle pilot, then make an evidence-based decision about a 30-day international public challenge in 2027.

This is a standalone Challenge programme. This repository owns missions, datasets selected for the event, participant identity/access, submissions, evaluation, governance and event operations. Specsynth and Perandam-Ψ may provide optional supporting capabilities through stable interfaces, but neither owns Challenge operations. Mission 001 is an observational morphology/evidence task and does not depend on spectral synthesis.

## Event model
- Founding Circle pilot: **20–26 December 2026**, seven days, invitation-only, target 10–20 participants, asynchronous and available 24/7.
- Optional common extension: **27–31 December 2026**, exceptional and not automatic. It requires a documented objective reason, programme-owner decision and equal treatment of all participants.
- Public event: **30 days in 2027**; dates are TBD until the pilot has been evaluated and a separate go/no-go is recorded.
- Mission 001 — Galaxy Detective: approximately 15–25 minutes; no coding prerequisite.
- AI assistance is permitted with disclosure. Assess evidence and reasoning; do not claim AI detection.
- Any interim scores are provisional. Final results require human verification.

## Roadmap phases

| Phase | Delivery | Target | MoSCoW |
|---|---|---|---|
| P0 | Programme foundation, rules and governance | Before invitations | Must |
| P1 | Mission specification and scientific dataset | Before mission publication | Must |
| P2 | Minimum viable participant workflow | Before pilot opening | Must |
| P3 | Scoring, human review and results | Before pilot opening | Must |
| P4 | Pilot readiness and QA gate | Decision before 20 Dec 2026 | Must |
| P5 | Founding Circle pilot operations | 20–26 Dec 2026 | Must |
| P6 | Pilot evaluation and public-event decision | By 31 Dec 2026 | Must |
| P7 | International public-event preparation | 2027, after go decision | Should |
| P8 | 30-day public challenge | 2027, dates TBD | Must |
| P9 | Post-event research and community | After public event | Should |

## Feature-to-phase mapping
- **P0 — Governance:** charter/scope; eligibility and conduct; AI-use policy; privacy, consent, retention and safeguarding.
- **P1 — Science:** genuine observation selection and provenance; Mission 001 instructions/submission schema; reviewer guide and scored exemplars.
- **P2 — Participant workflow:** private invite/access; mission/evidence page; structured submission and receipt; restricted audit/export.
- **P3 — Evaluation:** 100-point rubric; clearly provisional leaderboard; human review, score correction and disputes; final ranking and publication rules.
- **P4 — Readiness:** operational runbook; UTC deadline/exceptional extension procedure; accessibility, privacy, security and failure-path QA; full dry run.
- **P5 — Pilot:** invite/onboard accepted participants; operate and monitor the pilot.
- **P6 — Learning:** evaluate outcomes; publish verified pilot report; record separate public-event go/no-go.
- **P7 — Preparation:** assess external platform roles; recruit reviewers/mentors; prepare public rules and outreach.
- **P8 — Public event:** configure and operate the 30-day event, participant support, review and transparent results.
- **P9 — Sustainability:** post-event report; evidence-led next-mission backlog; community sustainability.

## Mission 001 — Galaxy Detective
Participants classify galaxy morphology, identify at least two observable features, support classification with supplied evidence, interpret only what the evidence supports, and state uncertainty, limitations or plausible alternatives. The mission is observational and must not require Specsynth, spectral synthesis or unsupported physical-property inference.

## Scoring (100 points)
- Scientific correctness: 35
- Evidence and reasoning: 25
- Interpretation: 20
- Methodology and reproducibility: 10
- Clarity: 10

Submission speed is not scored. Tie-break order: scientific correctness, evidence/reasoning, interpretation; otherwise joint rank. No unreviewed score is final.

## Pilot launch gate — no calendar-driven waiver
The pilot must not open until evidence is linked for all P0–P4 Must work:
1. Participant rules, AI policy, privacy/consent and safeguarding are approved and published.
2. Dataset source, licence, provenance, version/checksum, limitations and scientific suitability are independently reviewed.
3. Mission instructions/schema are approved and match the released evidence.
4. Invite-only access, submission persistence, receipt, restricted audit/export and recovery are tested end-to-end.
5. Rubric, reviewer guidance, human verification, corrections/disputes and provisional-results handling are usable.
6. Named operational/reviewer coverage, runbook, backup/export, incident/fallback procedure and dry run are complete.
7. No unresolved critical privacy, unauthorised-access, data-integrity or submission-loss defect remains.
8. Programme owner records GO or NO-GO with rationale and evidence. If a hard gate is unmet, defer the pilot and notify invitees.

Manual operation is explicitly acceptable for the pilot. A bespoke application, automated scoring, real-time leaderboard or custom countdown is not a launch prerequisite.

## Scientific, privacy and integrity guardrails
- Never label synthetic/procedural imagery as real observations.
- Every released dataset asset must have traceable source, licence, provenance, observation/product identifiers where available, version/checksum, relevant units/data dictionary and known limitations.
- Distinguish original observations, processed/derived products, measurements, interpretations and hypotheses.
- Distinguish provisional, human-verified and final results; preserve audit history for reviewer decisions and score changes.
- Do not claim AI detection; require transparent disclosure and assess demonstrated reasoning.
- Minimise personal data. Separate private contact/identity mapping from submissions and public pseudonymous display. Define access, retention/deletion and incident handling before collecting personal data.
- Minor participation must be explicitly excluded or covered by reviewed guardian-consent and safeguarding controls.
- Do not describe organisations or platforms as partners unless confirmed.

## Dependencies and issue map
- P0: #12–15
- P1: #16–18 (optional equivalent-difficulty assignments: #19)
- P2: #20–23
- P3: #24–27
- P4: #28–30
- P5: #31–32
- P6: #33–34
- P7: #35–36
- P8: #37
- P9: #38–39

Critical sequence: P0 → P1 → P2 → P3 → P4 → P5 → P6. P7–P9 proceed only after the pilot evidence and public-event decision justify them.

## GitHub Project #3
Recommended fields:
- Status: Backlog, Ready, In Progress, Review, Done, Blocked
- Priority: P0, P1, P2, P3
- MoSCoW: Must, Should, Could, Won't
- Roadmap Phase: P0–P9
- Workstream: Science, Platform, Product, Operations, Governance, Outreach
- Target Date: Date
- Dependencies: Text

Recommended views: Kanban grouped by Status; Roadmap grouped by phase; Priority view sorted by MoSCoW and Priority.

The pilot should remain small and manual-first. Do not build platform complexity before validating the mission and participant journey.