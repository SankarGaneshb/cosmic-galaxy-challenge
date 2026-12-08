# Platform Evaluation Matrix — Kaggle, Hugging Face, Zooniverse (P7 Draft)

- **Version:** `v0.1.0` (Pre-P6 Draft — **do not commit to any platform until P6 Go/No-Go**)
- **Issue:** #35 (`[P7][Should]`)

> [!IMPORTANT]
> **No Partnership Implied:** This document evaluates third-party platforms as potential operational tools only. Neither Kaggle, Hugging Face, nor Zooniverse is a partner or sponsor of the PerandamΨ Cosmic Galaxy Challenge.

---

## 1. Comparison Matrix

| Criterion | Kaggle | Hugging Face | Zooniverse |
|---|---|---|---|
| **Primary Fit** | Objective ML/data competitions & notebooks | Hosting datasets, model cards, static/Gradio Spaces | Citizen-science visual classification workflows |
| **Mission 001 Fit (No-Code Morphology)** | Moderate (oriented toward code/notebooks & automated metrics) | High for dataset hosting + lightweight Space UI | High for structured visual classification tasks |
| **Cost** | Free for public community competitions (verify current rules) | Free tier for public datasets/Spaces; paid compute if needed | Free for approved research/citizen-science projects |
| **Access & Moderation** | Public or invite-only; Kaggle account required | Public or gated datasets; HF account required | Public/project-builder; Zooniverse account or anonymous |
| **Privacy & Minor Eligibility** | Subject to Kaggle ToS (verify minimum age; typically 13+/18+ by jurisdiction) | Subject to HF ToS (verify minimum age & EU/US privacy rules) | Built for broad public participation (verify current ToS) |
| **Human-Reviewed Rubric Support** | Weak (built for automated leaderboard scoring, not 100-pt human rubrics) | Flexible if custom Space + private backend used | Moderate (consensus aggregation, less suited to essay reasoning) |
| **Reproducibility & Export** | Good (notebooks & CSV exports) | Excellent (Git/LFS versioned datasets with SHA-256) | Good (CSV classification exports) |

## 2. Preliminary Recommendation (Subject to P6 Pilot Evidence)
- **Dataset Hosting:** Hugging Face Datasets (or GitHub + Zenodo) for versioned, SHA-256-tracked public astronomical observations.
- **Mission & Submission Portal:** Keep a lightweight, rubric-friendly submission workflow (similar to the pilot) rather than forcing Mission 001 into an automated Kaggle metric.
- **Next Step (Only After P6 Go):** Verify current 2027 Terms of Service, age/minor eligibility, and data-export rules before selecting any external platform.
