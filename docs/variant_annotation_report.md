# Variant Annotation and Prioritisation Report

## 1. Overview

Variant annotation was performed on the chromosome 8 variant callset using Ensembl Variant Effect Predictor (VEP) version 116.3 and the GRCh37 cache.

The input comprised 1,989 provisionally filtered, normalized variant records from the hg19 chromosome 8 analysis.

The objective was to identify predicted functional consequences, prioritise potentially high-impact variants, and examine selected candidates using Integrative Genomics Viewer (IGV).

## 2. Annotation methodology

VEP was run in offline cache mode using:

- Species: *Homo sapiens*
- Assembly: GRCh37
- VEP version: 116.3
- Cache: Ensembl release 116
- Annotation options: gene symbols, canonical transcripts and biotypes

The input chromosome identifier was changed from `chr8` to `8` in a separate temporary VCF to match the chromosome naming used by the VEP cache. The original VCF was preserved.

## 3. Consequence distribution

VEP generated 12,820 transcript-level annotation rows.

The most frequent consequences included:

| Consequence | Annotation rows |
|---|---:|
| Downstream gene variant | 4,019 |
| 3′ UTR variant | 1,894 |
| Upstream gene variant | 1,508 |
| Non-coding transcript exon variant | 1,090 |
| Synonymous variant | 991 |
| Intron variant | 827 |
| Missense variant | 822 |
| 5′ UTR variant | 386 |
| Stop gained | 11 |
| Frameshift variant | 4 |

Some rows contain multiple consequence terms. Counts represent transcript annotations, not unique genomic variants.

## 4. Predicted impact distribution

| Impact | Annotation rows | Percentage |
|---|---:|---:|
| MODIFIER | 10,818 | 84.38% |
| LOW | 1,084 | 8.46% |
| MODERATE | 895 | 6.98% |
| HIGH | 23 | 0.18% |
| **Total** | **12,820** | **100%** |

The 23 HIGH-impact annotations corresponded to 16 unique genomic variant positions.

Multiple transcript annotations were retained for variants affecting more than one transcript.

## 5. High-impact candidate prioritisation

The 16 unique positions were extracted and combined with VCF evidence, including genotype, sequencing depth, allele depth, mapping quality and variant quality.

The consolidated evidence is available at:

`results/variants/hg19_chr8/high_impact_consolidated.tsv`

Four candidates received preliminary visual inspection in IGV:

| Gene | Position (hg19 chr8) | Predicted consequence | Preliminary observation |
|---|---:|---|---|
| LPL | 19,819,724 | Stop gained | Alternate allele consistently visible in read pileup |
| CA2 | 86,385,980 | Stop gained | Consistent alternate allele support |
| VPS13B | 100,133,706 | Stop gained | Consistent alternate allele support |
| RECQL4 | 145,738,767 | Splice donor / frameshift | Repeated deletion pattern visible across reads |

These observations support further investigation but do not constitute independent experimental validation.

## 6. Quality considerations

Several candidates require additional scrutiny.

- FAM86B1 and FAM86B2 have relatively low mapping quality values.
- PCMTD1 has an alternate allele fraction of approximately 20.9%, despite a heterozygous genotype.
- PRKDC has an alternate allele fraction of approximately 75%, despite a homozygous alternate genotype.
- Indel candidates require careful inspection of local alignment and breakpoint representation.
- Transcript-specific consequences should be checked against the relevant transcript and coding sequence.

VEP impact categories describe predicted molecular consequences. They do not establish clinical pathogenicity.

## 7. Limitations

1. The dataset is chromosome 8-enriched and is not representative of a complete clinical whole-exome sequencing sample.
2. The variant callset is provisional and has not undergone comprehensive clinical-grade validation.
3. Multiple transcript annotations can arise from a single genomic variant.
4. IGV inspection is a visual quality assessment, not an independent confirmation method.
5. No pathogenicity classification or disease diagnosis is made from these results.
6. Further investigation would require transcript-level validation, population frequency assessment, independent evidence and, where appropriate, experimental confirmation.

## 8. Conclusion

VEP annotation identified a broad distribution of predicted functional consequences across the chromosome 8 variant callset.

Twenty-three HIGH-impact transcript annotations representing 16 unique genomic positions were identified. Four candidates were examined visually in IGV and showed preliminary read-level support.

The results demonstrate an integrated workflow for variant annotation, prioritisation and visual quality assessment. Further validation is required before biological or clinical conclusions can be drawn.

## 9. Reproducibility

Key outputs:

- `results/variants/hg19_chr8/proband.vep_annotated.txt`
- `results/variants/hg19_chr8/high_impact_positions.tsv`
- `results/variants/hg19_chr8/high_impact_evidence.tsv`
- `results/variants/hg19_chr8/high_impact_consolidated.tsv`

VEP cache: Ensembl release 116, GRCh37.

