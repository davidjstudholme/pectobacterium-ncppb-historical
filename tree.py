from Bio import Phylo
import matplotlib.pyplot as plt
import csv
t=Phylo.read('source.nwk','newick')
names={r[0]:' '.join(r[1:]).strip() for r in csv.reader(open('labels.txt'),delimiter='\t') if r}
groups={l.split()[0][10:]:l.rstrip().split('\t')[-1] for l in open('gtdb.txt') if l.startswith('CONTAINS==')}
for c in t.get_terminals():
 c.name=c.name[:13]+'.'+c.name.split('_')[2]
assert len(t.get_terminals())==220 and set(names)=={c.name for c in t.get_terminals()}
t.root_with_outgroup(next(c for c in t.get_terminals() if '026800125' in c.name))
t.ladderize()
focus={k for k in names if k.startswith(('GCA_06205247','GCA_055485','GCA_026800125','GCA_000754695'))}
assert len(focus)==10
def group(c):return groups[c.name[:13]]
print(len(groups),len(names))
def ids(c):return {x.name for x in c.get_terminals()}
for c in t.get_terminals():
 if c.name in focus and '026800125' not in c.name:
  print(names[c.name],[(names[x.name]) for x in t.get_path(c)[-2].get_terminals()][:6])
for full in [False,True]:
 rows=[]; d=t.depths(); mx=max(d.values())
 def layout(c):
  if c.is_terminal() or (not full and not ids(c)&focus):
   rows.append(c);c.y=len(rows);return
  for x in c:layout(x)
  c.y=(c[0].y+c[-1].y)/2
 layout(t.root)
 print(len(rows))
 fig,ax=plt.subplots(figsize=(11,len(rows)*.218+1.3));fig.subplots_adjust(.035,.035,.99,.96)
 def draw(c):
  if c in rows:
   k=c.name; y=c.y; color='#00665c' if k and k.startswith('GCA_06205') else '#9a4010' if k and k.startswith('GCA_05548') else '#263748'
   label=(names[k]+'   '+k) if k else str(len(ids(c)))+' other genomes'
   ax.plot([d[c],mx*1.02],[y,y],color='#bccbd2',ls=':',lw=.7)
   ax.text(mx*1.055,y,label,va='center',fontsize=8 if full else 9,color=color,weight='bold' if k in focus else 'normal')
   a=sum(group(x).endswith('_A') for x in c.get_terminals())
   if a: ax.text(mx*1.86,y,'A' if a==len(ids(c)) else f'{a}/{len(ids(c))} A',color='#944474',va='center',fontsize=8)
   return
  ax.plot([d[c]]*2,[c[0].y,c[-1].y],color='#354659',lw=.8)
  for x in c:
   ax.plot([d[c],d[x]],[x.y]*2,color='#354659',lw=.8);draw(x)
 draw(t.root)
 ax.set(xlim=(-mx*.01,mx*2.03),ylim=(len(rows)+2.2,-2));ax.axis('off')
 ax.text(0,-1.15,'Pectobacterium   /   220 genomes',weight='bold',fontsize=14,color='#193853')
 ax.text(0,-.25,'NCPPB in green    •    Serbian isolates in rust    •    A indicates GTDB P. brasiliense_A (r232)    •    Dotted lines align labels',fontsize=9)
 ax.plot([0,.01],[len(rows)+1]*2,color='k');ax.text(.012,len(rows)+1,'0.01 substitutions per site',va='center',fontsize=8)
 base='figures/Figure_S1' if full else 'figures/Figure_1'
 fig.savefig(base+'.pdf',bbox_inches='tight')
 if not full:fig.savefig(base+'.png',dpi=190,bbox_inches='tight')
