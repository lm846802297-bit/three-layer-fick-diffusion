#!/usr/bin/env python3
import base64,gzip,hashlib,json
from pathlib import Path
B=Path(__file__).resolve().parent
idx=json.loads((B/'q1_late_time_panel_archive_index.json').read_text())
frags=[]
for p in sorted(idx['parts'],key=lambda x:x['part_index']):
 w=json.loads((B/p['path']).read_text()); b=base64.b64decode(w['payload_base64'])
 if hashlib.sha256(b).hexdigest()!=p['fragment_sha256']:raise RuntimeError('fragment SHA mismatch')
 frags.append(b)
c=b''.join(frags)
if hashlib.sha256(c).hexdigest()!=idx['compressed_sha256']:raise RuntimeError('compressed SHA mismatch')
r=gzip.decompress(c)
if hashlib.sha256(r).hexdigest()!=idx['original_sha256']:raise RuntimeError('native output SHA mismatch')
(B/idx['original_filename']).write_bytes(r)
print(idx['original_filename'],idx['original_sha256'],len(r))