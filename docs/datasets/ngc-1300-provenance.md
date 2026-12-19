# Dataset Provenance Manifest — Mission 001 (NGC 1300)

- **Dataset Version:** `v1.0.0`
- **Mission:** Mission 001 — Galaxy Detective
- **Issue:** #16
- **Retrieval Date (UTC):** `2026-12-08T13:30:59Z`
- **Status:** Prepared for Independent Astronomy Reviewer sign-off (`S Sivanandan`)

---

## 1. Target and Observation Identifiers
- **Target Object:** **NGC 1300** (barred spiral galaxy in constellation Eridanus)
- **Coordinates (J2000):** RA `03h 19m 40.62s`, Dec `-19° 24' 43.38"`
- **Observatory / Instrument:** Hubble Space Telescope (HST) — Advanced Camera for Surveys, Wide Field Channel (**ACS/WFC**)
- **ESA/Hubble Release Identifier:** `opo0501a` (released 11 January 2005)
- **Source Archive & Public URLs:**
  - ESA/Hubble archive page: https://esahubble.org/images/opo0501a/
  - Direct image asset URL: https://cdn.esahubble.org/archives/images/large/opo0501a.jpg

## 2. Licence and Usage Terms
- **Licence:** Creative Commons Attribution 4.0 International (**CC BY 4.0**) via ESA/Hubble; NASA/STScI public domain.
- **Required Credit:** *NASA, ESA, and The Hubble Heritage Team (STScI/AURA)*.
- **Compatibility:** Explicitly permits educational, non-commercial, and analytical display and inspection by pilot participants.

## 3. Original vs. Processed Product Distinction
- **Original Data:** Raw/calibrated single-band FITS exposures from HST ACS/WFC (`F435W`, `F555W`, `F814W`, `F658N`) archived in MAST. *(Not redistributed in the pilot pack; Mission 001 requires no FITS software.)*
- **Released Participant Asset:** **Processed colour-composite mosaic** (`ngc1300-opo0501a.jpg`), created by combining four ACS/WFC filters into a human-visible RGB representation:
  - **Blue channel:** `F435W` (*B* band, optical blue)
  - **Green channel:** `F555W` (*V* band, optical visual)
  - **Red channel:** `F814W` (*I* band, near-infrared) + `F658N` (Hα + [N II] narrow-band)
- **Processing Implications:** Colour contrast, dynamic range stretching, and mosaic stitching have been applied for visual clarity; pixel values in the JPEG are **non-linear stretched RGB intensities**, **not** calibrated flux units (e.g., Janskys or erg/s/cm²/Å).

## 4. Technical Specification & Asset Checksums
| Property | Value |
|---|---|
| **Released File** | [`site/assets/ngc1300/ngc1300-opo0501a.jpg`](../../site/assets/ngc1300/ngc1300-opo0501a.jpg) |
| **Checksum Manifest** | [`site/assets/ngc1300/checksums.sha256`](../../site/assets/ngc1300/checksums.sha256) |
| **Format** | JPEG (RGB, 8-bit per channel) |
| **Dimensions** | `6637 × 3787` pixels (`13,094,774` bytes) |
| **Field of View (FOV)** | Approximately `5.54 × 3.16` arcminutes (published ESA/Hubble metadata) |
| **WCS / Orientation** | Published press-release JPEG does **not** embed FITS WCS headers; exact North/East compass orientation is **not** overlaid on the participant asset and must not be assumed by participants. |
| **SHA-256 Checksum** | `2545384BEA9E6D6C1BF15031CB1A20548A4E4B66EDBFD61E5A9A33C5F52065B7` |

## 5. Data Dictionary (Participant-Facing)
- **Morphology & Structure:** Bright central core/bulge with an inner grand-design spiral structure, prominent straight stellar bar, two primary outer spiral arms, dark dust lanes tracing the bar and inner arms, bright blue knots (young star-forming regions), and reddish/pinkish knots (`Hα` emission from ionised gas).
- **Field Objects:** Point sources with diffraction spikes are **foreground Milky Way stars**; small extended smudges/spirals/ellipses in the periphery are **distant background galaxies**, not satellites of NGC 1300.

## 6. Known Artefacts, Limitations and Unsupported Inferences
- **Known Artefacts & Limitations:**
  - Foreground Milky Way stars show 4-point **diffraction spikes** from HST secondary mirror support struts.
  - JPEG compression and non-linear colour stretching prevent quantitative aperture photometry or flux-ratio measurements.
  - Dust extinction obscures parts of the inner bar and spiral arms.
  - Absence of embedded WCS means exact angular separation or absolute physical size cannot be measured directly from pixel coordinates alone without external calibration.
- **Scientifically Unsupported Inferences (Do NOT ask or reward):**
  - Exact stellar mass, dark matter halo mass, or rotation curve velocity.
  - Spectroscopic redshift, exact distance, or chemical metallicity.
  - Exact star-formation rate (SFR) in $M_\odot\,\mathrm{yr}^{-1}$.

## 7. Independent Astronomy Reviewer Sign-Off
- **Reviewer:** S Sivanandan (`sivanandansankarganesh@gmail.com`)
- **Review Scope:** Scientific suitability of `ngc1300-opo0501a.jpg` (`v1.0.0`) for Mission 001, accuracy of provenance/limitations, and appropriateness of expected participant claims.
- **Decision:** `[x] Approved` / `[ ] Changes Requested`
- **Signature & Date (UTC):** S Sivanandan (via approval email, `2026-12-19T12:46:46Z`)
