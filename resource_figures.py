"""Run from the repository root. Uses only archived numerical records."""
import csv
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
mpl.rcParams.update({'font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8c9eab','text.color':'#19364b','axes.labelcolor':'#19364b','xtick.color':'#29475a','ytick.color':'#29475a'})
def read(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(fig,name):
 for ext in ['png','pdf']:fig.savefig('figures/'+name+'.'+ext,dpi=300,bbox_inches='tight',pad_inches=.12,metadata={'Creator':'resource_figures.py'} if ext=='pdf' else None)
teal,orange,navy='#00756e','#bd491b','#213f60'
S=read('strains.tsv')
Q={x['GenBank']:x['NCPPB'] for x in S}
R={x['assembly']:x for x in read('evidence/r232.tsv')}
assert len(R)==220
del R['GCA_026800125.1']
P={k:(float(v['GCF_016950255.1_ANI']),float(v['GCF_026800125.1_ANI'])) for k,v in R.items()}
assert {k for k,(x,y) in P.items() if y>=95}=={'GCA_062052476.1','GCA_040225265.1'}
assert set(Q.values())-{Q[k] for k in P if k in Q}=={'1231','1236'}
fig,a=plt.subplots(figsize=(8.2,4.65))
a.set(xlim=(94.45,100.16),ylim=(93.75,95.34),xlabel='ANI to $P.\\ brasiliense$ CFBP 6617 (%)',ylabel='ANI to $P.\\ jejuense$ 13-115 (%)')
a.set_yticks([93.8,94,94.2,94.4,94.6,94.8,95,95.2])
a.grid(alpha=.16);a.set_axisbelow(True)
a.axhline(95,ls='--',lw=1,color='#566879')
assert all(a.get_xlim()[0]<x<a.get_xlim()[1] and a.get_ylim()[0]<y<a.get_ylim()[1] for x,y in P.values())
bg=[p for k,p in P.items() if k not in Q and k!='GCA_040225265.1']
a.scatter(*zip(*bg),s=21,c='#8096aa',alpha=.56,edgecolors='white',linewidths=.35)
offsets={'355':(30,10),'552':(27,-22),'1639':(4,26),'2349':(28,-14),'3074':(18,16),'PD 7079':(59,6)}
for k,(x,y) in P.items():
 if k not in Q and k!='GCA_040225265.1':continue
 n=Q.get(k,'PD 7079');c=orange if n=='1639' else teal if k in Q else navy
 a.scatter(x,y,s=72,color=c,edgecolors='white',zorder=4,marker='o' if k in Q else 'D')
 a.annotate(('NCPPB '+n if k in Q else n),(x,y),xytext=offsets[n],textcoords='offset points',fontsize=9,weight='bold',color=c,bbox=dict(fc='white',ec='none',pad=.6,alpha=.92),arrowprops=dict(arrowstyle='-',color=c,lw=.8,shrinkB=5))
a.text(100.05,95.026,'95% ANI',ha='right',fontsize=9)
save(fig,'Figure_2')
A={r['sample_id'].split('_')[1]:r for r in read('assemblies.tsv')}
assert set(A)==set(Q.values()) and len(A)==7
fig,axes=plt.subplots(1,2,figsize=(8.5,3.5),sharey=True)
fig.subplots_adjust(wspace=.18)
with open('evidence/assembly_profile.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['NCPPB','assembly','chromosome_bp','additional_circular_bp','assembly_GC_percent'])
 for i,r in enumerate(S):
  n=r['NCPPB'];v=A[n];bp=int(v['longest_contig_bp']);extra=int(v['assembly_length_bp'])-bp
  assert int(v['contig_count'])==int(v['circular_contigs'])==1+int(v['circular_plasmids'])
  assert extra==(11484 if n=='552' else 0)
  w.writerow([n,r['GenBank'],bp,extra,v['gc_percent']])
  for ax,num in zip(axes,[bp/1e6,float(v['gc_percent'])]):
   ax.axhline(i,color='#e1e8ec',lw=.9,zorder=0);ax.scatter(num,i,s=54,c=orange if extra else teal,zorder=3)
axes[0].set_yticks(range(7),['NCPPB '+r['NCPPB'] for r in S]);axes[0].invert_yaxis()
for ax,title,limits,fmt in zip(axes,['Chromosome length (Mb)','Whole-assembly GC (%)'],[(4.72,5.01),(51.3,52.3)],['%.2f','%.1f']):
 ax.set_xlim(*limits);ax.set_xlabel(title);ax.xaxis.set_major_formatter(FormatStrFormatter(fmt));ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0)
save(fig,'Figure_S2')
