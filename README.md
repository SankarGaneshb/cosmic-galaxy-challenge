# PerandamΨ Cosmic Galaxy Challenge

An international, online, asynchronous programme where participants investigate real astronomical data, reason from evidence and explore galaxies.

> Participants don't just answer questions about the universe — they investigate it.

## Programme
- **Founding Circle pilot:** 20–26 December 2026 (7 days; invitation-only; target 10–20 participants)
- **Optional common extension:** 27–31 December 2026, only for published operational/data/access/judging reasons and applied equally to all participants
- **Public event:** 30 days in 2027; dates set after pilot evaluation
- **Participation:** online, on-demand, 24/7; no scheduled live attendance
- **Leaderboard:** live provisional scores; human-verified final ranking
- **First mission:** Mission 001 — Galaxy Detective

## Repository boundary
This repository owns the challenge programme, participant experience, event operations and programme documentation. It is separate from [Specsynth](https://github.com/SankarGaneshb/specsynth). Specsynth may provide validated scientific capabilities through stable interfaces, but the challenge programme must not expand or modify Specsynth core.

## Start here
- [Pre-launch roadmap](docs/ROADMAP.md)
- [Programme charter](docs/PROGRAMME_CHARTER.md)
- [Mission 001 — Galaxy Detective](docs/missions/mission-001-galaxy-detective.md) ([JSON Schema](docs/missions/mission-001-schema.json))
- [NGC 1300 dataset provenance](docs/datasets/ngc-1300-provenance.md) & [Optional variant assignments](docs/datasets/equivalent-difficulty-assignments.md)
- **Governance & Policy:** [Participant Rules](docs/governance/participant-rules.md) | [AI-Use Policy](docs/governance/ai-use-policy.md) | [Privacy & Safeguarding](docs/governance/privacy-and-safeguarding.md) | [Scoring & Review Policy](docs/governance/scoring-and-review-policy.md)
- **Operations & QA:** [Access & Submission Spec](docs/operations/access-and-submission-spec.md) | [Operational Runbook](docs/operations/operational-runbook.md) | [Personas & Role Guides](docs/operations/personas-and-guides.md) | [QA & Readiness Gate](docs/operations/qa-and-readiness-gate.md)
- **Static Portal & Tooling:** [`site/`](site/index.html) | [`scripts/pilot_ops.py`](scripts/pilot_ops.py) | [`tests/`](tests/test_pilot_ops.py)
- [Contribution guide](CONTRIBUTING.md)
- [Issue tracker](https://github.com/SankarGaneshb/cosmic-galaxy-challenge/issues)

## Scientific integrity
Only genuine, traceable astronomical observations may be described as observed data. Every dataset must document source, licence, provenance, version/checksum, units/data dictionary and limitations. Synthetic or procedural material must be explicitly labelled.

## Status
Pilot deliverables for Phases **P0–P4** (`#13–30`, plus optional `#19` and P7/P9 draft templates `#35, #36, #38`) are implemented and verified by automated unit/dry-run tests (`tests/`). Live Google Form/Sheet wiring, competent-person privacy review, independent astronomy reviewer sign-off, and the formal Go/No-Go decision remain required before opening on **20 December 2026 IST** (`2026-12-19T18:30:00Z`).
