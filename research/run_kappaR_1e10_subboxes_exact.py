from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import os, subprocess, sys, re

ROOT=Path('/mnt/data')
WORK=ROOT/'kappa_1e10_split'
rows=[]
for line in (WORK/'subboxes.tsv').read_text().splitlines():
    i,lo,hi=line.split('\t')
    rows.append((int(i),lo,hi))

def run_one(item):
    i,lo,hi=item
    log=WORK/'logs'/f'subbox_{i:03d}.log'
    status=WORK/'logs'/f'subbox_{i:03d}.status'
    env=os.environ.copy()
    env['KLO']=lo
    env['KHI']=hi
    cmd=[sys.executable,'-u',str(ROOT/'certify_kappaR_filtered_ratio_box_param_archive.py'),'10','11']
    p=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)
    log.write_text(p.stdout+p.stderr)
    passes=[x for x in (p.stdout+p.stderr).splitlines() if x.startswith('PASS ')]
    ok=(p.returncode==0 and len(passes)==2 and passes[0].startswith('PASS .080 .100') and passes[1].startswith('PASS .100 .106'))
    status.write_text(('0' if ok else str(p.returncode if p.returncode else 99))+'\n')
    margins=[]
    for line in passes:
        m=re.search(r'minimum margin \[([0-9.eE+-]+),',line)
        if m: margins.append(m.group(1))
    return i,ok,passes,margins

results=[]
with ThreadPoolExecutor(max_workers=5) as pool:
    futs=[pool.submit(run_one,row) for row in rows]
    for fut in as_completed(futs):
        item=fut.result()
        results.append(item)
        i,ok,passes,margins=item
        print(f'[{i:03d}] '+('PASS' if ok else 'FAIL')+' '+ ' | '.join(margins),flush=True)
results.sort(key=lambda x:x[0])
failed=[x for x in results if not x[1]]
(WORK/'summary.txt').write_text('\n'.join(f'{i}\t{int(ok)}\t'+','.join(margins) for i,ok,_,margins in results)+'\n')
print(f'COMPLETED {len(results)}; FAILED {len(failed)}',flush=True)
if failed:
    raise SystemExit(1)
