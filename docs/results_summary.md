# WES Variant Analysis — Results Summary

## 1. Project Overview

This project analyses paired-end whole-exome sequencing (WES) training
reads using two human reference genome configurations.

The same quality-controlled and trimmed FASTQ reads were used in both
experiments.

- Experiment A: GRCh38.p14 chromosome reference subset.
- Experiment B: hg19 chromosome 8 reference.
- Alignment tool: BWA-MEM.
- Alignment processing: SAMtools.
- Duplicate marking: SAMtools markdup.
- Coverage analysis: BEDTools and SAMtools.
- Variant calling and normalization: BCFtools 1.25.
- Variant annotation: Ensembl VEP 116.3.
- Variant inspection: IGV.

**Dataset limitation:** The training reads are enriched for chromosome 8.
These results should not be interpreted as representative of a complete
human whole-exome sequencing dataset.

## 2. Experiment A — GRCh38

Reference:
`GCF_GRCh38_primary_assembly.fa`

### Alignment metrics

| Metric | Result |
|---|---:|
| Primary reads | 4,295,754 |
| Primary mapped reads | 4,295,729 |
| Mapping percentage | ~100% |
| Properly paired | 99.72% |
| MAPQ >= 20 | 3,869,833 (90.08%) |
| MQ0 reads | 367,394 |
| Supplementary alignments | 1,554 |
| Cross-chromosome mates | 3,390 |
| Duplicate reads | 1,332,363 (~31.0%) |
| Mean insert size | 273.2 bp |
| Mismatch error rate | 0.2414% |

### Whole-chromosome coverage

| Metric | chr8 |
|---|---:|
| Mean depth | 2.057x |
| Breadth of coverage | 3.564% |
| Covered bases | 5,172,938 |

Target-level coverage comparison is pending conversion of the hg19
target BED coordinates to GRCh38.

## 3. Experiment B — hg19 chromosome 8

Reference:
`hg19_chr8.fa`

### Alignment metrics

| Metric | Result |
|---|---:|
| Primary reads | 4,295,754 |
| Primary mapped reads | 4,295,052 |
| Mapping percentage | ~99.98% |
| Properly paired | 99.75% |
| MAPQ >= 20 | 3,875,469 (90.22%) |
| MQ0 reads | 362,505 |
| Supplementary alignments | 905 |
| Cross-chromosome mates | 0 |
| Duplicate reads | 1,333,797 (~31.0%) |
| Mean insert size | 273.2 bp |
| Mismatch error rate | 0.2430% |

**Interpretation:** Zero cross-chromosome mates is expected because this
reference contains only chromosome 8.

### Whole-chromosome coverage

| Metric | chr8 |
|---|---:|
| Mean depth | 2.042x |
| Breadth of coverage | 3.554% |
| Covered bases | 5,202,258 |

### Target-level coverage

Coverage was calculated using the original hg19 Nextera target BED
and a BAM excluding duplicate, secondary, supplementary and unmapped
alignments.

| Metric | Result |
|---|---:|
| Target bases evaluated | 2,221,183 |
| Target bases covered at >=10x | 92.98% |
| Target bases covered at >=20x | 88.94% |
| Target bases covered at >=30x | 83.96% |

Files:
- `results/alignment_hg19/target_coverage.bed`
- `results/alignment_hg19/target_coverage_mean.bed`
- `results/alignment_hg19/target_depth.tsv`

## 4. Preliminary Comparison

| Metric | GRCh38 | hg19 chr8 |
|---|---:|---:|
| Primary mapped reads | 4,295,729 | 4,295,052 |
| MAPQ >=20 | 90.08% | 90.22% |
| Properly paired | 99.72% | 99.75% |
| Duplicate reads | ~31.0% | ~31.0% |
| Mean chr8 depth | 2.057x | 2.042x |
| chr8 breadth | 3.564% | 3.554% |

The alignment metrics are broadly similar. Small differences do not
establish that one reference is universally superior.

A valid target-level comparison requires the hg19 target BED intervals
to be converted to GRCh38 coordinates before calculating coverage
against the GRCh38 BAM.

## 5. Variant Calling and Annotation

Variant calling was performed on the hg19 chromosome 8 alignment using BCFtools 1.25.

The initial callset was normalized against the hg19 chromosome 8 reference. Multiallelic variants were split into individual records while retaining allele-depth sums. Quality filtering used:

- Variant quality (QUAL) >= 30.
- Sample read depth (FORMAT/DP) >= 10.

### 5.1 Variant Calling Results

| Metric | Result |
|---|---:|
| Filtered variant records | 1,989 |
| SNPs | 1,773 |
| Indels | 216 |
| Transitions | 1,238 |
| Transversions | 535 |
| Ti/Tv ratio | 2.31 |

The final filtered callset contained 1,989 records, with no multiallelic records remaining after normalization and splitting.

### 5.2 Variant Effect Annotation

Ensembl VEP version 116.3 was used with the offline GRCh37 cache (GRCh37.p13).

| Metric | Result |
|---|---:|
| Input variants processed | 1,989 |
| Variants filtered out by VEP | 0 |
| Overlapped genes | 683 |
| Overlapped transcripts | 3,438 |
| Transcript annotation rows | 12,820 |
| HIGH-impact transcript rows | 23 |
| Unique HIGH-impact variant positions | 16 |

### 5.3 Most Severe Consequences

| Consequence | Count |
|---|---:|
| Missense | 326 |
| Synonymous | 320 |
| 3' UTR | 941 |
| 5' UTR | 143 |
| Stop gained | 6 |
| Frameshift | 3 |
| Stop lost | 3 |
| Splice acceptor | 2 |
| Splice donor | 1 |
| Start lost | 1 |

These counts represent the most severe consequence assigned to each input variant, not all transcript-level annotations.

### 5.4 High-impact Variant Review

The 23 HIGH-impact transcript annotation rows corresponded to 16 unique genomic positions.

Selected positions were inspected using IGV to assess read-level support. This was a preliminary visual review and does not constitute independent validation.

VEP consequence severity is a computational prediction and should not be interpreted as evidence that a variant is clinically pathogenic.

Important output files:

- `results/variants/hg19_chr8/proband.vcf.gz`
- `results/variants/hg19_chr8/proband.normalized.keepsum.qc.vcf.gz`
- `results/variants/hg19_chr8/proband.vep_annotated.txt`
- `results/variants/hg19_chr8/high_impact_consolidated.tsv`

## 6. Project Status and Next Steps

### Completed

1. Raw and trimmed FASTQ quality assessment.
2. Read trimming and adapter detection.
3. GRCh38 and hg19 chromosome 8 reference preparation.
4. Alignment against both reference configurations.
5. BAM sorting, duplicate marking and alignment assessment.
6. hg19 Nextera target-region coverage assessment.
7. Variant calling, normalization and quality filtering.
8. Variant consequence annotation using Ensembl VEP.
9. Preliminary IGV inspection of selected high-impact variant positions.
10. Workflow and results documentation.

### Remaining Work

1. Convert hg19 Nextera target BED coordinates to GRCh38 using an appropriate chain file.
2. Calculate GRCh38 target coverage.
3. Compare target coverage between the two reference configurations.
4. Analyse padded target regions.
5. Complete final interpretation, limitations and reproducibility review.

### Important Limitations

The dataset is chromosome 8-enriched and is not representative of a complete human WES dataset. The hg19 experiment uses a chromosome 8-only reference, so cross-chromosome alignment comparisons are limited.

A direct target-level comparison requires coordinate conversion of the hg19 BED intervals before calculating GRCh38 coverage.

Variant calls and VEP consequence annotations are computational results requiring further validation. They should not be used for clinical interpretation.
