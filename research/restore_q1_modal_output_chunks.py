#!/usr/bin/env python3
"""Restore the losslessly compressed Q1 modal interval JSON output chunks."""
import base64
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
index = json.loads((HERE / "certify_q1_modal_amplitude_derivatives_5_to_46_output_index.json").read_text())
for row in index["chunks"]:
    wrapper_path = HERE / row["path"]
    wrapper = json.loads(wrapper_path.read_text())
    raw = gzip.decompress(base64.b64decode(wrapper["payload_base64"]))
    digest = hashlib.sha256(raw).hexdigest()
    if digest != wrapper["original_sha256"] or digest != row["uncompressed_sha256"]:
        raise RuntimeError(f"SHA-256 mismatch for {wrapper_path.name}")
    out = HERE / wrapper["original_filename"]
    out.write_bytes(raw)
    print(out.name, digest, len(raw))
