"""Operational utilities for PerandamPsi Cosmic Galaxy Challenge pilot."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

OPEN_UTC = datetime(2026, 12, 19, 18, 30, 0, tzinfo=timezone.utc)
CLOSE_UTC = datetime(2026, 12, 26, 18, 29, 59, tzinfo=timezone.utc)
PARTICIPANT_ID_RE = re.compile(r"^FC-([0-9]{3}|[0-9]{6})$")

REQUIRED_TEXT_BOUNDS: dict[str, tuple[int, int]] = {
    "morphology_classification": (3, 120),
    "feature_1": (5, 150),
    "feature_1_evidence": (20, 1500),
    "feature_2": (5, 150),
    "feature_2_evidence": (20, 1500),
    "interpretation": (30, 2500),
    "uncertainty_or_alternative": (20, 1500),
    "methods_and_references": (5, 1000),
    "ai_disclosure": (4, 1000),
}
CONFIDENCE_VALUES = {"High", "Medium", "Low"}


def parse_utc(ts: str) -> datetime:
    """Parse an ISO-8601 UTC timestamp string (accepts trailing Z or +00:00)."""
    norm = ts.strip()
    if norm.endswith("Z"):
        norm = norm[:-1] + "+00:00"
    dt = datetime.fromisoformat(norm)
    if dt.tzinfo is None:
        raise ValueError(f"Timestamp missing timezone: {ts}")
    return dt.astimezone(timezone.utc)


def validate_submission_row(row: dict[str, Any]) -> list[str]:
    """Validate a submission dictionary against Mission 001 v1.0.0 schema rules."""
    errors: list[str] = []
    pid = str(row.get("participant_id", "")).strip()
    if not PARTICIPANT_ID_RE.match(pid):
        errors.append("Invalid participant_id (expected FC-XXX)")
    if str(row.get("mission_version", "")).strip() != "1.0.0":
        errors.append("mission_version must be 1.0.0")
    if str(row.get("dataset_version", "")).strip() != "1.0.0":
        errors.append("dataset_version must be 1.0.0")
    conf = str(row.get("morphology_confidence", "")).strip()
    if conf not in CONFIDENCE_VALUES:
        errors.append("morphology_confidence must be High, Medium, or Low")
    for field, (min_len, max_len) in REQUIRED_TEXT_BOUNDS.items():
        val = str(row.get(field) or "").strip()
        if len(val) < min_len or len(val) > max_len:
            errors.append(f"{field} length {len(val)} outside [{min_len}, {max_len}]")
    return errors


def make_receipt_id(participant_id: str, utc_ts: datetime, version_num: int) -> str:
    """Generate a deterministic, unique receipt identifier."""
    digest = hashlib.sha256(
        f"{participant_id}|{utc_ts.isoformat()}|{version_num}".encode("utf-8")
    ).hexdigest()[:6].upper()
    return f"REC-{utc_ts.strftime('%Y%m%d')}-{participant_id}-{digest}"


def assign_galaxy_variant(
    participant_id: str, variants: list[str], salt: str = "fc-2026"
) -> str:
    """Deterministically assign a galaxy variant from a non-empty list."""
    if not variants:
        raise ValueError("variants must be non-empty")
    digest = hashlib.sha256(f"{participant_id}|{salt}".encode("utf-8")).hexdigest()
    return variants[int(digest, 16) % len(variants)]


def ingest_submissions(
    rows: list[dict[str, Any]],
    close_utc: datetime = CLOSE_UTC,
    revoked_ids: set[str] | None = None,
    allowed_ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Ingest append-only submission rows, preserving history and marking latest valid."""
    revoked = revoked_ids or set()
    parsed: list[tuple[datetime, int, dict[str, Any]]] = []
    for idx, raw in enumerate(rows):
        ts = parse_utc(str(raw["utc_timestamp"]))
        parsed.append((ts, idx, dict(raw)))
    parsed.sort(key=lambda item: (item[0], item[1]))

    per_participant_count: dict[str, int] = {}
    audit_records: list[dict[str, Any]] = []
    latest_valid_idx: dict[str, int] = {}

    for ts, _, row in parsed:
        pid = str(row.get("participant_id", "")).strip()
        per_participant_count[pid] = per_participant_count.get(pid, 0) + 1
        ver = per_participant_count[pid]
        receipt_id = make_receipt_id(pid or "UNKNOWN", ts, ver)
        errors = validate_submission_row(row)

        if pid in revoked:
            status = "REVOKED_REJECTED"
        elif allowed_ids is not None and pid not in allowed_ids:
            status = "UNREGISTERED_REJECTED"
        elif ts > close_utc:
            status = "LATE_EXCLUDED"
        elif errors:
            status = "INVALID"
        else:
            status = "VALID"
            latest_valid_idx[pid] = len(audit_records)

        payload_hash = hashlib.sha256(
            json.dumps(row, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()

        audit_records.append(
            {
                "receipt_id": receipt_id,
                "participant_id": pid,
                "mission_version": str(row.get("mission_version", "")).strip(),
                "dataset_version": str(row.get("dataset_version", "")).strip(),
                "utc_timestamp": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "submission_version": ver,
                "status": status,
                "validation_errors": errors,
                "sha256_payload": payload_hash,
                "payload": row,
            }
        )

    for pid, active_pos in latest_valid_idx.items():
        for i, rec in enumerate(audit_records):
            if rec["participant_id"] == pid and rec["status"] == "VALID":
                rec["status"] = "ACTIVE_LATEST" if i == active_pos else "SUPERSEDED"

    return audit_records


def build_provisional_leaderboard(
    entries: list[dict[str, Any]], updated_utc: str
) -> dict[str, Any]:
    """Strip private identifiers and produce sanitized provisional leaderboard JSON."""
    public_entries: list[dict[str, Any]] = []
    for item in entries:
        is_reviewed = item.get("review_status") in {"Reviewed (Provisional)", "Verified"}
        score = item.get("total_score") if is_reviewed else None
        public_entries.append(
            {
                "pseudonym": str(item["pseudonym"]),
                "review_status": str(item.get("review_status", "Pending")),
                "provisional_score": score,
                "label": "Provisional — pending human verification",
            }
        )
    public_entries.sort(
        key=lambda e: (e["provisional_score"] is None, -(e["provisional_score"] or 0), e["pseudonym"])
    )
    return {
        "last_updated_utc": updated_utc,
        "status": "Provisional — pending human verification",
        "entries": public_entries,
    }


def rank_final_verified(entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute final ranking for human-verified submissions with deterministic tie-breaks."""
    verified: list[dict[str, Any]] = []
    pending: list[dict[str, Any]] = []

    for item in entries:
        if item.get("review_status") != "Verified" or item.get("dispute_open"):
            pending.append({"pseudonym": item["pseudonym"], "status": "Pending"})
            continue
        sci = int(item["scientific_correctness"])
        evi = int(item["evidence_and_reasoning"])
        interp = int(item["interpretation"])
        meth = int(item["methodology_and_reproducibility"])
        clar = int(item["clarity"])
        total = sci + evi + interp + meth + clar
        verified.append(
            {
                "pseudonym": str(item["pseudonym"]),
                "total_score": total,
                "scientific_correctness": sci,
                "evidence_and_reasoning": evi,
                "interpretation": interp,
                "methodology_and_reproducibility": meth,
                "clarity": clar,
            }
        )

    verified.sort(
        key=lambda r: (
            -r["total_score"],
            -r["scientific_correctness"],
            -r["evidence_and_reasoning"],
            -r["interpretation"],
            r["pseudonym"],
        )
    )

    prev_key: tuple[int, int, int, int] | None = None
    prev_rank = 0
    for idx, row in enumerate(verified, start=1):
        key = (
            row["total_score"],
            row["scientific_correctness"],
            row["evidence_and_reasoning"],
            row["interpretation"],
        )
        if key == prev_key:
            row["rank"] = prev_rank
        else:
            row["rank"] = idx
            prev_rank = idx
            prev_key = key

    return {"ranked": verified, "pending": pending}


def verify_provenance(checksum_file: Path) -> bool:
    """Verify SHA-256 checksums listed in a .sha256 manifest file."""
    base_dir = checksum_file.parent
    lines = [ln.strip() for ln in checksum_file.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return False
    for line in lines:
        expected_hash, rel_name = line.split(None, 1)
        filename = rel_name.lstrip("*").strip()
        target = base_dir / filename
        if not target.exists():
            return False
        actual = hashlib.sha256(target.read_bytes()).hexdigest().upper()
        if actual != expected_hash.upper():
            return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Cosmic Galaxy Challenge Pilot Ops CLI")
    parser.add_argument("--verify-provenance", type=Path, help="Path to checksums.sha256")
    parser.add_argument("--ingest-csv", type=Path, help="Path to exported Google Form CSV")
    parser.add_argument("--close-utc", type=str, help="Override close UTC timestamp (e.g. for common extension)")
    parser.add_argument("--revoked-ids", type=str, default="", help="Comma-separated revoked participant IDs")
    parser.add_argument("--allowed-ids", type=str, default="", help="Comma-separated registered active participant IDs")
    parser.add_argument("--out-audit", type=Path, help="Output path for audit JSON")
    parser.add_argument("--build-leaderboard", type=Path, help="Path to restricted review JSON")
    parser.add_argument("--out-leaderboard", type=Path, help="Output path for public leaderboard.json")
    parser.add_argument("--updated-utc", type=str, default=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    parser.add_argument("--rank-final", type=Path, help="Path to restricted review JSON for final ranking")
    args = parser.parse_args()

    if args.verify_provenance:
        ok = verify_provenance(args.verify_provenance)
        print("PROVENANCE OK" if ok else "PROVENANCE MISMATCH")
        return 0 if ok else 1

    if args.ingest_csv:
        with args.ingest_csv.open("r", encoding="utf-8-sig", newline="") as fh:
            rows = list(csv.DictReader(fh))
        close_dt = parse_utc(args.close_utc) if args.close_utc else CLOSE_UTC
        revoked = {x.strip() for x in args.revoked_ids.split(",") if x.strip()}
        allowed = {x.strip() for x in args.allowed_ids.split(",") if x.strip()} or None
        audit = ingest_submissions(rows, close_utc=close_dt, revoked_ids=revoked, allowed_ids=allowed)
        if args.out_audit:
            args.out_audit.write_text(json.dumps(audit, indent=2), encoding="utf-8")
        else:
            print(json.dumps(audit, indent=2))
        return 0

    if args.build_leaderboard:
        entries = json.loads(args.build_leaderboard.read_text(encoding="utf-8"))
        board = build_provisional_leaderboard(entries, args.updated_utc)
        out_text = json.dumps(board, indent=2)
        if args.out_leaderboard:
            args.out_leaderboard.write_text(out_text, encoding="utf-8")
        else:
            print(out_text)
        return 0

    if args.rank_final:
        entries = json.loads(args.rank_final.read_text(encoding="utf-8"))
        ranked = rank_final_verified(entries)
        print(json.dumps(ranked, indent=2))
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
