from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import os, subprocess, sys, re

ROOT=Path("/mnt/data")
rows=[]
for line in (ROOT/"subboxes.tsv").read_text().splitlines():
    i,lo,hi=line.split("\t")
    rows.append((int(i),lo,hi))

def run_one(item):
    i,lo,hi=item
    env=os.environ.copy()
    env["KLO"],env["KHI"]=lo,hi
    cmd=[sys.executable,"-u",str(ROOT/"certify_kappaR_filtered_ratio_box_param_archive.py"),"10","11"]
    p=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)
    (ROOT/f"subbox_{i:03d}.log").write_text(p.stdout+p.stderr)
    passes=[x for x in (p.stdout+p.stderr).splitlines() if x.startswith("PASS ")]
    ok=(p.returncode==0 and len(passes)==2
        and passes[0].startswith("PASS .080 .100")
        and passes[1].startswith("PASS .100 .106"))
    margins=[]
    for line in passes:
        m=re.search(r"minimum margin \[([0-9.eE+-]+),",line)
        if m: margins.append(m.group(1))
    return i,ok,p.returncode,margins

results=[]
with ProcessPoolExecutor(max_workers=5) as pool:
    futures=[pool.submit(run_one,row) for row in rows]
    for future in as_completed(futures):
        result=future.result()
        results.append(result)
        print(result,flush=True)
results.sort()
(ROOT/"subboxes_summary.tsv").write_text(
    "\n".join(f"{i}\t{int(ok)}\t{rc}\t"+",".join(m) for i,ok,rc,m in results)+"\n")
failed=[x for x in results if not x[1]]
print(f"COMPLETED {len(results)}; FAILED {len(failed)}",flush=True)
if failed: raise SystemExit(1)
