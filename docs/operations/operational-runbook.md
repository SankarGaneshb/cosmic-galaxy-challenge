# Founding Circle Pilot — Operational Runbook & UTC Controls

- **Version:** `v1.0.0`
- **Effective Date:** 8 December 2026
- **Issues:** #28 (Operational Runbook), #29 (UTC Deadline & Extension Controls)

---

## 1. Named Roles and Escalation
| Role | Named Person | Contact | Responsibilities |
|---|---|---|---|
| **Programme Owner** | B Sankar Ganesh | `b.sankarganesh@gmail.com` | Overall authority, invites/consent, receipts, backups, Go/No-Go, extensions |
| **Backup Owner** | S Jayasree | `jayasreesankarganesh@gmail.com` | Backup ops, conflict-of-interest reviews, escalation & appeals |
| **Participant Support & Incident Contact** | B Sankar Ganesh | `b.sankarganesh@gmail.com` | Support, accessibility requests, privacy/safeguarding incidents |
| **Independent Astronomy Reviewer** | S Sivanandan | `sivanandansankarganesh@gmail.com` | Scientific sign-off (#16–18), rubric calibration & submission scoring |

For detailed data-access boundaries and step-by-step role how-to guides (including Score Evaluator, Adult/Minor Participants, and Parents/Guardians), see [`personas-and-guides.md`](personas-and-guides.md).

---

## 2. Authoritative UTC Schedule & Common Extension Controls (#29)
- **Pilot Window (20–26 December 2026 IST):**
  - **Opens:** `2026-12-19T18:30:00Z` (`2026-12-20 00:00:00 IST`)
  - **Closes:** `2026-12-26T18:29:59Z` (`2026-12-26 23:59:59 IST`)
- **Pre-Launch Deadline Checks:**
  - Verify `site/index.html` and `site/mission-001.html` display both UTC and IST timestamps.
  - Test `pilot_ops.py` boundary handling at `2026-12-26T18:29:59Z` (valid) vs. `2026-12-26T18:30:00Z` (`LATE_EXCLUDED`).
- **Exceptional Common Extension Procedure (27–31 December 2026 IST max):**
  - Not automatic. Permitted **only** for a documented objective operational, dataset, access, or judging reason.
  - Hard upper bound: `2026-12-31T18:29:59Z` (`2026-12-31 23:59:59 IST`).
  - Decision must record: (1) objective reason, (2) approver (`B Sankar Ganesh`), (3) UTC decision timestamp, and (4) revised UTC close.
  - **Equal Notice:** All active participants (and parents/guardians for minors) receive the identical notice by email, and `site/index.html` / `site/mission-001.html` are updated.

---

## 3. Pre-Open Publication Checklist
- [ ] Governance docs (`#12–15`) approved; **competent-person legal/privacy review** signed in `privacy-and-safeguarding.md`.
- [ ] **Independent Astronomy Reviewer** (`S Sivanandan`) signed off on `#16`, `#17`, and `#18`.
- [ ] `docs/review/reviewer-guide-mission-001.md` is **not** published on GitHub Pages (only `site/` is deployed).
- [ ] Private Google Form URL inserted in `site/mission-001.html`; restricted Google Sheets permissions verified.
- [ ] Participant consent (and guardian consent for any minor) verified before issuing `FC-001`..`FC-020`.

---

## 4. Daily Operations Checklist (20–26 Dec 2026 IST)
1. **Access & Support:** Check `b.sankarganesh@gmail.com` for lost-invite, accessibility, or safeguarding/conduct messages (24h ack SLA).
2. **Submission Intake & Receipts:** Export Google Form responses as CSV, run `python scripts/pilot_ops.py --ingest-csv <export.csv> --out-audit <audit.json>` (passing `--close-utc` if an extension is active and `--revoked-ids` if any ID was revoked), and email UTC receipt confirmations (`REC-...`) for new/updated submissions.
3. **Backup Verification:** Save daily encrypted/access-restricted CSV + audit JSON backup off-repo; verify file readability.
4. **Reviewer Queue & Provisional Leaderboard:** Notify `S Sivanandan` of new `ACTIVE_LATEST` submissions; update `site/data/leaderboard.json` via `python scripts/pilot_ops.py --build-leaderboard <review.json> --out-leaderboard site/data/leaderboard.json` (after verifying no PII/notes leaked).

---

## 5. Manual Fallback Procedures
- **If Google Form is unavailable:** Participants email their structured 13-field response to `b.sankarganesh@gmail.com`; Programme Owner logs the UTC email arrival time and enters it into the restricted sheet with source `EMAIL_FALLBACK`.
- **If GitHub Pages is unavailable:** Programme Owner emails the static `mission-001` PDF/HTML pack and `ngc1300-opo0501a.jpg` (with SHA-256) or provisional leaderboard table directly to active invitees.

---

## 6. Incident Triage & Pilot Close
- **Severity 1 (Critical — PII leak, unauthorised access, submission loss, safeguarding):** Contain within **0–4 hours**, notify Backup Owner (`S Jayasree`), follow `privacy-and-safeguarding.md` breach procedure (72h notification decision).
- **Severity 2 (High — Form/site outage):** Activate manual email fallback within **4 hours** and notify participants.
- **Pilot Close (`2026-12-26T18:29:59Z`):** Close Google Form (or mark post-close entries `LATE_EXCLUDED`), run final `--ingest-csv` export, complete human verification & 48h dispute window, run `--rank-final`, and publish verified pseudonymous results.
