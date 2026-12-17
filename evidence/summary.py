"""Summarise archived GTDB-Tk output and verify accession coverage."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]
def rows(path):
 with open(root/path) as f:return list(csv.reader(f,delimiter='\t'))
data=rows('evidence/r232.tsv')
D={x[0]:x for x in data[1:]}
assert len(D)==220 and set(D)=={x[0] for x in rows('labels.txt') if x}
S=rows('strains.tsv')[1:]
assert [x[0] for x in S if x[7] not in D]==['1231','1236']
with open(root/'evidence/table3.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['NCPPB']+data[0])
 for x in S:
  if x[7] in D:w.writerow([x[0]]+D[x[7]])
I=[x for k,x in D.items() if k!='GCA_026800125.1']
print('Both brasiliense representatives at >=95%:',sum(min(float(x[3]),float(x[5]))>=95 for x in I),'of',len(I))
print('jejuense representative at >=95%:',[(x[0],x[7]) for x in I if float(x[7])>=95])
