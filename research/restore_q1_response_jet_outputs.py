#!/usr/bin/env python3
"""Losslessly restore Q1 response-jet modal and panel native JSON outputs."""
import base64,gzip,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
for key in ("modal","panel"):
    index=json.loads((HERE/f"q1_response_jet_{key}_archive_index.json").read_text())
    fragments=[]
    for row in sorted(index["parts"],key=lambda x:x["part_index"]):
        wrapper=json.loads((HERE/row["path"]).read_text())
        fragment=base64.b64decode(wrapper["payload_base64"])
        digest=hashlib.sha256(fragment).hexdigest()
        if digest!=row["fragment_sha256"] or digest!=wrapper["fragment_sha256"]:
            raise RuntimeError(f"fragment SHA-256 mismatch: {row['path']}")
        fragments.append(fragment)
    compressed=b"".join(fragments)
    if hashlib.sha256(compressed).hexdigest()!=index["compressed_sha256"]:
        raise RuntimeError(f"compressed SHA-256 mismatch: {key}")
    raw=gzip.decompress(compressed)
    if hashlib.sha256(raw).hexdigest()!=index["original_sha256"]:
        raise RuntimeError(f"native-output SHA-256 mismatch: {key}")
    (HERE/index["original_filename"]).write_bytes(raw)
    print(index["original_filename"],index["original_sha256"],len(raw))