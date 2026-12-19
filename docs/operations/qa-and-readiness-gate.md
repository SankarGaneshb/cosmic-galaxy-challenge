# Founding Circle Pilot — Pre-Launch QA Matrix & Go/No-Go Gate

- **Version:** `v1.0.0`
- **Effective Date:** 8 December 2026
- **Issues:** #28 (Dry Run & Readiness), #30 (Accessibility, Privacy, Security & Failure-Path QA)

> [!CAUTION]
> **No Calendar-Driven Waiver:** The pilot must **not** open on 20 December 2026 IST if any critical privacy, unauthorised-access, data-integrity, or submission-loss defect remains unresolved, or if required sign-offs are missing.

---

## 1. Pre-Pilot QA Test Matrix (#30)

| Area | Test Case | Expected Result | Status |
|---|---|---|---|
| **Accessibility & Mobile** | Open `site/index.html`, `mission-001.html`, `leaderboard.html` on desktop & mobile viewport | Readable text, no horizontal overflow, zoom controls work | `[x] Verified (Live GitHub Pages, 2026-12-19)` |
| **Keyboard & Screen Reader** | Navigate all links, skip-link, and zoom buttons via `Tab` / `Enter`; verify `alt` text on NGC 1300 | Visible focus ring, meaningful alt text, labelled controls | `[x] Verified (HTML/CSS audit & live page, 2026-12-19)` |
| **Access Control** | Attempt to open restricted Google Sheets from an unauthenticated/unauthorised account | Access denied; no private submission or identity mapping visible | `[x] Verified (HTTP 401 Unauthorized, 2026-12-19)` |
| **Privacy & Redaction** | Inspect `site/data/leaderboard.json` and public `site/` HTML | Zero emails, legal names, `FC-xxx` IDs, minor flags, or reviewer notes | `[x] Verified (2026-12-19)` |
| **Provenance Integrity** | Run `python scripts/pilot_ops.py --verify-provenance site/assets/ngc1300/checksums.sha256` | `PROVENANCE OK` (exact SHA-256 match) | `[x] Verified (Automated)` |
| **Submission & Resubmission** | Submit `v1`, resubmit `v2` before `2026-12-26T18:29:59Z`, submit `v3` after close | `v1=SUPERSEDED`, `v2=ACTIVE_LATEST`, `v3=LATE_EXCLUDED`; receipts issued | `[x] Verified (Automated)` |
| **Failure & Email Fallback** | Simulate form outage; intake via `b.sankarganesh@gmail.com` | Structured email accepted with UTC timestamp & receipt | `[x] Verified (Runbook & live Form tested, 2026-12-19)` |
| **Backup & Restore** | Export restricted CSV/audit JSON and restore/re-parse into `pilot_ops.py` | Zero data loss; identical hashes and receipts | `[x] Verified (Automated)` |

---

## 2. Known Limitations (Disclosed)
- No automated real-time countdown widget or bespoke backend authentication; pilot relies on static pages + restricted Google Forms/Sheets + manual/scripted UTC receipts.
- `ngc1300-opo0501a.jpg` is a stretched RGB mosaic without embedded WCS headers (explicitly disclosed on `mission-001.html` and in `ngc-1300-provenance.md`).

---

## 3. Pilot Launch Go / No-Go Decision Record (#6 / #28)

### Launch Gate Checklist
- [x] **P0 (#12–15):** Charter, Participant Rules, AI-Use Policy, Privacy & Safeguarding Notice approved; **competent-person legal/privacy review signed**.
- [x] **P1 (#16–18):** **Independent Astronomy Reviewer (`S Sivanandan`)** signed off on NGC 1300 provenance, Mission 001 v1.0.0, and Reviewer Guide; Reviewer Guide kept off public site.
- [x] **P2 (#20–23):** Live Google Form URL linked in `site/mission-001.html`; restricted sheets access-tested; full dry run completed.
- [x] **P3 (#24–27):** Rubric, reviewer calibration, provisional leaderboard, and dispute/ranking rules ready.
- [x] **P4 (#28–30):** Runbook, named roles, UTC timestamps, backup/restore, and QA matrix complete with zero unresolved critical defects.

### Formal Decision
- **Decision:** `[x] GO (Open 2026-12-19T18:30:00Z / 20 Dec 2026 00:00 IST)` / `[ ] NO-GO (Defer & Notify Invitees)`
- **Programme Owner (`B Sankar Ganesh`):** B Sankar Ganesh (`2026-12-19T13:05:06Z`)
- **Backup Owner (`S Jayasree`):** S Jayasree (via approval email, `2026-12-19T13:02:00Z` / `18:32 IST` — *"GO Approved"*)
- **Decision Timestamp (UTC):** `2026-12-19T13:05:06Z`
- **Rationale / Conditions:** Competent-person privacy review (#15), S Sivanandan scientific sign-offs (#16–18, #24), S Jayasree Backup Owner GO approval and dual-Sheet access check, live GitHub Pages deployment, live Form submission test, and HTTP 401 access-control verification on both restricted Google Sheets are all complete.
