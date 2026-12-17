"""Extract historical runs from the SRA Run Selector CSV supplied as argument 1."""
import csv
import sys
from pathlib import Path

with (Path(__file__).resolve().parents[1]/'strains.tsv').open() as source:
    samples = {r['BioSample']:r['NCPPB'] for r in csv.DictReader(source, delimiter='\t')}
with open(sys.argv[1], encoding='utf-8-sig') as source:
    runs = [r for r in csv.DictReader(source) if r['BioSample'] in samples]
if {r['BioSample'] for r in runs} != set(samples) or len({r['Run'] for r in runs}) != len(runs):
    raise ValueError('Missing BioSample or duplicate run')
expected = {
    'ILLUMINA': ('PRJNA1437156', 'Illumina NovaSeq X', 'PAIRED'),
    'OXFORD_NANOPORE': ('PRJNA1423221', 'PromethION', 'SINGLE'),
}
pairs = {(s, platform) for s in samples for platform in expected}
if len(runs) != len(pairs) or {(r['BioSample'],r['Platform']) for r in runs} != pairs:
    raise ValueError('Expected one run of each platform per BioSample')
for r in runs:
    n = samples[r['BioSample']]
    if r['strain'] != 'NCPPB_'+n or r['culture_collection'] != 'NCPPB:'+n:
        raise ValueError(r['Run'])
    if (r['BioProject'],r['Instrument'],r['LibraryLayout']) != expected[r['Platform']]:
        raise ValueError(r['Run'])
fields = ['BioSample','BioProject','SRA Study','Experiment','Run','Platform','Instrument','LibraryLayout','Library Name','Bases']
out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
out.writerow(['NCPPB', *fields])
for r in sorted(runs, key=lambda row: row['Run']):
    out.writerow([samples[r['BioSample']], *(r[k] for k in fields)])
