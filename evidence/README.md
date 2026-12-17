# Archived ANI and alignment fractions

[Offline copy](../inputs/r232_source.tsv.gz) · [Reproduction guide](../REPRODUCIBILITY.md) · [Source summary](https://github.com/davidjstudholme/pectobacterium-from-pepper/blob/23bafb22780edcac781c65dc4de84f0a44867cfd/13_GTDB-Tk/gtdbtk_results_retry/gtdbtk.bac120.summary.tsv) from the Serbian study, GTDB-Tk 2.8.0, R232. SHA-256 of the downloaded TSV is 51334b9eefb446baccac88701e6e770e2ec0444d44cbd99ab113b24ba2ec157c.

Run `python evidence/extract.py /path/to/gtdbtk.bac120.summary.tsv` and `python evidence/summary.py` from the repository root with Python 3. The first script combines the closest reference and other related references, preserving the precision of the archived ANI (%) and alignment fraction (0–1). The second verifies membership against labels.txt and extracts Table 3. All 220 records use ani_screen. The 95% comparison is descriptive and does not reproduce the GTDB assignment algorithm.

[220 queries × three references](r232.tsv) · [Five study queries](table3.tsv)

The three representatives in order are CFBP 6617 (GCF_016950255.1), CFBP 8736 (GCF_013449685.1) and 13-115 (GCF_026800125.1). The first and third represent type strains. LMG 21371 in Figure 1 is a separate assembly of the same type strain as CFBP 6617.

These are archived query-to-reference comparisons. There is no direct ANI measurement between NCPPB 355 and LMG 2407 in this table. The apparent tie for NCPPB 1639 is limited to reported precision. Neither sunflower genome was in the archived run. No scores were imputed.
