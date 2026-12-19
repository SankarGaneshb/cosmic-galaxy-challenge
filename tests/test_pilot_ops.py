import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import pilot_ops  # noqa: E402


def _valid_row(pid: str = "FC-001", ts: str = "2026-12-20T10:00:00Z", morph: str = "Barred spiral (SBbc)") -> dict:
    return {
        "participant_id": pid,
        "utc_timestamp": ts,
        "mission_version": "1.0.0",
        "dataset_version": "1.0.0",
        "morphology_classification": morph,
        "morphology_confidence": "High",
        "feature_1": "Central stellar bar",
        "feature_1_evidence": "Bright straight yellowish-white bar crossing the central bulge with dark dust lanes.",
        "feature_2": "Two grand-design spiral arms",
        "feature_2_evidence": "Two symmetric outer arms with blue and pink H-alpha knots extending from bar ends.",
        "interpretation": "Older stars dominate the bar/bulge while blue and H-alpha knots in the arms indicate active star formation.",
        "uncertainty_or_alternative": "Stretched RGB image has no calibrated flux or WCS; foreground stars show diffraction spikes.",
        "methods_and_references": "Visual zoom inspection of ngc1300-opo0501a.jpg with supplied filter key.",
        "ai_disclosure": "None",
    }


class TestPilotOps(unittest.TestCase):
    def test_verify_provenance_passes(self):
        checksum_path = Path(__file__).resolve().parents[1] / "site" / "assets" / "ngc1300" / "checksums.sha256"
        self.assertTrue(pilot_ops.verify_provenance(checksum_path))

    def test_assign_galaxy_variant_deterministic(self):
        variants = ["VAR-A", "VAR-B", "VAR-C"]
        first = pilot_ops.assign_galaxy_variant("FC-007", variants)
        second = pilot_ops.assign_galaxy_variant("FC-007", variants)
        self.assertEqual(first, second)
        self.assertIn(first, variants)

    def test_none_field_not_coerced_and_revoked_rejected(self):
        bad_row = _valid_row("FC-003", "2026-12-20T12:00:00Z")
        bad_row["ai_disclosure"] = None
        errors = pilot_ops.validate_submission_row(bad_row)
        self.assertTrue(any("ai_disclosure" in e for e in errors))

        revoked_row = _valid_row("FC-009", "2026-12-20T12:00:00Z")
        audit = pilot_ops.ingest_submissions([revoked_row], revoked_ids={"FC-009"})
        self.assertEqual(audit[0]["status"], "REVOKED_REJECTED")

        unreg_row = _valid_row("FC-999", "2026-12-20T12:00:00Z")
        audit_unreg = pilot_ops.ingest_submissions([unreg_row], allowed_ids={"FC-001", "FC-002"})
        self.assertEqual(audit_unreg[0]["status"], "UNREGISTERED_REJECTED")

        rand_row = _valid_row("FC-482917", "2026-12-20T12:00:00Z")
        audit_rand = pilot_ops.ingest_submissions([rand_row], allowed_ids={"FC-482917"})
        self.assertEqual(audit_rand[0]["status"], "ACTIVE_LATEST")

    def test_common_extension_close_utc_override(self):
        ext_close = pilot_ops.parse_utc("2026-12-29T18:29:59Z")
        row = _valid_row("FC-004", "2026-12-28T10:00:00Z")
        audit = pilot_ops.ingest_submissions([row], close_utc=ext_close)
        self.assertEqual(audit[0]["status"], "ACTIVE_LATEST")

    def test_resubmission_supersedes_and_late_excluded(self):
        rows = [
            _valid_row("FC-001", "2026-12-20T10:00:00Z", "Spiral"),
            _valid_row("FC-001", "2026-12-21T10:00:00Z", "Barred spiral (SBbc)"),
            _valid_row("FC-001", "2026-12-26T18:30:00Z", "Late edit"),
        ]
        audit = pilot_ops.ingest_submissions(rows)
        self.assertEqual([r["status"] for r in audit], ["SUPERSEDED", "ACTIVE_LATEST", "LATE_EXCLUDED"])
        self.assertEqual([r["submission_version"] for r in audit], [1, 2, 3])

    def test_provisional_leaderboard_strips_private_fields(self):
        board = pilot_ops.build_provisional_leaderboard(
            [
                {
                    "participant_id": "FC-001",
                    "email": "secret@example.com",
                    "pseudonym": "Orion-7",
                    "review_status": "Reviewed (Provisional)",
                    "total_score": 88,
                },
                {
                    "participant_id": "FC-002",
                    "pseudonym": "Vega-3",
                    "review_status": "Pending",
                    "total_score": 99,
                },
            ],
            "2026-12-22T12:00:00Z",
        )
        raw = str(board)
        self.assertNotIn("FC-001", raw)
        self.assertNotIn("secret@example.com", raw)
        self.assertEqual(board["entries"][0]["pseudonym"], "Orion-7")
        self.assertIsNone(board["entries"][1]["provisional_score"])

    def test_final_ranking_tie_breaks_and_pending_exclusion(self):
        res = pilot_ops.rank_final_verified(
            [
                {
                    "pseudonym": "Alpha",
                    "review_status": "Verified",
                    "scientific_correctness": 32,
                    "evidence_and_reasoning": 22,
                    "interpretation": 18,
                    "methodology_and_reproducibility": 9,
                    "clarity": 9,
                },
                {
                    "pseudonym": "Beta",
                    "review_status": "Verified",
                    "scientific_correctness": 34,
                    "evidence_and_reasoning": 21,
                    "interpretation": 17,
                    "methodology_and_reproducibility": 9,
                    "clarity": 9,
                },
                {
                    "pseudonym": "Gamma",
                    "review_status": "Verified",
                    "scientific_correctness": 34,
                    "evidence_and_reasoning": 21,
                    "interpretation": 17,
                    "methodology_and_reproducibility": 9,
                    "clarity": 9,
                },
                {
                    "pseudonym": "Delta",
                    "review_status": "Verified",
                    "dispute_open": True,
                    "scientific_correctness": 35,
                    "evidence_and_reasoning": 25,
                    "interpretation": 20,
                    "methodology_and_reproducibility": 10,
                    "clarity": 10,
                },
            ]
        )
        ranked = res["ranked"]
        self.assertEqual([(r["pseudonym"], r["rank"]) for r in ranked], [("Beta", 1), ("Gamma", 1), ("Alpha", 3)])
        self.assertEqual([p["pseudonym"] for p in res["pending"]], ["Delta"])


if __name__ == "__main__":
    unittest.main()
