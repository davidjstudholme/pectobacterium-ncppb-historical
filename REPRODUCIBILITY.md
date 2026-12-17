# Reproducing the manuscript analyses

Start in a fresh checkout. Record the commit with `git rev-parse HEAD`. The tested environment is Linux with Python 3.12. The dependency file pins the direct and transitive packages installed during verification. Installation needs a Python package index or a local wheel cache. The analysis runs offline and requires no credentials, sequencing reads or external databases.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m pip check
.venv/bin/python reproduce.py
```

On Windows use `.venv\Scripts\python.exe` for the last three commands. Windows has not been tested. Run Python without optimisation. A successful run prints PASS and the path to a new ignored directory under `build/`. Each run works in a temporary directory, then copies the results out only after the checks pass. Tracked inputs and outputs stay unchanged.

## What is reproduced

| Manuscript evidence | Original or archived inputs | Reproduction and checks |
|---|---|---|
| Tables 1 and 2 | strains.tsv and assemblies.tsv | Check seven distinct strains, BioSamples and assembly identifiers. Match the assembly records to [Exeter labels](evidence/exeter_12037.tsv) and check [read-pair arithmetic](evidence/trimming.tsv). The catalogue transcription and Word tables are curated manually. |
| Table 3 | [Compressed GTDB-Tk R232 summary](inputs/r232_source.tsv.gz) | Extract three representatives for each of 220 queries, validate the label set, and retain five study genomes. The two sunflower genomes are absent. Compare r232.tsv and table3.tsv byte for byte. |
| Figures 1 and S1 | source.nwk, labels.txt and gtdb.txt | Check tip membership and GTDB labels. Check the NCPPB 1639 split and its original local support, the positions of 355, 2349 and 3074, and the size of the group containing 552. Redraw the overview and full tree. |
| Figure 2 | Rebuilt R232 table and strain records | Plot all 220 archived assemblies in A and the 219 ingroup assemblies in B. The inset reads evidence/ncbi.tsv separately. Verify the two genomes reaching 95% ANI to the P. jejuense representative, the overlap of 188 assemblies and the displayed ANI and alignment fractions for NCPPB 1639. |
| Figure S2 | assemblies.tsv and strains.tsv | Recalculate chromosome length range and additional circular sequence length. Check assembly_profile.tsv byte for byte and redraw the panels. |

[Archive attribution](https://doi.org/10.5281/zenodo.25091597) · [Source study repository at retrieval](https://github.com/davidjstudholme/pectobacterium-from-pepper/tree/23bafb22780edcac781c65dc4de84f0a44867cfd) · [Assembly and sequencing provenance](evidence/exeter_12037.md) · [Historical identifiers](LITERATURE.md).

The source tree and classification summary are inherited results. This workflow does not repeat read processing, de novo assembly, PhaME/FastTree inference, GTDB-Tk classification, new pairwise ANI measurements or TYGS. It does not recreate the Word manuscript. Keep new analyses separately versioned and retain their inputs, reference versions, commands, outputs and accession mappings.

## Verification and maintenance

- INPUTS.sha256 protects the archived analysis inputs. SHA256SUMS protects the committed manuscript and figure files. The decompressed summary has its own SHA-256 check.
- The test compares the generated numerical tables to tracked copies. It checks PDF structure and PNG readability. A PNG byte difference is reported for inspection because fonts and rendering libraries can vary. Figure S1 is a PDF only. Never infer biological equivalence from a file hash alone.
- When a check fails, inspect the named file, accession or result before changing expectations. Keep the previous manuscript versions. After an intentional change, review the diff, update only affected checksums and expectations, rerun the workflow, and record the change in HANDOVER.md and ROADMAP.md.
- Before submission, cite the exact reviewed commit, archive the release and verify the archive identifier. No release has been created by this workflow.

## Table 4 and TYGS comparisons

[evidence/tygs.tsv](evidence/tygs.tsv) transcribes selected comparisons from the TYGS report of 17 December 2026 (footer v444, GGDC 4.0). Table 3 of the report supplies d4 estimates and interval limits in percent. The final column marks the reference of the assigned species cluster from the report, independent of the historical catalogue label. Filter for yes to reproduce manuscript Table 4. References are LMG21371 (P. brasiliense), 21LCBS03 (proposed P. nicotianae) and 13-115 (P. jejuense). NCPPB labels refer to assemblies in strains.tsv. The six comparisons between members of the 21LCBS03 group exclude the reference itself. Four point estimates are below 70%. The file is a selected extract, not a full server export. A fresh TYGS submission may use different reference genomes.

## NCBI submission records
[evidence/ncbi.tsv](evidence/ncbi.tsv) joins the October 2026 GenBank release notices to strains.tsv by NCPPB number and BioSample. WGS master identifiers are distinct from SRA runs. TaxCheck on 15 October 2026 reported P. jejuense as the best match for both sunflower genomes submitted as P. brasiliense. The email did not specify a type assembly accession. NA indicates no value supplied. These percentages are NCBI results and are separate from GTDB alignment fractions. Private messages are excluded.

## SRA metadata
Export the seven BioSamples in strains.tsv together from NCBI SRA Run Selector across SRP676814 and SRP683551. Run `python evidence/sra.py SraRunTable.csv > runs.tsv` and compare with [sra.tsv](evidence/sra.tsv). The script checks the two platforms, projects, layouts, instruments, strain and culture collection numbers. The original single-project export lacks the Illumina runs and should fail.

## Cross-collection comparison in v12
The [NCBI record for LMG 2407](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_922014665.1/) (BioSample SAMEA11051376, author-supplied screenshot) reports 131 contigs and a contig N50 of 133.4 kb in both assembly columns. The tree uses GenBank GCA_922014665.1. NCPPB 355 (GCA_062052475.1) has one 4,787,789 bp circular chromosome (assemblies.tsv). Verdonck et al. [1] link the strain identifiers. The workflow verifies that the tips form a pair and that both terminal lengths are recorded as 0.0 in source.nwk. The tree supplies no separate support value for this pair. Zero reported length is not a whole-genome variant count.

## Table S1
[evidence/holdings.tsv](evidence/holdings.tsv) transcribes NCBI Datasets for [NCPPB 355](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052475.1/) and [LMG 2407](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_922014665.1/) on 17 December 2026. Compare Assembly statistics, RefSeq Annotation details and Quality analysis. Annotation releases GCF_062052475.1-RS_2026_10_23 and GCF_922014665.1-RS_2025_03_09 differ. Both CheckM analyses use the Pectobacterium marker set. NCBI ANI comparisons to type assemblies are separate from the archived GTDB analysis. Both taxonomy checks were inconclusive. Subtract LMG totals from NCPPB totals for differences. Neither the length difference nor the annotation counts identify missing genes.

## Optional holdings comparison figure
Run `python holdings_figure.py` in the same environment from the repository root. See build/holdings_comparison.pdf and .png. This candidate visualises Table S1 and is separate from v14. It uses a common zero baseline for assembly length and N50. No positions or gap lengths are inferred. The coding count difference is a net difference across annotation releases.

For a current metadata check with NCBI Datasets installed, run the following from the repository root. This retrieves summary data only. Keep the archived table unchanged if the live releases differ.

```bash
mkdir -p build
datasets summary genome accession GCF_062052475.1 GCF_922014665.1 > build/holdings.json &&
python3 - <<'PY'
import json
with open('build/holdings.json') as f:
    rows = json.load(f)['reports']
assert len(rows) == 2 and {r['accession'] for r in rows} == {'GCF_062052475.1','GCF_922014665.1'}
for r in rows:
    a = r.get('annotation_info', {})
    print(r['accession'], a.get('name'), a.get('software_version'), a.get('stats', {}))
PY
```

Missing fields are unknown. Aggregate totals alone cannot establish which genes were fragmented.

The server report supplied on 17 December 2026 matched both RefSeq releases. Table S1 uses annotation_info.stats.gene_counts fields protein_coding, non_coding, pseudogene and total. Both reports specify the same method (best-placed reference protein set and GeneMarkS-2+) but different PGAP versions. The plot checks that the categories sum to total for each record.
