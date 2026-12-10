from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams.update({'svg.hashsalt':'robin-stage5'})
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter, FuncFormatter
import numpy as np
p=list(csv.DictReader(Path('frontier.csv').open()))
s=list(csv.DictReader(Path('threshold_times.csv').open()))
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.7,3.25),layout='constrained')
for t,color in zip(sorted({float(r['t']) for r in p}),['#7b3294','#2166ac','#007a68','#d05a00','#333333']):
    rows=[r for r in p if float(r['t'])==t]
    ax.plot([float(r['C']) for r in rows],[float(r['Phi']) for r in rows],'.-',color=color,linewidth=1.4,markersize=2.4,label=f'{t:g}')
ax.set(xscale='log',xlabel='Total captured fraction $C$',ylabel=r'Left share $\Phi_L$')
ax.set_xticks([1e-4,1e-3,1e-2,1e-1,1]); ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{100*x:.3g}%'));ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.legend(title=r'$t_{\rm op}$',frameon=False,loc='upper center',bbox_to_anchor=(.43,.98))
y=np.arange(len(s))
q=[float(r['feasibility_time']) for r in s]; z=[float(r['time_floor_stops_binding']) for r in s]
bx.hlines(y,q,z,color='#007a68',linewidth=2)
bx.plot(q,y,'o',color='#2166ac',label='First feasible')
bx.plot(z,y,'s',color='#d05a00',label='Floor stops binding')
bx.set_yticks(y,[f"{100*float(r['capture_floor']):.0f}%" for r in s])
bx.set(xlabel='Operation time',ylabel='Required capture fraction')
bx.legend(frameon=False,fontsize=8,loc='lower right')
ax.set_title('(a) Continuous Pareto edges',loc='left',fontsize=10)
bx.set_title('(b) Active-constraint regimes',loc='left',fontsize=10)
fig.savefig('stage5.svg',metadata={'Date':None})
