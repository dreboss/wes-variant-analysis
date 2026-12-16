# Off-Target Variant Mapping Investigation

## 1. Objective

Investigate filtered variant calls outside chromosome 8 in the chromosome 8-enriched WES training dataset.

## 2. Initial Findings

The filtered GRCh38 call set contained 4,678 records:

| Chromosome | Variant records |
|---|---:|
| Chromosome 8 | 4,660 |
| Chromosome 18 | 15 |
| Chromosome 22 | 3 |

## 3. Chromosome 18 Investigation

Investigated region: NC_000018.10:11609900-11610300.

- 139 reads overlapped the region.
- Mean MAPQ: 24.87.
- MAPQ below 20: 50 reads (35.97%).
- MAPQ at least 20: 89 reads (64.03%).

Several reads contained alternative alignment tags pointing to chromosomes 8 and 17.

## 4. Chromosome 22 Investigation

Investigated region: NC_000022.11:11279100-11279300.

- 85 reads overlapped the region.
- Mean MAPQ: 19.29.
- MAPQ below 20: 28 reads (32.94%).
- MAPQ at least 20: 57 reads (67.06%).

Read alignments showed alternative genomic placements, including chromosomes 8, 14 and 20.

## 5. Interpretation

Both investigated regions show evidence of ambiguous read mapping.

The chromosome 18 and chromosome 22 variant calls should therefore be treated cautiously.

Regional mapping statistics do not establish that every variant in these regions is an artifact. Variant-specific read support and independent validation would be needed for stronger conclusions.

## 6. Limitations

1. The dataset is chromosome 8-enriched.
2. Regional MAPQ summaries do not directly measure the mapping quality of every variant-supporting read.
3. Alternative alignments may indicate repetitive or homologous genomic sequence.
4. No independent validation of these off-target calls has been performed.

## 7. Conclusion

The off-target calls on chromosomes 18 and 22 occur in regions with evidence of ambiguous mapping. These findings demonstrate the importance of evaluating mapping quality and alternative alignments in addition to genotype depth and quality.
