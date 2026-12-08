# Founding Circle Pilot — Personas, Access Boundaries and Role How-To Guides

- **Version:** `v1.0.0`
- **Effective Date:** 8 December 2026
- **Issue:** #40
- **Authoritative Pilot Window:** `2026-12-20 00:00:00 IST` (`2026-12-19T18:30:00Z`) to `2026-12-26 23:59:59 IST` (`2026-12-26T18:29:59Z`)

---

## 1. Role & Data Access Matrix (Least Privilege)

| Persona | Pilot Contact / ID | Private Identity & Consent Sheet | Restricted Submissions & Review Sheet | Confidential Reviewer Guide (`docs/review/`) | Public Portal (`site/`) | `scripts/pilot_ops.py` CLI |
|---|---|---|---|---|---|---|
| **Programme Owner** | `B Sankar Ganesh` (`b.sankarganesh@gmail.com`) | **Read / Write** | **Read / Write** | **Restricted Access** | **Publish** | **Full Operator** |
| **Backup Owner** | `S Jayasree` (`jayasreesankarganesh@gmail.com`) | **Read / Write** | **Read / Write** | **Restricted Access** | **Publish** | **Backup Operator** |
| **Participant Support** | `B Sankar Ganesh` (`b.sankarganesh@gmail.com`) | **Read** (to verify ID/consent) | **Read** (receipts/status) | No | Read | `--ingest-csv` |
| **Incident Contact** | `B Sankar Ganesh` (escalate: `S Jayasree`) | **Read** (for breach/safeguarding notice) | **Read** (audit log) | No | Read / Takedown | Audit Export |
| **Independent Astronomy Reviewer** | `S Sivanandan` (`sivanandansankarganesh@gmail.com`) | **No Access** | Read Submissions *(pre-launch sign-off)* | **Author / Sign-Off** | Read | `--verify-provenance` |
| **Score Evaluator** | `S Sivanandan` *(conflict/backup: `S Jayasree`)* | **No Access** | **Read Submissions / Write Scores** | **Read (Calibration)** | Read | No |
| **Adult Participant (18+)** | `FC-001`..`FC-020` + Pseudonym | Own consent only (via form/email) | Submit via Google Form only | **No Access** | **Read** | No |
| **Minor Participant (<18)** | `FC-001`..`FC-020` + Pseudonym | Own + Guardian consent (via form/email) | Submit via Google Form only | **No Access** | **Read** | No |
| **Parent / Legal Guardian** | Registered guardian email | Consent & notices for own minor | **No Access** to others; copied on minor's official emails | **No Access** | **Read** | No |

---

## 2. Operational & Governance Personas

### 2.1 Programme Owner (`B Sankar Ganesh` — `b.sankarganesh@gmail.com`)
- **Responsibilities:** Overall pilot authority, invitee onboarding, issuing `FC-001`..`FC-020` IDs after consent, daily CSV exports/receipts/backups, leaderboard publishing, exceptional common extensions, and formal Go/No-Go decision.
- **How-To Guide:**
  1. **Pre-Launch Gates:** Confirm competent-person review in [`privacy-and-safeguarding.md`](../governance/privacy-and-safeguarding.md) and `S Sivanandan` sign-offs on `#16–18` & `#24`. Link live Google Form URL in [`site/mission-001.html`](../../site/mission-001.html). Complete [`qa-and-readiness-gate.md`](qa-and-readiness-gate.md).
  2. **Onboarding Invitees:** Send rules (`v1.0.0`), AI policy (`v1.0.0`), and privacy notice (`v1.0.0`). Record consent (and Guardian Consent for minors) in the Private Identity Sheet **before** assigning `FC-XXX` and emailing the form link.
  3. **Daily Ops (`20–26 Dec IST`):** Export Google Form responses as CSV and run:
     ```bash
     python scripts/pilot_ops.py --ingest-csv export.csv --out-audit audit.json
     ```
     Email `REC-...` UTC receipts for new `ACTIVE_LATEST` / `SUPERSEDED` submissions. Save encrypted off-repo backup.
  4. **Leaderboard & Ranking:**
     ```bash
     python scripts/pilot_ops.py --build-leaderboard review.json --out-leaderboard site/data/leaderboard.json
     python scripts/pilot_ops.py --rank-final review.json
     ```
     Verify zero PII/notes appear in `site/data/leaderboard.json` before pushing.

### 2.2 Backup Owner (`S Jayasree` — `jayasreesankarganesh@gmail.com`)
- **Responsibilities:** Operational continuity if Programme Owner is unavailable; conflict-of-interest/second-review Score Evaluator; escalation owner for conduct, safeguarding, or appeal complaints involving the Programme Owner.
- **How-To Guide:**
  1. Maintain read/write access to the restricted Google Sheets and off-repo backup location.
  2. For escalated appeals or conflicted reviews, independently score the `ACTIVE_LATEST` submission using the 100-point rubric and log the decision (`actor`, `utc_timestamp`, `previous_value`, `new_value`, `reason`) in the restricted review sheet.
  3. Co-sign the Go/No-Go gate in [`qa-and-readiness-gate.md`](qa-and-readiness-gate.md).

### 2.3 Participant Support (`B Sankar Ganesh` — `b.sankarganesh@gmail.com`)
- **Responsibilities:** Handle participant questions, lost `participant_id`/link recovery, accessibility accommodations, email-fallback submissions, and AI-disclosure clarifications (24h acknowledgement / 48h resolution SLA).
- **How-To Guide:**
  1. **Lost ID/Link:** Verify the request comes from the registered email (or registered guardian email for a minor) in the Private Identity Sheet; re-send `FC-XXX` and form link privately.
  2. **Email Fallback (Form Outage):** Accept structured 13-field email, log UTC arrival timestamp, enter into the restricted sheet as `EMAIL_FALLBACK`, and reply with receipt.
  3. **AI-Disclosure Clarification:** Send a neutral request per [`ai-use-policy.md`](../governance/ai-use-policy.md) (copying parent/guardian if minor) without assuming misconduct; accept email reply within 48h even after form close.

### 2.4 Incident Contact (`B Sankar Ganesh`; escalate to `S Jayasree`)
- **Responsibilities:** Triage security, privacy/PII leaks, unauthorised sheet access, submission loss, conduct complaints, and minor safeguarding incidents.
- **How-To Guide:**
  1. **0–4 Hours (Contain):** Revoke compromised links/permissions (`--revoked-ids` if needed), take down any leaked public file, and notify Backup Owner (`S Jayasree`).
  2. **4–24 Hours (Assess):** Identify affected records, whether minors are involved, and root cause.
  3. **Within 72 Hours (Notify):** Follow [`privacy-and-safeguarding.md`](../governance/privacy-and-safeguarding.md) Section 8 to notify affected participants (and parents/guardians for minors) and record in the private operational log.

---

## 3. Scientific & Evaluation Personas

### 3.1 Independent Astronomy Reviewer (`S Sivanandan` — `sivanandansankarganesh@gmail.com`)
- **Responsibilities:** Pre-launch scientific validation of the NGC 1300 dataset (`#16`), Mission 001 wording (`#17`), confidential Reviewer Guide & exemplars (`#18`), optional variant rubric (`#19`), and 100-point rubric (`#24`).
- **How-To Guide:**
  1. Verify [`ngc-1300-provenance.md`](../datasets/ngc-1300-provenance.md) and run `python scripts/pilot_ops.py --verify-provenance site/assets/ngc1300/checksums.sha256` (`PROVENANCE OK`).
  2. Confirm [`mission-001-galaxy-detective.md`](../missions/mission-001-galaxy-detective.md) separates direct observation from interpretation and avoids unsupported physical claims (mass, redshift, SFR).
  3. Review and sign off on `docs/review/reviewer-guide-mission-001.md` (kept off public site) and [`scoring-and-review-policy.md`](../governance/scoring-and-review-policy.md).

### 3.2 Score Evaluator (`S Sivanandan` in pilot; `S Jayasree` for conflicts/second review; panel in 2027)
- **Responsibilities:** Score `ACTIVE_LATEST` submissions fairly against the 100-point rubric (`35/25/20/10/10`) without penalising defensible alternatives or AI disclosure, and maintain a full audit trail.
- **How-To Guide:**
  1. **Access:** Open only the Restricted Submissions & Review Sheet and the confidential Reviewer Guide (never request or view the Private Identity Sheet).
  2. **Conflict Check:** If you recognise a submission's context or have a conflict, declare it immediately to `b.sankarganesh@gmail.com` for reassignment to `S Jayasree`.
  3. **Score & Rationale:** Record all 5 dimension scores, brief evidence-linked rationale, and `review_status` (`Reviewed (Provisional)` -> `Verified`). Never deduct points for AI use or submission speed; flag unclear `ai_disclosure` for Programme Owner clarification.
  4. **Corrections:** Any score edit must log `actor`, `utc_timestamp`, `previous_value`, `new_value`, and `reason`.

---

## 4. Participant & Guardian Personas

### 4.1 Adult Participants (18+)
- **Responsibilities:** Review rules/policies, submit honest evidence-based analysis using assigned `FC-XXX` ID, verify any AI-assisted claims, and disclose references/AI tools.
- **How-To Guide:**
  1. **Onboard:** Read Participant Rules, AI-Use Policy, and Privacy Notice (`v1.0.0`), confirm consent, choose a pseudonymous display name, and save your assigned `FC-XXX` ID.
  2. **Investigate & Submit:** Open [`site/mission-001.html`](../../site/mission-001.html), inspect NGC 1300 using the zoom controls, and submit all 13 fields via the private Google Form before `2026-12-26T18:29:59Z` (`2026-12-26 23:59:59 IST`).
  3. **Resubmit / Query:** You may resubmit with the same `FC-XXX` before close (latest valid wins). Save your `REC-...` email receipt. To query a score, email `b.sankarganesh@gmail.com` within 48h of publication.

### 4.2 Minor Participants (Under 18)
- **Responsibilities:** Same scientific tasks and integrity rules as adult participants, plus strict adherence to minor safeguarding controls.
- **How-To Guide:**
  1. **Wait for Guardian Consent:** Do **not** submit until your parent/legal guardian has completed the Guardian Consent Form and your `FC-XXX` ID is issued.
  2. **Protect Privacy:** Choose a non-identifying pseudonym (no real name, school, age, or location). Never enter your name or email in submission fields.
  3. **Safeguarding Rule:** Do not engage in private 1:1 DMs with organisers or reviewers; any support or dispute email to `b.sankarganesh@gmail.com` must copy your parent/guardian.

### 4.3 Parents / Legal Guardians
- **Responsibilities:** Review pilot rules and privacy/safeguarding controls, provide verifiable consent before minor participation, and oversee minor communications/data rights.
- **How-To Guide:**
  1. **Consent:** Read [`participant-rules.md`](../governance/participant-rules.md), [`ai-use-policy.md`](../governance/ai-use-policy.md), and [`privacy-and-safeguarding.md`](../governance/privacy-and-safeguarding.md) (`v1.0.0`), then complete the Guardian Consent Form using your own email address.
  2. **Oversight:** You will be copied on official onboarding, clarification, dispute, and incident emails involving your minor.
  3. **Data Rights & Incidents:** Email `b.sankarganesh@gmail.com` (or `jayasreesankarganesh@gmail.com` for escalation) at any time to access, correct, or delete your minor's data, or to report a safeguarding concern.
