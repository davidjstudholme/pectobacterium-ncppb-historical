# Project handover

## Resume here · 17 December 2026

**Current draft:** [v22 Word](manuscript/NCPPB_Pectobacterium_v22.docx) · [v22 PDF](manuscript/NCPPB_Pectobacterium_v22.pdf) · [submission checklist](ROADMAP.md). Check main and any newer author-edited copy before continuing. Submission is pending.
Version 22 uses the author-edited v18-djs and the Society Other Research template. Preserve the manual edits. Figures 1, 2 and S2 are embedded. Supply Figure S1 separately. Lacy et al. Table 1 and Fig. 2 support a qualitative comparison only. Keep FastANI separate from skani. The archived FastANI source is davidjstudholme/pectobacterium-from-pepper, 12_fastani/pectobacterium_ANI_matrix.csv (blob fa8f145ae96cfcbd596f5749a3613dc87779a1b0). The DOI list omits web-only references.

**Reproducibility checkpoint, 17 December 2026.** Run [the isolated workflow](REPRODUCIBILITY.md) before a release or after editing analysis inputs. Three numerical tables and three PNGs matched byte for byte in the tested environment. The four PDF figures matched on rasterisation. A test alteration to strains.tsv failed the expected checksum. These checks cover archived outputs, not fresh taxonomic or assembly runs. Keep the manuscript and analysis version history intact.

**Next action:** Review v22 and check final publisher metadata for reference 1. All seven manifest rows and 14 trimming reports are accounted for in [the assembly evidence](evidence/exeter_12037.md). No need to recover these from the server. The upstream origin of the dtrim suffix is unspecified.

**TYGS completed on 17 December 2026.** Report footer v444. See Table 4 in v5 and evidence/tygs.tsv. Preserve the distinction between database names and TYGS clusters. Check nomenclatural status of proposed P. nicotianae before submission. Keep private job links out of Git. Save the next revision as v22.

## Decisions to preserve

- Working author David J. Studholme, University of Exeter, provisionally sole author. PhytoBacExplorer BBSRC BB/W019183/1. The MRC equipment award requires confirmation.
- The [archived comparisons](evidence/r232.tsv) cover 220 assemblies including one outgroup. The five study genomes in [Table 3](evidence/table3.tsv) exclude sunflower isolates 1231 and 1236. Their GenBank names remain distinct from independent verification.
- NCPPB 1639 has 95.07% ANI to both type-strain representatives at reported precision, with AF 0.832 and 0.829. Retain the single-outgroup caveat. NCPPB 355 and LMG 2407 represent one historical strain.
- Keep the [figure sources](README.md), [DOI list](evidence/Zotero_DOIs.txt) and [assembly profile](evidence/assembly_profile.tsv) aligned with manuscript changes. No unpublished Fera reads are assumed available.

## Update at each pause

Record the date, latest draft, completed work, evidence paths, remaining uncertainties and next action here. Tick matching [roadmap](ROADMAP.md) items only after verification. Preserve earlier drafts and keep credentials and private correspondence outside the repository.

## Previous checkpoints

## Version 2 • 17 December 2026

The draft incorporates the literature review and 660 archived GTDB reference comparisons. No fresh GTDB-Tk or pairwise ANI run was performed. Prioritise independent evidence for the two sunflower strains and 1639. Check agreement of any additional results with the archived comparisons while preserving release and method information. Keep the NCPPB 355/LMG 2407 alias explicit in the manuscript. Review the publication metadata and regenerate references with Zotero before submission.

## Version 3 • 17 December 2026

The author confirmed purchase of genomic DNA from the NCPPB at Fera Science, sequencing by the University of Exeter Sequencing Service and assembly and NCBI deposition by the author. The two new plots use existing data only. Confirm the 11,484 bp replicon annotation against the deposited record before submission. Report assembly recovery separately from biological absence. Pardeshi et al. [8] discuss discrepancies between fragmented and complete genomes.

For the next session, prioritise the Exeter project and library records, raw read accessions, Hybracter version and equipment award. The manuscript retains explicit editorial notes for these items and TYGS. No new GTDB classification or pairwise ANI computation was performed.

## Version 6
TaxCheck explains both sunflower names. All seven BioSamples match the release notices. The 20 selected d4 estimates and intervals matched the TYGS PDF. No SRA run IDs in these messages. Search for PRJNA1423221 and SRA or SRR separately.

## Version 7
All seven PromethION runs matched by BioSample and strain. The only Illumina runs in the export belong to PP1, PP2 and PP5. Check Exeter project 12037 short-read submission status before submission. The instrument field for the Serbian strains cannot confirm the historical run model.

## Version 8
See LITERATURE.md for historical experiments and collection aliases. Preserve the host and substrate distinction for 3074. The 2349 assignment to UCPPB 101 is independent of the tentative LMG alias. Short reads resolved in v9.

## Version 9
The combined BioSample export supersedes the initial project-only search. All 14 runs verified in evidence/sra.tsv. Illumina NovaSeq X under PRJNA1437156 and PromethION under PRJNA1423221. No further read deposition indicated.

## Version 10
The abstract opens with the five strains received as Erwinia aroideae. Preserve the distinction between this historical set and the five currently catalogued as P. brasiliense. DNA purchase and sequencing provenance remain in Methods.

## Version 11
Lead with the agricultural importance and sampling of P. brasiliense and relatives, covering all seven catalogue records. The v12 novelty statement supersedes v11. Preserve the LMG 2407 caveat and earlier collection genome evidence. The v11 tree files supersede those shown in previous drafts. Only the five study tips are green. Retain original phylogeny attribution.

## Version 12
Limit novelty to lack of known publicly available complete genomes before this project. Earlier sequencing and drafts are compatible with this statement. See REPRODUCIBILITY.md for the cross-collection comparison. Neither direct pairwise ANI nor a whole-chromosome SNP count was calculated.

## Version 13
Table S1 records the NCBI comparisons. Interpret the 15 additional protein-coding annotations as a net count difference only. No gene-level recovery claim.

Candidate figure in figures/holdings_comparison.pdf is separate from v13. Live metadata received for v14. Compare annotation dates before interpreting differences.

## Version 14
Both archived PGAP releases matched the server output. Table S1 and the separate candidate figure include all three gene categories. No partial CDS counts or RNA subtypes were reported. Avoid interpreting net differences as gene recovery.

## Version 15
Keep all figure titles and explanatory prose in legends, including future figures. Retain axes, scales and data labels. See README for the standalone comparison legend. Aggregate counts provide neither a gene list nor coordinates. Do not describe 62,627 bp as measured gap length or 15 as a count of missing genes.

## Version 16 review, 17 December 2026
The [Technical Resource description](https://www.microbiologyresearch.org/article-types) covers significant new genome resources. Retain the resource framing and the distinction between public complete genomes and prior drafts. The [Exeter guidance](https://www.exeter.ac.uk/research/facilities/sequencing/termsandfaqs/) assigns MR/M008924/1 to PromethION and BB/Z515942/1 to NovaSeq X. These are equipment acknowledgements, separate from PhytoBacExplorer.

[LPSN](https://lpsn.dsmz.de/species/pectobacterium-nicotianae) lists the name as not validly published. Recheck at submission. GCA_023272715.1 appears in labels.txt and evidence/r232.tsv as a query assigned to P. brasiliense. Keep the reference panels distinct. The abstract now alerts readers to the two borderline assignments. The comparison of holdings is sufficient as Table S1. Avoid inferring gene loss from net counts.

Outstanding checks include reference 9 publication metadata, how the 11,484 bp element is labelled in the NCBI record, final citation formatting, the submission files and author sign-off. Keep the tentative plasmid wording. No submission made.

## Version 17
[GenBank JCEYSF010000002.1](https://www.ncbi.nlm.nih.gov/nuccore/JCEYSF010000002.1/) designates the small replicon plasmid unnamed1. The [assembly view](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_062052474.1/) lists it alongside chromosome CM203848.1. The deposit label is not functional evidence. [Serbian study README](https://github.com/davidjstudholme/pectobacterium-from-pepper) confirms the article DOI from proof. Final journal issue details unverified.

## Version 18
Table 1 prioritises current catalogue names. Historical labels remain in strains.tsv. See LITERATURE.md and evidence/genome_citations.tsv for the full S5 audit. Reference numbers changed. Use the updated Zotero_DOIs.txt.

## Version 19
Figures 1 and S1 use 1.15 pt branches and superscript T after strain identifiers. Original labels, branch lengths and topology remain archived unchanged. The introduction clarifies the two sunflower exclusions and replaces the ambiguous species boundaries sentence.

## Version 20
Figure 2 now shows matching 95% ANI guides on both axes. Only the figure and legend were revised from v19. Preserve any separate author edits.

## Version 21
Panel A includes the 13-115 type assembly as the sole archived P. jejuense query. NCPPB 1231 and 1236 have single-reference TaxCheck results only, shown as a separate inset. No extra coordinates inferred. Panel B retains the 219 ingroup points. Preserve any separate author edits when merging.
