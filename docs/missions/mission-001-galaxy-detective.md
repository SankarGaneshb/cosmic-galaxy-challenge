# Mission 001 — Galaxy Detective

- **Mission Version:** `1.0.0`
- **Dataset Version:** `1.0.0` ([NGC 1300 Provenance Manifest](../datasets/ngc-1300-provenance.md), asset `ngc1300-opo0501a.jpg`)
- **Pilot Window:** `2026-12-20 00:00:00 IST` (`2026-12-19T18:30:00Z`) to `2026-12-26 23:59:59 IST` (`2026-12-26T18:29:59Z`)
- **Expected Effort:** Approximately **15–25 minutes** (no coding or specialist software required)
- **Status:** Frozen for Independent Astronomy Reviewer sign-off (Issue #17)

---

## 1. Mission Question
**What can you infer about a galaxy from its observable structure and supporting scientific evidence?**

## 2. Supplied Evidence
You are examining a genuine Hubble Space Telescope (ACS/WFC) colour-composite observation of **NGC 1300** (`opo0501a`), constructed from four filters:
- **Blue:** `F435W` (*B* band, optical blue)
- **Green:** `F555W` (*V* band, optical visual)
- **Red:** `F814W` (*I* band, near-infrared) + `F658N` (Hα + [N II] narrow-band)

> [!IMPORTANT]
> **Observation vs. Interpretation:**
> - **Direct observation:** What you can see directly in the image (e.g., shape of the core, straight bar, spiral arms, dark dust lanes, blue knots, pinkish knots, foreground stars with diffraction spikes, background galaxies).
> - **Interpretation:** What those features may physically suggest (e.g., active star formation in blue/Hα knots, dust obscuring background starlight), bounded by what the image actually supports.
> - **Do NOT infer unsupported quantities:** You cannot measure exact stellar mass, dark matter mass, spectroscopic redshift, exact distance, or star-formation rate from this stretched RGB image alone.

## 3. Participant Tasks
1. **Classify the galaxy's morphology** (e.g., barred spiral, grand-design spiral, etc.) and state your confidence (`High`, `Medium`, or `Low`).
2. **Identify at least two distinct observable features** in the supplied image.
3. **Explain the visual evidence** in the image that supports your classification and each feature (describe location, colour, structure, or contrast).
4. **Provide a bounded interpretation** of what those observed features suggest about the galaxy's structure or activity.
5. **State at least one limitation, uncertainty, or plausible alternative explanation** (e.g., projection/inclination effects, dust obscuration, foreground/background confusion, or non-linear colour stretching).
6. **Disclose your methods, references, and any AI tools used** (or explicitly state `None`).

## 4. Structured Submission Fields & Validation Rules
Submissions are collected via the private Mission 001 Google Form using your assigned pseudonymous `Participant ID` (`FC-001`..`FC-020`). You may resubmit via the same form using the same `participant_id` before `2026-12-26T18:29:59Z` (`2026-12-26 23:59:59 IST`); the latest valid submission supersedes prior versions while preserving audit history. Formal schema: [`mission-001-schema.json`](mission-001-schema.json).

| Field | Required? | Validation / Guidance |
|---|---|---|
| `participant_id` | Yes | Assigned ID matching `^FC-[0-9]{3}$` (never your email or legal name) |
| `mission_version` | Yes | `1.0.0` (pre-filled in form) |
| `dataset_version` | Yes | `1.0.0` (pre-filled in form) |
| `morphology_classification` | Yes | 3–120 characters (e.g., "Barred spiral galaxy (SBbc)") |
| `morphology_confidence` | Yes | One of: `High`, `Medium`, `Low` |
| `feature_1` | Yes | Short name of first observable feature (5–150 characters) |
| `feature_1_evidence` | Yes | Specific visual evidence from the image (20–1500 characters) |
| `feature_2` | Yes | Short name of second observable feature (5–150 characters) |
| `feature_2_evidence` | Yes | Specific visual evidence from the image (20–1500 characters) |
| `interpretation` | Yes | Bounded scientific interpretation (30–2500 characters) |
| `uncertainty_or_alternative` | Yes | At least one limitation, uncertainty, or alternative (20–1500 characters) |
| `methods_and_references` | Yes | Visual inspection steps and any references used (5–1000 characters) |
| `ai_disclosure` | Yes | Tool(s), purpose, and material contribution, or `"None"` (4–1000 characters) |

## 5. Scoring Summary (100 Points)
- **Scientific correctness:** 35
- **Evidence and reasoning:** 25
- **Interpretation:** 20
- **Methodology and reproducibility:** 10
- **Clarity:** 10

Submission speed is **not** scored. AI use is **not** penalised or rewarded. All final scores require human verification.

## 6. Independent Astronomy Reviewer Sign-Off
- **Reviewer:** S Sivanandan (`sivanandansankarganesh@gmail.com`)
- **Decision:** `[x] Approved` / `[ ] Changes Requested`
- **Signature & Date (UTC):** S Sivanandan (via approval email, `2026-12-19T12:46:46Z`)
