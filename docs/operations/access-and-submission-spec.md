# Founding Circle Pilot — Access, Submission, Audit and Export Specification

- **Version:** `v1.0.0`
- **Issues:** #20 (Private Identity & Access), #22 (Structured Submission & Receipt), #23 (Submission Audit & Admin Export)
- **Pilot Window:** `2026-12-19T18:30:00Z` (`2026-12-20 00:00:00 IST`) to `2026-12-26T18:29:59Z` (`2026-12-26 23:59:59 IST`)

---

## 1. Private Identity and Access Workflow (#20)
1. **Invitation & Consent Gate:**
   - Programme Owner (`B Sankar Ganesh`) sends private invitation packs containing `Participant Rules v1.0.0`, `AI-Use Policy v1.0.0`, and `Privacy & Safeguarding Notice v1.0.0`.
   - Invitees complete the private consent record (and **Guardian Consent Form** if under 18).
2. **ID Assignment & Identity Separation:**
   - Only after consent is verified, Programme Owner assigns an internal `participant_id` (`FC-001`..`FC-020`) and records the participant's chosen **pseudonymous public display name** in the **restricted Private Identity & Consent Google Sheet** (stored outside git).
   - The participant receives their `participant_id` and the private Google Form submission link via email (copying parent/guardian if minor).
3. **Access Control & Revocation:**
   - The Google Form and restricted Google Sheets are accessible **only** to `B Sankar Ganesh` (Programme Owner), `S Jayasree` (Backup Owner), and `S Sivanandan` (Independent Reviewer — submissions/scores sheet only; **no access** to the Private Identity & Consent sheet).
   - Unauthorised users attempting to view the private Google Sheets receive Google access denial.
   - To revoke a participant's access, mark their `participant_id` as `REVOKED` in the Private Identity sheet; any subsequent form submission under that ID is rejected during intake validation.
4. **Lost Invitation / Recovery:**
   - Participants who lose their `participant_id` or submission link email `b.sankarganesh@gmail.com` from their registered email address (or guardian email for minors) to receive a re-issued private reminder without exposing details publicly.

---

## 2. Structured Submission and Receipt (#22)
- **Intake Channel:** Private **Google Form** configured with the exact 13 fields from [`mission-001-schema.json`](../missions/mission-001-schema.json), pre-filled/locked for `mission_version = 1.0.0` and `dataset_version = 1.0.0`.
- **Resubmission & Version History:**
  - Participants may resubmit before `2026-12-26T18:29:59Z` using the same `participant_id`.
  - Every row in the Google Sheet is **append-only** (no silent overwrite).
  - `scripts/pilot_ops.py --ingest-csv` marks the latest valid submission before `2026-12-26T18:29:59Z` as `ACTIVE_LATEST` and marks earlier versions as `SUPERSEDED` while preserving full history.
- **Duplicate, Incomplete and Late Handling:**
  - **Duplicate (identical content):** Marked `DUPLICATE` in audit; latest timestamped valid entry remains active.
  - **Incomplete / Schema Invalid:** Flagged `INVALID`; Programme Owner notifies participant by email to resubmit before close.
  - **Late (`> 2026-12-26T18:29:59Z` unless common extension approved):** Marked `LATE_EXCLUDED`; not scored, preserved in audit log.
- **Receipt Confirmation Template (Email):**
  > **Subject:** Mission 001 Submission Receipt — `[RECEIPT_ID]`
  > **Participant ID:** `[FC-XXX]` | **Status:** `[ACTIVE_LATEST / SUPERSEDED PRIOR VERSION]`
  > **UTC Received Timestamp:** `[YYYY-MM-DDTHH:MM:SSZ]` (`[IST equivalent]`)
  > **Mission / Dataset Version:** `1.0.0` / `1.0.0`
  > If you notice any issue with this receipt, reply to `b.sankarganesh@gmail.com`.

---

## 3. Submission Audit and Administrator Export (#23)
1. **Restricted Audit Log:**
   - Every submission record carries: `receipt_id`, `participant_id`, `mission_version`, `dataset_version`, `utc_timestamp`, `submission_version`, `status`, and `sha256_payload`.
   - Reviewer assignments, review status, score changes, and administrative actions record `actor`, `utc_timestamp`, `previous_value`, `new_value`, and `reason`.
2. **Backup, Export & Restore Verification:**
   - Daily during `20–26 Dec 2026 IST`, the Programme Owner exports the restricted Google Sheet as CSV and runs `scripts/pilot_ops.py --ingest-csv` to produce an encrypted/access-restricted local JSON backup.
   - Public leaderboard JSON (`site/data/leaderboard.json`) is generated solely by `scripts/pilot_ops.py --build-leaderboard`, which strips `participant_id`, emails, legal names, and reviewer notes.
