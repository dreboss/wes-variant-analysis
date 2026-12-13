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

## 5. Next Steps

1. Convert the hg19 Nextera target BED to GRCh38 coordinates using
   an appropriate chain file.
2. Calculate GRCh38 target coverage using the converted BED.
3. Compare target coverage at 10x, 20x and 30x.
4. Analyse the padded target regions.
5. Perform variant calling and variant annotation.
6. Document the workflow and results for reproducibility.

