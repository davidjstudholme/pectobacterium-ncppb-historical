"""Recreate the archived-data analysis in isolation, without changing tracked files."""
import csv
import gzip
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from Bio import Phylo
from PIL import Image

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without Python optimisation so all scientific checks execute.')

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.reader(f, delimiter='\t'))

def verify_manifest(name):
    for line in (ROOT/name).read_text().splitlines():
        expected, path = line.split(maxsplit=1)
        check(digest(ROOT/path) == expected, 'Checksum mismatch: '+path)

def audit(work):
    data = rows(work/'evidence/r232.tsv')[1:]
    D = {r[0]:r for r in data}
    colours = {r[0][10:]:r[-1] for r in rows(work/'gtdb.txt') if r and r[0].startswith('CONTAINS==')}
    check(len(D)==len(data)==len(colours)==220, 'Expected 220 distinct records')
    for k,r in D.items():
        check(colours[k.split('.')[0]]==r[1].replace('Pectobacterium','P.'), 'Colour mismatch '+k)
        check(all(0<float(v)<=100 for v in r[3::2]) and all(0<float(v)<=1 for v in r[4::2]), 'Invalid ANI/AF')
    outgroup='GCA_026800125.1'
    I=[r for k,r in D.items() if k!=outgroup]
    check(len(I)==219 and sum(min(float(r[3]),float(r[5]))>=95 for r in I)==188,'Reference overlap changed')
    check({r[0] for r in I if float(r[7])>=95}=={'GCA_062052476.1','GCA_040225265.1'},'Unexpected jejuense comparisons')
    check(D['GCA_062052476.1'][3:]==['95.07','0.832','95.02','0.758','95.07','0.829'],'NCPPB 1639 values changed')
    tree=Phylo.read(work/'source.nwk','newick')
    for tip in tree.get_terminals():
        a,b,v,*_=tip.name.split('_')
        tip.name=a+'_'+b+'.'+v
    tips={x.name:x for x in tree.get_terminals()}
    check(len(tree.get_terminals())==220 and set(tips)==set(D),'Tree accessions differ')
    def leaves(c):
        return {x.name for x in c.get_terminals()}
    split=tree.common_ancestor(tips[outgroup],tips['GCA_062052476.1'])
    check(len(leaves(split))==2 and split.confidence==1,'1639 split or local support changed')
    tree.root_with_outgroup(tips[outgroup])
    for query,other in [('475','GCA_922014665.1'),('473','GCA_052656135.1'),('477','GCA_016949345.1')]:
        a='GCA_062052'+query+'.1'
        check(leaves(tree.get_path(tips[a])[-2])=={a,other},'Pair changed '+a)
        if other == "GCA_922014665.1":
            check(all(tips[x].branch_length == 0.0 for x in (a, other)), "NCPPB 355 / LMG 2407 terminal lengths changed")
    for query,size in [('474',28),('476',219)]:
        parent=tree.get_path(tips['GCA_062052'+query+'.1'])[-2]
        check(len(leaves(parent))==size and 'GCA_000754695.1' in leaves(parent),'Clade size changed '+query)
    s=rows(work/'strains.tsv')[1:]
    qc=rows(work/'evidence/exeter_12037.tsv')[1:]
    tr=rows(work/'evidence/trimming.tsv')[1:]
    metric=rows(work/'assemblies.tsv')[1:]
    check(len(s)==len(qc)==len(tr)==len(metric)==7,'Expected seven strain records per table')
    for col in [0,7,8]:
        check(len({r[col] for r in s})==7,'Duplicate strain, assembly or BioSample')
    check({r[0] for r in qc}=={'NCPPB_'+r[0] for r in s}=={r[4] for r in metric},'Sample mismatch')
    check({r[3] for r in qc}=={r[0] for r in tr} and all(r[3].split('_')[1]==r[0].split('_')[1] for r in qc),'Exeter labels differ')
    check(all(int(r[1])-int(r[2])==int(r[3]) for r in tr),'Read pair arithmetic failed')
    check(sorted(int(r[3]) for r in tr)[::6]==[7762607,13240086],'Retained read range changed')
    lengths=[int(r[9]) for r in metric]
    check(max(lengths)-min(lengths)==248539,'Chromosome size range changed')
    print('Verified strain mapping, read counts, tree splits, ANI, AF and chromosome sizes.')

def main():
    verify_manifest('INPUTS.sha256')
    verify_manifest('SHA256SUMS')
    with tempfile.TemporaryDirectory() as tmp:
        w=Path(tmp)
        for folder in ['figures','evidence']:
            (w/folder).mkdir()
        for script in ["tree.py","resource_figures.py","evidence/extract.py","evidence/summary.py"]:
            shutil.copyfile(ROOT/script,w/script)
        for line in (ROOT/'INPUTS.sha256').read_text().splitlines():
            path=line.split(maxsplit=1)[1]
            if not path.endswith('.gz'):
                shutil.copyfile(ROOT/path,w/path)
        (w/'summary.tsv').write_bytes(gzip.decompress((ROOT/'inputs/r232_source.tsv.gz').read_bytes()))
        check(digest(w/'summary.tsv')=='51334b9eefb446baccac88701e6e770e2ec0444d44cbd99ab113b24ba2ec157c','Source summary changed')
        env=dict(os.environ,MPLBACKEND='Agg',MPLCONFIGDIR=str(w/'mpl'),SOURCE_DATE_EPOCH='0',PYTHONHASHSEED='0',TZ='UTC')
        for args in [['evidence/extract.py','summary.tsv'],['evidence/summary.py'],['tree.py'],['resource_figures.py']]:
            subprocess.run([sys.executable,*args],cwd=w,env=env,check=True)
        audit(w)
        for stem in ['r232','table3','assembly_profile']:
            path='evidence/'+stem+'.tsv'
            check(digest(w/path)==digest(ROOT/path),'Numerical output differs: '+path)
        for name in ['1','2','S1','S2']:
            path='figures/Figure_'+name
            pdf=(w/(path+'.pdf')).read_bytes()
            check(pdf.startswith(b'%PDF-') and pdf.rstrip().endswith(b'%%EOF'),'Invalid PDF '+name)
            if name!='S1':
                with Image.open(w/(path+'.png')) as im:
                    im.verify()
                if digest(w/(path+'.png')) != digest(ROOT/(path+'.png')):
                    print('Rendering differs from archived PNG, inspect Figure '+name)
        dest=ROOT/'build'
        dest.mkdir(exist_ok=True)
        run=Path(tempfile.mkdtemp(prefix='verified-',dir=dest))
        shutil.copytree(w/'figures',run/'figures')
        for p in (w/'evidence').glob('*.tsv'):
            shutil.copyfile(p,run/p.name)
        print('PASS. Three tables matched byte for byte. Rebuilt figures and tables:',run)

if __name__=='__main__':
    main()
