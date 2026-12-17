"""Draw a candidate comparison from published totals, without inferring contig positions."""
import csv
import matplotlib.pyplot as plt
from pathlib import Path
import sys

out=Path(sys.argv[1] if len(sys.argv)>1 else 'build')
out.mkdir(exist_ok=True,parents=True)
with open('evidence/holdings.tsv') as f:
    head,*rows=csv.reader(f,delimiter='\t')
data={k:(a,b) for k,a,b in rows}
def pair(key):
    return [int(x.replace(',','')) for x in data[key]]
a,b=pair('Assembly length (bp)')
n,m=pair('Contig N50 (bp)')
p,q=pair('Protein-coding genes')
print(f'Length difference {a-b:,} bp. N50 ratio {n/m:.2f}. Coding count difference {p-q:+d}.')
categories=['Protein-coding genes','Non-coding genes','Pseudogenes']
if [sum(pair(key)[i] for key in categories) for i in range(2)] != pair('Total genes'):
    raise ValueError('RefSeq category totals disagree')
ink='#1d3447'
colors=['#00766c','#785187']
plt.rcParams.update({'text.color':ink,'font.size':11,'pdf.fonttype':42})
fig=plt.figure(figsize=(9,6.3))
fig.text(.045,.91,'One tomato isolate, two collection holdings',fontsize=18,weight='bold')
for i,name in enumerate(head[1:]):
    fig.text(.49+i*.25,.815,name,color=colors[i],weight='bold',fontsize=12)
    fig.text(.49+i*.25,.773,data['RefSeq assembly'][i],fontsize=9)
for j,key in enumerate(['Assembly length (bp)','Contig N50 (bp)']):
    y=.61-j*.23
    fig.text(.045,y+.05,key,weight='bold')
    ax=fig.add_axes([.31,y,.65,.145])
    for i,v in enumerate(pair(key)):
        ax.barh(1-i,v/1e6,color=colors[i],height=.64)
        ax.text(v/1e6+.06,1-i,f'{v:,}',va='center',fontsize=10)
    ax.set(xlim=(0,5.9),ylim=(-.5,1.5))
    ax.axis('off')
fig.text(.045,.325,'Both panels use the same linear scale from zero. Bars show lengths, not genomic positions.',fontsize=9)
for j,(key,label) in enumerate([('Contig count','Contigs'),('CheckM completeness (%)','CheckM completeness (%)'),('Protein-coding genes','Protein-coding genes'),('Non-coding genes','Non-coding genes'),('Pseudogenes','Pseudogenes'),('PGAP version','PGAP version')]):
    y=.264-j*.046
    fig.text(.045,y,label,fontsize=10)
    for i,v in enumerate(data[key]):
        fig.text(.49+i*.25,y,v,color=colors[i],weight='bold')
    fig.add_artist(plt.Line2D([.045,.955],[y+.031]*2,transform=fig.transFigure,color='#d7dfe5',linewidth=.7))
for ext in ['png','pdf']:
    fig.savefig(out/('holdings_comparison.'+ext),dpi=240,metadata={'Creator':'Matplotlib'})
