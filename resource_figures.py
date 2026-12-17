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
out='GCA_026800125.1'
full={k:(float(v['GCF_016950255.1_ANI']),float(v['GCF_026800125.1_ANI'])) for k,v in R.items()}
P={k:v for k,v in full.items() if k!=out}
assert len(P)==219 and full[out]==(94.19,100)
assert {k for k,(x,y) in P.items() if y>=95}=={'GCA_062052476.1','GCA_040225265.1'}
sun={r['NCPPB']:float(r['TaxCheck_ANI_pct']) for r in read('evidence/ncbi.tsv') if r['TaxCheck_ANI_pct']!='NA'}
assert set(sun)==set(Q.values())-{Q[k] for k in P if k in Q}=={'1231','1236'}
fig,(left,a)=plt.subplots(1,2,figsize=(11,4.95),gridspec_kw={'width_ratios':[1,1.35]})
fig.subplots_adjust(wspace=.23,left=.067,right=.985,bottom=.16,top=.92)
purple='#704887'
types={out:('13-115ᵀ',(37,-4)),'GCA_016950255.1':('CFBP 6617ᵀ',(-57,32)),'GCA_023272715.1':('21LCBS03ᵀ',(16,38))}
def mark(ax,xy,label,delta,color,marker):
 ax.scatter(*xy,s=70,color=color,edgecolors='white',linewidths=.8,zorder=4,marker=marker)
 ax.annotate(label,xy,xytext=delta,textcoords='offset points',fontsize=9,weight='bold',color=color,bbox=dict(fc='white',ec='none',pad=.5,alpha=.95),arrowprops=dict(arrowstyle='-',color=color,lw=.85,shrinkB=5))
for ax,points,letter in [(left,full,'A'),(a,P,'B')]:
 ax.text(-.09,1.035,letter,transform=ax.transAxes,weight='bold',fontsize=13)
 ax.grid(alpha=.15);ax.set_axisbelow(True)
 for guide in [ax.axhline,ax.axvline]:guide(95,ls='--',lw=1,color='#697886',zorder=.9)
 ax.scatter(*zip(*points.values()),s=22,c='#8096aa',alpha=.58,edgecolors='white',linewidths=.35)
 ax.set_xlabel(r'ANI to $P.\ brasiliense$ CFBP 6617ᵀ (%)',labelpad=7)
left.set_ylabel(r'ANI to $P.\ jejuense$ 13-115ᵀ (%)')
left.set(xlim=(93.65,100.35),ylim=(93.65,100.35))
left.set_aspect('equal')
for k,(label,offset) in types.items():mark(left,full[k],label,offset,purple,'^')
for k,n in Q.items():
 if k in P:left.scatter(*P[k],s=36,color=orange if n=='1639' else teal,edgecolor='white',lw=.6,zorder=3)
left.scatter(*P['GCA_040225265.1'],s=35,color=navy,marker='D',edgecolor='white',lw=.6,zorder=3)
# Independent one-dimensional display, without assigning a second ANI.
ins=left.inset_axes([.405,.615,.565,.245])
ins.set_facecolor('#f1f5f7')
ins.set(xlim=(0,1),ylim=(0,1),xticks=[],yticks=[])
for spine in ins.spines.values():spine.set_visible(False)
for y,n in zip([.62,.19],['1231','1236']):
 ins.text(.06,y,'NCPPB '+n,fontsize=9,color=teal,weight='bold')
 ins.text(.95,y,f'{sun[n]:.3f}%',ha='right',fontsize=9)
a.set(xlim=(94.45,100.18),ylim=(93.75,95.34))
a.set_yticks([93.8,94,94.2,94.4,94.6,94.8,95,95.2])
assert all(a.get_xlim()[0]<x<a.get_xlim()[1] and a.get_ylim()[0]<y<a.get_ylim()[1] for x,y in P.values())
offsets={'355':(30,6),'552':(25,-24),'1639':(5,25),'2349':(26,-17),'3074':(16,15),'PD 7079':(55,8)}
for k,xy in P.items():
 if k not in Q and k!='GCA_040225265.1':continue
 n=Q.get(k,'PD 7079')
 mark(a,xy,'NCPPB '+n if k in Q else n,offsets[n],orange if n=='1639' else teal if k in Q else navy,'o' if k in Q else 'D')
for k,offset in [('GCA_023272715.1',(28,13)),('GCA_016950255.1',(-66,-24))]:
 mark(a,P[k],types[k][0],offset,purple,'^')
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
