"""Reproduce the repository-level full-domain Robin curvature certificate audit.

Run from the repository research directory:
    python robin_full_domain_coverage_audit.py
For the local tail-average artifacts only:
    python robin_full_domain_coverage_audit.py --tail-average-only

This script verifies archived interval tables and exact rational acceptance
conditions. It does not recompute spectral roots or residues.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse
import csv
import hashlib
import json
import re
import sys

BASE = Path(__file__).resolve().parent


def read_json(name):
    return json.loads((BASE / name).read_text())


def sha256(path):
    return hashlib.sha256((BASE / path).read_bytes()).hexdigest()


def git_blob_sha1(path):
    data = (BASE / path).read_bytes()
    header = f"blob {len(data)}\0".encode()
    return hashlib.sha1(header + data).hexdigest()


def read_csv(name):
    with (BASE / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def parse_interval_upper(value):
    match = re.search(r",\s*([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)\s*\]$", value)
    if not match:
        raise AssertionError(f"cannot parse interval upper endpoint: {value}")
    return F(match.group(1))


def audit_tail_average():
    rows = read_csv("robin_tail_average_440_panel_certificate.csv")
    assert len(rows) == 440
    assert [int(row["panel"]) for row in rows] == list(range(1210, 1650))
    assert F(rows[0]["t_left"]) == F(7, 100)
    assert F(rows[-1]["t_right"]) == F(57, 500)
    assert all(F(rows[i]["t_right"]) == F(rows[i + 1]["t_left"]) for i in range(439))

    minima = []
    vertex_ratios = []
    for row in rows:
        B = F(row["B_lower"])
        a = F(row["A_lower"])
        H = F(row["H2_upper"])
        Abar_lo = F(row["Abar_lower"])
        Abar_hi = F(row["Abar_upper"])
        delta_lo = F(row["delta_lower"])
        delta_hi = F(row["delta_upper"])
        assert B > 0 and a > 0 and H > 0 and Abar_lo > 0 and Abar_hi >= Abar_lo
        linear = H / Abar_lo
        constant = (a / Abar_hi) ** 2
        vertex = linear / (2 * B)
        candidates = [delta_lo, delta_hi]
        if delta_lo <= vertex <= delta_hi:
            candidates.append(vertex)
        p_min = min(B * d * d - linear * d + constant for d in candidates)
        assert p_min > 0
        minima.append(p_min)
        vertex_ratios.append(vertex / delta_hi)

    result = read_json("robin_tail_average_440_panel_certificate_output.json")
    assert result["status"] == "PASS_TAIL_AVERAGE_QUADRATIC_CONTINUOUS_COVER"
    assert result["accepted_panels"] == 440 and result["failed_panels"] == 0
    assert min(minima) == F(result["minimum_P_exact"])
    assert min(vertex_ratios) > F(1)

    manifest = read_json("robin_tail_average_440_panel_certificate_sha256.json")
    for path, expected in manifest.items():
        assert sha256(path) == expected, f"SHA-256 mismatch: {path}"

    return {
        "status": "PASS_TAIL_AVERAGE_QUADRATIC_AUDIT",
        "interval": ["0.07", "0.114"],
        "panels": len(rows),
        "accepted": len(minima),
        "failed": 0,
        "minimum_P_exact": str(min(minima)),
        "minimum_P_decimal": float(min(minima)),
        "weakest_panel": rows[min(range(len(minima)), key=minima.__getitem__) ]["panel"],
        "minimum_vertex_to_delta_upper_ratio": float(min(vertex_ratios)),
        "sha256_manifest_entries_passed": len(manifest),
    }


def audit_full_domain():
    direct = read_csv("robin_remaining_R_1210_panel_certificate.csv")
    assert len(direct) == 1210
    assert all(row["pass"] == "True" for row in direct)
    assert all(parse_interval_upper(row["R_upper"]) < 0 for row in direct)
    assert [int(row["i"]) for row in direct] == list(range(1210))
    assert all(F(direct[i]["b"]) == F(direct[i + 1]["a"]) for i in range(1209))
    assert F(direct[0]["a"]) == F(1, 256) and F(direct[-1]["b"]) == F(7, 100)

    tshape = read_csv("robin_T_component_H2_Xi_440_panel_certificate.csv")
    assert len(tshape) == 440
    assert all(row["pass"] == "True" for row in tshape)
    assert all(F(row["H2_lower"].strip("[] ").split(",")[0]) > 0 for row in tshape)
    assert all(F(row["Xi_lower"].strip("[] ").split(",")[0]) > 0 for row in tshape)
    assert [int(row["i"]) for row in tshape] == list(range(440))
    assert all(F(tshape[i]["b"]) == F(tshape[i + 1]["a"]) for i in range(439))
    assert F(tshape[0]["a"]) == F(7, 100) and F(tshape[-1]["b"]) == F(57, 500)

    threshold = read_json("robin_threshold_neighborhood_certificate_output.json")
    assert threshold["status"] == "PASS_THRESHOLD_NEIGHBORHOOD_CURVATURE"
    assert threshold["accepted_panels"] == 64 and threshold["unresolved_panels"] == 0

    full = read_json("robin_capture_curvature_full_domain_certificate_output.json")
    assert full["status"] == "PASS_FULL_DOMAIN_CURVATURE_THEOREM"
    intervals = full["certified_intervals"]
    assert len(intervals) == 6
    for left, right in zip(intervals, intervals[1:]):
        assert F(left["interval"][1]) == F(right["interval"][0])
    assert intervals[0]["interval"][0] == "0"
    assert intervals[-1]["interval"][1] == "t_star"

    return {
        "status": "PASS_FULL_DOMAIN_CURVATURE_AUDIT",
        "theorem": full["theorem"],
        "direct_panels": len(direct),
        "direct_passed": len(direct),
        "T_shape_panels": len(tshape),
        "T_shape_passed": len(tshape),
        "threshold_panels": threshold["accepted_panels"],
        "exact_interval_adjacency": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--tail-average-only", action="store_true")
    args = parser.parse_args()
    tail = audit_tail_average()
    if args.tail_average_only:
        final = tail
    else:
        final = {"tail_average": tail, "full_domain": audit_full_domain()}
        final["status"] = "PASS_FULL_DOMAIN_AND_TAIL_AVERAGE_AUDIT"
    print(json.dumps(final, indent=2))
