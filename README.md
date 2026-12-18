# Whole Exome Sequencing (WES) Variant Analysis

A reproducible bioinformatics project demonstrating quality control, reference alignment, variant calling, variant filtering, functional annotation and preliminary variant prioritisation using human sequencing data.

## 1. Project Overview

This project implements a hands-on Whole Exome Sequencing (WES) analysis workflow using paired-end sequencing data.

The analysis covers raw read quality assessment, adapter and quality trimming, reference genome alignment, BAM processing, SNV and indel detection, variant normalisation, functional annotation and visual inspection of selected variant candidates.

A comparative alignment analysis was also performed using GRCh38 primary assembly and an hg19 chromosome 8 reference.

## 2. Project Objectives

- Assess raw sequencing quality using FastQC and MultiQC.
- Perform adapter trimming and quality filtering using fastp.
- Align paired-end reads to human reference sequences using BWA-MEM.
- Process and assess BAM files using SAMtools.
- Mark PCR/optical duplicate candidates.
- Evaluate alignment quality and target-region coverage.
- Detect SNVs and indels using BCFtools.
- Normalise and filter variant calls.
- Annotate variants using Ensembl Variant Effect Predictor (VEP).
- Prioritise selected variants using annotation and read-level evidence.
- Inspect selected candidates using Integrative Genomics Viewer (IGV).

## 3. Analysis Workflow

```text
Raw FASTQ files
      |
      v
Raw Read Quality Control
(FastQC / MultiQC)
      |
      v
Read Trimming and Filtering
(fastp)
      |
      v
Post-trimming Quality Control
(FastQC / MultiQC)
      |
      v
Reference Genome Alignment
(BWA-MEM)
      |
      v
BAM Processing and Assessment
(SAMtools)
      |
      v
Duplicate Marking
      |
      v
Variant Calling
(BCFtools)
      |
      v
Variant Normalisation and Filtering
      |
      v
Functional Annotation
(Ensembl VEP)
      |
      v
Variant Prioritisation and Inspection
(IGV)
```

## 4. Reference Genome Comparison

Two reference configurations were investigated:

**Experiment A: GRCh38**
- GRCh38.p14 primary assembly.
- Primary chromosomes 1–22, X, Y and mitochondrial DNA.
- Alignment performed using BWA-MEM.

**Experiment B: hg19 chromosome 8**
- hg19 chromosome 8 reference.
- Used for the chromosome 8-focused variant analysis.
- Variant annotation performed against the GRCh37 Ensembl VEP cache.

The same trimmed paired-end sequencing reads were used for both experiments.

## 5. Tools and Technologies

| Tool | Purpose |
|---|---|
| FastQC | Read quality assessment |
| MultiQC | QC report aggregation |
| fastp | Adapter trimming and quality filtering |
| BWA-MEM | Sequence alignment |
| SAMtools | BAM processing and statistics |
| BEDTools | Target-region coverage analysis |
| BCFtools | Variant calling and filtering |
| Ensembl VEP | Functional variant annotation |
| IGV | Visual alignment and variant inspection |
| Python | Analysis scripting |
| Linux / Bash | Workflow execution |
| Conda | Environment management |

## 6. Repository Structure

```text
wes-variant-analysis/
├── data/
│   ├── raw/
│   └── processed/
├── reference/
│   ├── GRCh38/
│   └── hg19_chr8/
├── results/
│   ├── qc/
│   ├── alignment/
│   ├── alignment_hg19/
│   └── variants/
├── scripts/
├── workflow/
├── docs/
│   ├── workflow.md
│   ├── results_summary.md
│   └── variant_annotation_report.md
├── README.md
└── LICENSE
```

## 7. Key Results

### Read Quality Control
- Paired-end FASTQ data processed using fastp.
- Approximately 89.77% of read pairs retained after trimming and filtering.
- Post-trimming read quality improved.

### Alignment
- High mapping rates obtained in both reference configurations.
- Approximately 99.98% primary read mapping in the hg19 chromosome 8 experiment.
- Duplicate marking and alignment statistics were assessed.

### Coverage
- Target-region coverage assessed using BEDTools and SAMtools.
- Approximately 92.98% of target bases achieved at least 10× coverage in the hg19 chromosome 8 analysis.

### Variant Analysis
- SNVs and indels identified using BCFtools.
- Variants normalised and provisionally filtered.
- 1,989 records retained in the provisional filtered callset.

### Functional Annotation
- Ensembl VEP 116.3 used with the GRCh37 cache.
- 12,820 transcript-level annotation rows generated.
- 23 HIGH-impact transcript annotations corresponding to 16 unique genomic positions identified.
- Selected candidates inspected visually using IGV.

Detailed results are available in the `docs/` directory.

## 8. Reproducibility

The project uses separate Conda environments for WES processing and VEP annotation.

Key software versions and workflow details are documented in the project reports.

Reference genome files and analysis outputs are organised separately to support reproducibility.

## 9. Limitations

- The sequencing dataset is chromosome 8-enriched and should not be interpreted as a representative whole-exome sample.
- The two reference configurations differ in genomic scope and are not directly equivalent alignment benchmarks.
- Variant calls and annotations are provisional research outputs.
- Predicted functional consequences do not establish clinical pathogenicity.
- Selected candidate variants require further validation.

## 10. Project Status

**Completed:** Initial end-to-end analysis, reference comparison, variant calling, functional annotation and preliminary IGV inspection.

**Ongoing opportunities:** Workflow automation, expanded variant quality assessment, population-frequency annotation, improved reproducibility and further candidate validation.

## 11. Author

Bioinformatics | Genomics | Computational Biology

GitHub: https://github.com/dreboss/wes-variant-analysis

## 12. Verified Project Status

The WES workflow completed its initial quality-control, reference alignment, BAM processing, variant calling and quality-based filtering stages.

Key GRCh38 results:
- 5,858 raw variants identified.
- 5,127 SNPs and 731 indels.
- 4,678 variants retained after DP ≥10 and GQ ≥30 filtering.
- Filtered Ti/Tv ratio: 2.21.
- Target coverage: 92.97% at ≥10×, 88.93% at ≥20× and 83.95% at ≥30×.

**Functional annotation limitation:** Ensembl VEP was explored, but its annotation results were not fully verified. No confirmed transcript-level functional consequences or clinical interpretations are claimed.

The dataset is chromosome 8-enriched and is not representative of a complete clinical WES dataset. All findings are research outputs, not clinically validated results.
