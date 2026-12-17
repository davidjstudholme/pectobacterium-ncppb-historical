# Exeter sequencing records for seven historical strains

Checked 17 December 2026 against the original project 12037 archive. The [seven matching rows](exeter_12037.tsv) come from the [assembly repository QC index](https://github.com/davidjstudholme/assembling-bacterial-genomes/blob/main/exeter-12037-12297/qc_index.tsv). The facility used numbers without the NCPPB prefix. The project, well and sample labels agree across records. Verify the actual assembly inputs separately.

- Joint 11925/12037 EXSQ SOP034 v3 workbook, half-reaction rows 47–51 and 73–74, Upload to LIMS 12037 rows 24–28 and 50–51. The calculated inputs are 50 ng each. NEBNext Ultra II FS (E7805), half-volume reactions and six PCR cycles.
- 12037_X0106_sequencing_qc.html confirms S42–S46 and S68–S69. The facility reports 2 × 150 bp. R1 counts exclude R2. The fastp summary does not establish which files entered Hybracter.
- P0224_260302_12037_nanoplot_summary.csv contains all seven numeric labels. The March run report report_PBK60708_20260302_1351_8f85cbfc.html is summarised in the [methods guide](https://github.com/davidjstudholme/assembling-bacterial-genomes/blob/main/SEQUENCING_METHODS.md). Use the project and date to distinguish runs.
- NovaSeq X is supported by [another sample on X0106](https://github.com/davidjstudholme/xanthomonas-olitorii/blob/main/docs/exeter-methods.md). Check the run sheet or deposited metadata before assigning the model to these accessions.

## Draft Methods text pending input verification

The University of Exeter Sequencing Service prepared paired-end Illumina libraries using the NEBNext Ultra II FS DNA Library Prep Kit in half-volume reactions with six cycles of amplification. Sequencing yielded 2 × 150 bp reads. The service also generated Oxford Nanopore reads on a PromethION using a FLO-PRO114M flow cell and the Native Barcoding Kit 96 V14 (SQK-NBD114-96). MinKNOW v25.05.14 performed super-accurate basecalling with a minimum Q score of 10.

## Outstanding evidence

Check the assembly input manifest, Hybracter command and version, any pre-assembly processing, Illumina model, SRA run accessions for each platform and applicability of the equipment acknowledgement. No need to retrieve the existing workbook or QC reports again.
