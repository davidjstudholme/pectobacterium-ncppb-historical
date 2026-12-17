# Seven historical Pectobacterium genomes
Working material for a Technical Resource in Access Microbiology. David J. Studholme, University of Exeter. BioProject [PRJNA1423221](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1423221).

[Submission roadmap](ROADMAP.md) · [Resume from the handover](HANDOVER.md)

[Sequencing and assembly evidence](evidence/exeter_12037.md) · [Read pair counts](evidence/trimming.tsv)
[Illumina and Nanopore accessions by BioSample](evidence/sra.tsv)
[Table S1. NCPPB 355 and LMG 2407](evidence/holdings.tsv)
[Genome citation audit across all 220 tree tips](evidence/genome_citations.tsv)

## Reproduce the analyses

[Setup, inputs and checks](REPRODUCIBILITY.md) · [Python dependencies](requirements-lock.txt) · [Analysis entry point](reproduce.py)

With the pinned environment installed, run `python reproduce.py`. It checks the archived data, rebuilds three numerical tables and all four figures, and writes verified outputs under `build/`. Use this command to preserve the tracked copies. The individual plotting scripts below write directly into the repository.

## Project files

- **Manuscript v19** · [Word](manuscript/NCPPB_Pectobacterium_v19.docx) · [PDF](manuscript/NCPPB_Pectobacterium_v19.pdf) · [Outstanding checks](HANDOVER.md)
- **Figures** · [Overview](figures/Figure_1.pdf) · [All 220 genomes](figures/Figure_S1.pdf) · [Type-strain ANI](figures/Figure_2.pdf) · [Assembly profiles](figures/Figure_S2.pdf)
- **Data** · [Strain provenance](strains.tsv) · [Assembly statistics](assemblies.tsv)

This working draft covers seven strains accessioned between 1954 and 1979. The published phylogeny includes five strains catalogued as *P. brasiliense*. [TYGS comparisons](evidence/tygs.tsv) group 3074 with *P. brasiliense*, four with proposed ‘*P. nicotianae*’ (552 and 1639 are borderline), and both sunflower isolates with *P. jejuense*. NCPPB 1380 is outside the study set.

## Supporting material

- **Supporting evidence** · [Literature review](LITERATURE.md) · [Archived GTDB-Tk results and ANI](evidence/README.md) · [Table 3](evidence/table3.tsv) · [All drafts](manuscript/)

## Interpretation

NCPPB 355 and LMG 2407 are historical identifiers for the same strain. Both terminal branches are zero in the archived tree, supporting the link between the two holdings. The [LMG draft](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_922014665.1/) comprises 131 contigs compared with one circular chromosome for NCPPB 355. NCPPB 1639 has 95.07% ANI to both type-strain representatives at reported precision. The archived GTDB-Tk screen assigned it to *P. brasiliense*. The two sunflower isolates were absent from the screen.

## Strains

| NCPPB | Country | Host | Year added | GenBank assembly |
|---|---|---|---|---|
| [355](https://ncppb.fera.co.uk/furtherinfo/355) | Tanzania | *Solanum lycopersicum* | 1954 | [GCA_062052475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052475.1/) |
| [552](https://ncppb.fera.co.uk/furtherinfo/552) | Israel | *Zea mays* | 1958 | [GCA_062052474.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052474.1/) |
| [1231](https://ncppb.fera.co.uk/furtherinfo/1231) | Uganda | *Helianthus annuus* | 1962 | [GCA_062053317.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062053317.1/) |
| [1236](https://ncppb.fera.co.uk/furtherinfo/1236) | Zambia | *Helianthus annuus* | 1962 | [GCA_062053316.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062053316.1/) |
| [1639](https://ncppb.fera.co.uk/furtherinfo/1639) | Uganda | *Borago officinalis* | 1964 | [GCA_062052476.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052476.1/) |
| [2349](https://ncppb.fera.co.uk/furtherinfo/2349) | Italy | *Cucurbita pepo* | 1971 | [GCA_062052477.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052477.1/) |
| [3074](https://ncppb.fera.co.uk/furtherinfo/3074) | USA | *Beta vulgaris* | 1979 | [GCA_062052473.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052473.1/) |

## Phylogenetic context

![Overview of the previously published tree with five NCPPB genomes highlighted in green](figures/Figure_1.png)

## Sources and reproduction

- strains.tsv transcribes the seven supplied NCPPB records. Each record has the address https://ncppb.fera.co.uk/furtherinfo/ followed by its number. Dashes denote missing dates. Assembly identifiers and assemblies.tsv come from [the assembly catalogue and assembly_runs.tsv](https://github.com/davidjstudholme/assembling-bacterial-genomes). The two genus-only culture records correspond to GenBank P. jejuense.
- Source material from [Popović Milovanović et al.](https://doi.org/10.1099/mgen.0.001954), [archive](https://doi.org/10.5281/zenodo.25091597), [repository](https://github.com/davidjstudholme/pectobacterium-from-pepper). source.nwk corresponds to 03_workdir/results/trees/pectobacterium_brasiliense_fastree_all.fasttree, labels.txt to 01_genomes/genomes.txt and gtdb.txt to 13_GTDB-Tk/itol_gtdb_colorstrip.txt.
- Run python tree.py here with Biopython and matplotlib. This redraws an existing tree. Figure_1 collapses subtrees without focal tips at their ancestral nodes. Figure_S1 retains all 220 terminals. Original local support values remain in source.nwk. The plotting code retains branch lengths and omits numeric node labels. No new inference was performed.

## Version 3 figures

![ANI to the two type-strain representatives for the 219 ingroup assemblies](figures/Figure_2.png)

Run `python resource_figures.py` from the repository root with matplotlib installed. Figure 2 uses [archived GTDB-Tk output](evidence/r232.tsv) and [strain identifiers](strains.tsv). It excludes the outgroup from the queries and checks that all 219 points lie within the axes. Points may overlap. The two sunflower isolates were outside the archived analysis.

Figure S2 and [its numerical data](evidence/assembly_profile.tsv) use the seven assembly records. The longest contig represents the chromosome. Only NCPPB 552 had a separate circular contig, classified by Hybracter as a putative plasmid. No inference of plasmid absence in the original isolates follows from the other six assemblies.

[Candidate holdings comparison](figures/holdings_comparison.pdf) · [Regenerate and check metadata](REPRODUCIBILITY.md#optional-holdings-comparison-figure)

**Candidate figure legend.** Assembly continuity and RefSeq annotations for two holdings of the same tomato isolate. Green represents NCPPB 355 and purple represents LMG 2407. Bars show total assembly length and contig N50 on a shared linear scale starting at zero. They do not indicate chromosome positions. Counts are from the PGAP releases listed in Table S1.
