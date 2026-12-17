"""Read the archived GTDB-Tk summary file specified on the command line."""
import csv,sys
from pathlib import Path
out=Path(__file__).resolve().parent
refs=['GCF_016950255.1','GCF_013449685.1','GCF_026800125.1']
data=[]
with open(sys.argv[1]) as f:
 for r in csv.DictReader(f,delimiter='\t'):
  q='_'.join(r['user_genome'].split('_')[:2])
  hits={r['closest_genome_reference']:(r['closest_genome_ani'],r['closest_genome_af'])}
  for x in r['other_related_references(genome_id,species_name,radius,ANI,AF)'].split('; '):
   k,n,rad,a,b=x.split(', ')
   hits[k]=(a,b)
  assert r['classification_method']=='ani_screen'
  data.append([q,r['classification'].split('s__')[-1],r['closest_genome_reference']]+[v for k in refs for v in hits[k]])
assert len(data)==len(set(x[0] for x in data))==220
with open(out/'r232.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['assembly','GTDB_species','closest']+[k+'_'+v for k in refs for v in ['ANI','AF']])
 w.writerows(sorted(data))
