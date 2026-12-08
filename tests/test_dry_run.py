import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import pilot_ops  # noqa: E402


class TestEndToEndDryRun(unittest.TestCase):
    def test_full_pilot_dry_run_pipeline(self):
        """Simulate invitee submission, resubmission, late entry, backup restore, review, leaderboard, and final rank."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            csv_path = tmp_dir / "form_export.csv"
            audit_path = tmp_dir / "audit_backup.json"

            fieldnames = [
                "participant_id",
                "utc_timestamp",
                "mission_version",
                "dataset_version",
                "morphology_classification",
                "morphology_confidence",
                "feature_1",
                "feature_1_evidence",
                "feature_2",
                "feature_2_evidence",
                "interpretation",
                "uncertainty_or_alternative",
                "methods_and_references",
                "ai_disclosure",
            ]
            rows = [
                {
                    "participant_id": "FC-001",
                    "utc_timestamp": "2026-12-20T09:15:00Z",
                    "mission_version": "1.0.0",
                    "dataset_version": "1.0.0",
                    "morphology_classification": "Spiral galaxy",
                    "morphology_confidence": "Medium",
                    "feature_1": "Central bulge",
                    "feature_1_evidence": "Bright yellowish central region surrounded by dark dust lanes.",
                    "feature_2": "Two spiral arms",
                    "feature_2_evidence": "Two symmetric outer arms with blue star-forming knots.",
                    "interpretation": "Active star formation in the outer arms compared to older central stars.",
                    "uncertainty_or_alternative": "Could be barred spiral; RGB stretch limits quantitative flux.",
                    "methods_and_references": "Visual zoom inspection of ngc1300-opo0501a.jpg.",
                    "ai_disclosure": "None",
                },
                {
                    "participant_id": "FC-001",
                    "utc_timestamp": "2026-12-21T14:00:00Z",
                    "mission_version": "1.0.0",
                    "dataset_version": "1.0.0",
                    "morphology_classification": "Barred spiral galaxy (SBbc)",
                    "morphology_confidence": "High",
                    "feature_1": "Prominent central stellar bar",
                    "feature_1_evidence": "Straight yellowish-white bar crossing the bulge with curving dark dust lanes.",
                    "feature_2": "Grand-design spiral arms",
                    "feature_2_evidence": "Two symmetric outer arms with blue F435W and pink F658N knots.",
                    "interpretation": "Older stellar population in bar/bulge; young star formation along spiral arms.",
                    "uncertainty_or_alternative": "No embedded WCS or calibrated flux; foreground stars have diffraction spikes.",
                    "methods_and_references": "Visual zoom inspection with filter key in Mission 001 provenance.",
                    "ai_disclosure": "None",
                },
                {
                    "participant_id": "FC-002",
                    "utc_timestamp": "2026-12-26T18:30:05Z",
                    "mission_version": "1.0.0",
                    "dataset_version": "1.0.0",
                    "morphology_classification": "Barred spiral",
                    "morphology_confidence": "High",
                    "feature_1": "Central bar",
                    "feature_1_evidence": "Bright linear bar across the centre of the galaxy.",
                    "feature_2": "Outer arms",
                    "feature_2_evidence": "Two spiral arms extending from the ends of the bar.",
                    "interpretation": "Barred spiral structure with star-forming regions in the outer arms.",
                    "uncertainty_or_alternative": "Dust obscuration in the inner bar region.",
                    "methods_and_references": "Visual inspection.",
                    "ai_disclosure": "None",
                },
            ]
            with csv_path.open("w", encoding="utf-8", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)

            with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
                loaded_rows = list(csv.DictReader(fh))
            audit = pilot_ops.ingest_submissions(loaded_rows)
            audit_path.write_text(json.dumps(audit, indent=2), encoding="utf-8")

            # Verify backup restore
            restored = json.loads(audit_path.read_text(encoding="utf-8"))
            self.assertEqual([r["status"] for r in restored], ["SUPERSEDED", "ACTIVE_LATEST", "LATE_EXCLUDED"])

            # Verify provisional leaderboard strips PII
            board = pilot_ops.build_provisional_leaderboard(
                [
                    {
                        "participant_id": "FC-001",
                        "pseudonym": "Andromeda-1",
                        "review_status": "Verified",
                        "total_score": 93,
                    }
                ],
                "2026-12-27T00:00:00Z",
            )
            self.assertNotIn("FC-001", json.dumps(board))
            self.assertEqual(board["entries"][0]["pseudonym"], "Andromeda-1")

            # Verify final ranking
            final_res = pilot_ops.rank_final_verified(
                [
                    {
                        "pseudonym": "Andromeda-1",
                        "review_status": "Verified",
                        "scientific_correctness": 33,
                        "evidence_and_reasoning": 24,
                        "interpretation": 18,
                        "methodology_and_reproducibility": 9,
                        "clarity": 9,
                    }
                ]
            )
            self.assertEqual(final_res["ranked"][0]["rank"], 1)
            self.assertEqual(final_res["ranked"][0]["total_score"], 93)


if __name__ == "__main__":
    unittest.main()
