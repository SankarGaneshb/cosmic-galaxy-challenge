# Mission 001 — Equivalent-Difficulty & Optional Variant Galaxy Assignments

- **Version:** `v1.0.0`
- **Issue:** #19 (`[P1][Should]`)
- **Status:** Drafted for Independent Astronomy Reviewer (`S Sivanandan`) sign-off

---

## 1. Pilot Assignment Model (Default vs. Optional)
- **Baseline (Default for All Participants):** **NGC 1300** (`opo0501a`, HST ACS/WFC) — mandatory baseline so all 10–20 Founding Circle participants can be calibrated on one shared dataset.
- **Optional Variant / Experienced Track:** Experienced or expert participants may **optionally** opt in to an equivalent-difficulty or higher-complexity galaxy variant, while keeping NGC 1300 as the standard path for all others.

## 2. Common Difficulty Rubric (5 Criteria)
Every candidate variant must be scored (1 = Low difficulty, 3 = Moderate, 5 = High) across:
1. **Morphological Class Clarity:** Bar/arm visibility vs. ambiguous inclination or dust obscuration.
2. **Feature & Contrast Richness:** Visibility of dust lanes, H II / blue star-forming knots, and core structure.
3. **Field Clutter:** Density of foreground Milky Way stars (diffraction spikes) and background galaxies.
4. **Angular Scale & Resolution:** HST ACS/WFC or comparable resolution covering the full galaxy.
5. **Provenance & Limitations Clarity:** CC BY 4.0 / public-domain availability, filter documentation, and clear unsupported-inference boundaries.

## 3. Candidate Variant Set
| Variant ID | Target | Instrument / Archive | Intended Track | Provenance Status |
|---|---|---|---|---|
| `VAR-A` *(Default)* | **NGC 1300** (`opo0501a`) | HST ACS/WFC (`F435W`, `F555W`, `F814W`, `F658N`) | Baseline (all participants) | **Verified & Downloaded** (`ngc-1300-provenance.md`) |
| `VAR-B` *(Optional)* | **NGC 1672** (`heic0706a`) | HST ACS/WFC (`F435W`, `F550M`, `F814W`, `F658N`) | Optional equivalent barred spiral | Pending download, SHA-256 & `S Sivanandan` review |
| `VAR-C` *(Optional)* | **NGC 628 / M74** (`heic0719a`) | HST ACS/WFC (`F435W`, `F555W`, `F814W`, `F658N`) | Optional grand-design spiral / higher-clutter field | Pending download, SHA-256 & `S Sivanandan` review |

> [!IMPORTANT]
> No variant (`VAR-B`, `VAR-C`) may go live until its exact asset is downloaded, SHA-256 checksummed, and independently signed off by `S Sivanandan` under the same provenance gate as #16.

## 4. Reproducible Assignment & Score Comparability
- **Deterministic Assignment:** When assigning across a multi-galaxy cohort, use `assign_galaxy_variant(participant_id, variants, salt)` in `scripts/pilot_ops.py` (`SHA-256(participant_id + "|" + salt) mod len(variants)`), ensuring 100% reproducibility.
- **Comparability & Normalisation:**
  - All variants use the exact same 100-point rubric (`35 / 25 / 20 / 10 / 10`).
  - For small pilot cohorts ($N \le 20$), do **not** apply statistical z-score rescaling; instead, `S Sivanandan` reviews cross-variant score distributions and documents any variant-difficulty notes in the pilot evaluation report.

## 5. Independent Astronomy Reviewer Sign-Off
- **Reviewer (`S Sivanandan`):** ___________________________
- **Date (UTC):** ___________________________
