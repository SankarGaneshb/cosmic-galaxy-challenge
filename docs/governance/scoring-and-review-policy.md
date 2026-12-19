# Founding Circle Pilot — Scoring, Human Verification, Disputes and Final Ranking Policy

- **Version:** `v1.0.0`
- **Effective Date:** 8 December 2026
- **Issues:** #24 (100-Point Rubric), #25 (Provisional Leaderboard), #26 (Human Verification & Disputes), #27 (Final Ranking & Tie-Break)
- **Status:** Frozen for Programme Owner & Independent Reviewer sign-off

---

## 1. 100-Point Scoring Rubric (#24)
All Mission 001 submissions are evaluated out of **100 points** across five non-overlapping dimensions:

| Dimension | Max Points | Focus |
|---|---|---|
| **Scientific correctness** | 35 | Accurate barred-spiral morphology & feature identification; no unsupported physical claims |
| **Evidence and reasoning** | 25 | Specific visual evidence from `ngc1300-opo0501a.jpg` linked logically to classification |
| **Interpretation** | 20 | Bounded physical interpretation + explicit uncertainty, limitations, or plausible alternatives |
| **Methodology and reproducibility** | 10 | Clear inspection steps, filter/provenance awareness, complete references & AI disclosure |
| **Clarity** | 10 | Clear organisation; direct observations separated from interpretations |

- **Non-Scoring Factors:** Submission speed, submission order, and use/non-use of AI tools **never** affect score.
- **Alternative Explanations:** Evidence-based alternative classifications or interpretations are scored on their visual evidence and reasoning, never penalised merely for differing from a single label.
- **Calibration:** Independent Reviewer (`S Sivanandan`) calibrates against the two sample exemplars in `docs/review/reviewer-guide-mission-001.md` before scoring live submissions.

---

## 2. Provisional Leaderboard Rules (#25)
- **Public Display:** Published at [`site/leaderboard.html`](../../site/leaderboard.html) using **pseudonymous display names only**.
- **Mandatory Label:** Every provisional entry is explicitly labelled **`Provisional — pending human verification`**.
- **Unreviewed Entries:** Submissions awaiting review are shown as **`Pending / Not scored`** (never assigned an invented or automated score).
- **Manual Fallback:** If GitHub Pages updates are unavailable, the Programme Owner emails a static pseudonymous status summary to all participants.

---

## 3. Human Verification, Score Corrections and Disputes (#26)
1. **Assignment & Review Record:**
   - Every active submission (`ACTIVE_LATEST`) is assigned to **S Sivanandan** (`sivanandansankarganesh@gmail.com`), who records per-dimension scores, brief rationale, and evidence references in the restricted review sheet.
   - If a conflict of interest is declared, the review is reassigned to **S Jayasree** (`jayasreesankarganesh@gmail.com`).
2. **Provisional vs. Verified Final State:**
   - No unreviewed or disputed score is ever marked `Verified` or `Final`.
3. **Correction Audit Trail:**
   - Every score or status change in the restricted review sheet must record: `actor`, `utc_timestamp`, `previous_value`, `new_value`, and `reason`.
4. **Participant Query & Dispute Process:**
   - **Query Window:** Participants may query a provisional or final review within **48 hours** of publication.
   - **Submission Route:** Email **B Sankar Ganesh** (`b.sankarganesh@gmail.com`) citing the `receipt_id`, specific submission text, and rubric dimension(s).
   - **Response Targets:** Acknowledgement within **24 hours**; resolution or second-review escalation to **S Jayasree** (`jayasreesankarganesh@gmail.com`) within **48 hours**.
   - **Pending Exclusion:** Any submission with an open review or unresolved dispute remains marked **`Pending`** and is excluded from final ranking claims until resolved.

---

## 4. Final Ranking, Tie-Break and Publication Rules (#27)
1. **Eligibility:** Only submissions with `review_status = Verified` and no open dispute enter the final ranking.
2. **Deterministic Tie-Break Order:**
   1. Higher **Total Score** (out of 100)
   2. Higher **Scientific correctness** (out of 35)
   3. Higher **Evidence and reasoning** (out of 25)
   4. Higher **Interpretation** (out of 20)
   5. If still tied: **Joint rank** (e.g., two participants tied at Rank 1, next participant is Rank 3). Speed is **never** used as a tie-breaker.
3. **Publication & Pre-Release Check:**
   - Final results are generated via `scripts/pilot_ops.py --rank-final` from the verified audit export, cross-checked against the restricted sheet, and published with pseudonymous display names only.
   - Any post-publication correction is appended with an explicit correction note and timestamp.

---

## 5. Sign-Off
- **Programme Owner (`B Sankar Ganesh`):** B Sankar Ganesh (`2026-12-19T12:46:46Z`)
- **Independent Astronomy Reviewer (`S Sivanandan`):** S Sivanandan (via approval email, `2026-12-19T12:46:46Z`)
