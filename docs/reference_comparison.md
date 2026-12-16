# GRCh38 vs hg19 — Target Coverage Comparison

## 1. Objective

This analysis compares target-region sequencing coverage between two reference genome configurations using the same quality-controlled and trimmed paired-end sequencing reads.

- Experiment A: GRCh38.p14 primary assembly subset.
- Experiment B: hg19 chromosome 8 reference.
- Target design: Nextera chromosome 8 target intervals.
- Alignment tool: BWA-MEM.
- Coverage tools: BEDTools and SAMtools.

The dataset is chromosome 8-enriched and is not representative of a complete human WES dataset.

## 2. Target Coordinate Conversion

The original hg19 Nextera target BED contained 6,930 intervals.

UCSC LiftOver was used with the `hg19ToHg38.over.chain.gz` chain file to convert the intervals to GRCh38 coordinates.

| Conversion metric | Result |
|---|---:|
| Original hg19 intervals | 6,930 |
| Converted GRCh38 intervals | 6,930 |
| Unmapped intervals | 0 |
| Conversion rate | 100% |

The converted BED chromosome identifier was changed from `chr8` to `NC_000008.11` to match the NCBI GRCh38 reference FASTA.

All 6,930 converted intervals passed coordinate validation against the GRCh38 chromosome 8 length of 145,138,636 bp.

## 3. Coverage Methodology

Coverage was calculated using duplicate-excluded BAM files for both reference configurations.

The following alignment categories were excluded:

- Unmapped reads.
- Secondary alignments.
- Supplementary alignments.
- Duplicate reads.

Per-base depth was calculated using `samtools depth`, and coverage thresholds were assessed at 10×, 20× and 30×.

## 4. Target Coverage Results

| Metric | GRCh38 | hg19 |
|---|---:|---:|
| Target intervals | 6,930 | 6,930 |
| Target bases evaluated | 2,220,777 | 2,221,183 |
| Bases at ≥10× | 92.97% | 92.98% |
| Bases at ≥20× | 88.93% | 88.94% |
| Bases at ≥30× | 83.95% | 83.96% |

## 5. Interpretation

The two reference configurations produced nearly identical target coverage results.

The differences were:

- 0.01 percentage points at ≥10×.
- 0.01 percentage points at ≥20×.
- 0.01 percentage points at ≥30×.

These small differences do not demonstrate a meaningful coverage advantage for either reference configuration in this dataset.

The total number of evaluated target bases differed by 406 bases following coordinate conversion.

## 6. Limitations

1. The sequencing dataset is chromosome 8-enriched and does not represent a complete human WES dataset.
2. The hg19 experiment uses a chromosome 8-only reference, whereas the GRCh38 experiment uses a primary assembly subset.
3. Coordinate conversion can introduce differences in interval boundaries and representation.
4. Coverage similarity in this dataset does not establish universal equivalence between GRCh38 and hg19.
5. The comparison evaluates target coverage, not variant concordance or clinical accuracy.

## 7. Conclusion

Using the same trimmed sequencing reads and corresponding chromosome 8 Nextera target regions, GRCh38 and hg19 produced nearly identical target coverage at 10×, 20× and 30×.

This demonstrates comparable target coverage for the specific chromosome 8-enriched training dataset, while broader conclusions would require representative whole-exome data and additional comparative analyses.
