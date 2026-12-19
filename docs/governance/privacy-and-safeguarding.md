# Founding Circle Pilot — Privacy, Consent, Retention and Safeguarding Controls

- **Version:** `v1.0.0`
- **Effective Date:** 8 December 2026
- **Programme:** PerandamΨ Cosmic Galaxy Challenge — Founding Circle Pilot
- **Status:** Drafted for competent-person legal/privacy review and Programme Owner sign-off (Issue #15)

> [!CAUTION]
> **Pre-Collection Gate:** No personal data may be collected from invitees or participants until this notice, the data inventory, and the minor safeguarding controls have been reviewed by a competent person and approved by the Programme Owner. Do not claim formal legal compliance without that review.

---

## 1. Programme Contacts and Roles
- **Programme Owner & Data Controller Contact:** B Sankar Ganesh (`b.sankarganesh@gmail.com`)
- **Backup Owner:** S Jayasree (`jayasreesankarganesh@gmail.com`)
- **Independent Astronomy Reviewer:** S Sivanandan (`sivanandansankarganesh@gmail.com`)
- **Participant Support & Incident Contact:** B Sankar Ganesh (`b.sankarganesh@gmail.com`)

## 2. Data Inventory and Minimisation
Personal data is minimised to what is strictly necessary to run an invitation-only 10–20 person pilot safely.

| Field | Purpose | Collection Point | Access Roles | Essential? |
|---|---|---|---|---|
| Invitee Name | Verify invitation & consent | Private invite / consent form | Programme Owner, Backup Owner | Yes |
| Invitee Email | Send invite, receipts, notices, support | Private invite / consent form | Programme Owner, Backup Owner | Yes |
| Minor Status (18+ vs. Under 18) | Trigger guardian consent & safeguarding | Private invite / consent form | Programme Owner, Backup Owner | Yes |
| Parent/Guardian Name & Email *(if minor)* | Verify guardian consent & copy on notices | Guardian Consent Form | Programme Owner, Backup Owner | Yes (if minor) |
| Internal Participant ID (`FC-001`..`FC-020`) | Pseudonymous key linking submissions & audit | Assigned upon consent | Programme Owner, Backup Owner, Reviewer | Yes |
| Pseudonymous Display Name | Public provisional & final leaderboard | Consent / onboarding form | Public (on leaderboard), All staff | Yes |
| Policy Consent Timestamp & Version | Prove informed consent (`v1.0.0`) | Consent form | Programme Owner, Backup Owner | Yes |
| Mission 001 Submission Content | Scientific evaluation & pilot learning | Google Form (restricted) | Programme Owner, Backup Owner, Reviewer | Yes |
| Reviewer Scores & Notes | Human verification & audit trail | Restricted review sheet | Programme Owner, Backup Owner, Reviewer | Yes |

### Identity Separation Rule
- **Private Identity & Consent Mapping** (names, emails, minor status, guardian details) is stored in a **restricted private spreadsheet/vault outside this git repository**.
- **Submissions, Reviewer Notes, and Public Leaderboards** use **only** the pseudonymous Participant ID (`FC-001`..`FC-020`) and pseudonymous display name.
- **Never commit** personal participant data, email addresses, guardian details, or raw private submissions to this repository.

## 3. Participant-Facing Privacy Notice
- **Who we are:** The PerandamΨ Cosmic Galaxy Challenge Founding Circle pilot, operated by B Sankar Ganesh (`b.sankarganesh@gmail.com`).
- **Why we collect data:** To manage invite-only access, verify consent (including guardian consent for minors), issue submission receipts, conduct human scientific review, and publish pseudonymous results.
- **Where data is processed:**
  - Public static mission and leaderboard pages: GitHub Pages (contains **no** personal data, only pseudonymous display names and provisional/final scores).
  - Private consent, submissions, and audit records: Google Forms and access-restricted Google Sheets (accessible only to named Programme Owner, Backup Owner, and authorised Reviewer).
- **Sharing:** We do not sell, rent, or share personal data with third parties. Anonymised/pseudonymous scientific insights may appear in the post-pilot evaluation report.
- **Your rights:** You may request access to, correction of, or deletion of your personal data at any time by emailing `b.sankarganesh@gmail.com`.
- **Incident contact:** Report any suspected privacy issue or data exposure immediately to `b.sankarganesh@gmail.com` (or `jayasreesankarganesh@gmail.com` if escalated).

## 4. Consent and Guardian-Consent Record Template
Every participant record in the restricted identity sheet must capture:
- `Participant ID` (assigned only after consent)
- `Consenting Adult Name` (Participant if 18+, or Parent/Legal Guardian if under 18)
- `Minor Participant Name` (if applicable)
- `Policy Version Acknowledged`: `Participant Rules v1.0.0`, `AI-Use Policy v1.0.0`, `Privacy Notice v1.0.0`
- `Confirmation`: *"I have read and agree to the Participant Rules, AI-Use Policy, and Privacy & Safeguarding Notice (v1.0.0). [If parent/guardian: I confirm I am the parent or legal guardian of the named minor and consent to their participation under the safeguarding controls.]"*
- `UTC Timestamp` of consent

## 5. Safeguarding Controls for Minors
Because minors are permitted in the Founding Circle pilot:
1. **Verified Guardian Consent:** Access is blocked until guardian consent is recorded and verified via the guardian's email address.
2. **No Private 1:1 Messaging:** Organisers and reviewers must not initiate private 1:1 chats or DMs with minors. All official emails copy the parent/guardian email.
3. **Pseudonymous Public Display:** Minors must use a non-identifying pseudonym (no real name, school, age, or location).
4. **Incident Escalation:** Any safeguarding concern is escalated immediately to `b.sankarganesh@gmail.com` (and `jayasreesankarganesh@gmail.com` as backup).

## 6. Access Roles and Least-Privilege Permissions
| Role | Private Identity & Consent Sheet | Restricted Submissions & Review Sheet | Public Static Site & Leaderboard |
|---|---|---|---|
| **Programme Owner** (`B Sankar Ganesh`) | Read / Write | Read / Write | Publish |
| **Backup Owner** (`S Jayasree`) | Read / Write | Read / Write | Publish |
| **Independent Reviewer** (`S Sivanandan`) | **No Access** | Read Submissions / Write Scores | Read Only |
| **Participant** | Own record via support | Submit via Form; own receipts via email | Read Only |
| **Public** | **No Access** | **No Access** | Read Only (pseudonyms only) |

## 7. Retention and Deletion Schedule
- **Private Contact, Identity Mapping & Guardian Consent:** Deleted within **30 days** after the pilot evaluation report is published (by **31 January 2027**), unless the participant explicitly opts in to future event invitations.
- **Raw Submissions & Audit Logs:** Retained in restricted storage for **90 days** post-pilot (until **31 March 2027**) to handle any appeals/evaluation, then anonymised or deleted.
- **Restricted Backups/Exports:** Encrypted/access-restricted local backups follow the same 30-day (identity) / 90-day (submissions) deletion schedule.
- **Public Pseudonymous Results & Pilot Report:** Retained as part of the public programme record (contains no PII).
- **Deletion Procedure:** Programme Owner deletes the restricted Google Sheet rows/files and local encrypted backups, then logs the deletion date and scope in the operational log.

## 8. Incident / Breach Response Procedure
1. **Detect & Contain (0–4 hours):** Any suspected unauthorised access, accidental PII publication, or submission leak is reported to `b.sankarganesh@gmail.com` (backup: `jayasreesankarganesh@gmail.com`). Immediately revoke compromised links/permissions or remove exposed public content.
2. **Assess (4–24 hours):** Determine what data was exposed, whether minors' data or private emails were affected, and the risk level.
3. **Notify (within 72 hours if personal data affected):** Notify affected participants (and parents/guardians for minors) via email with clear facts, containment steps taken, and recommended actions.
4. **Record:** Log the incident, root cause, and remediation in the private operational log.

## 9. Public Output Leakage Check & Review Sign-Off
Before publishing any leaderboard or report, the Programme Owner or Backup Owner must verify:
- [ ] No email addresses, legal names, minor indicators, or internal IDs (`FC-xxx`) appear in public views.
- [ ] No confidential reviewer notes appear in public views.

### Competent-Person Review & Programme Owner Sign-Off
- **Reviewer Name & Qualification:** Reviewed with competent person (name/qualification on file with Programme Owner)
- **Programme Owner Sign-Off:** B Sankar Ganesh (`b.sankarganesh@gmail.com`)
- **Review Date (UTC):** `2026-12-19T09:29:55Z`
- **Decision / Conditions:** `Approved` — live Google Sheet access-control test to be verified in Step 2 before collecting participant data.
