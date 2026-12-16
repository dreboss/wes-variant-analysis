# WES Analysis Workflow

## 1. Project Overview

Paired-end WES training reads were analysed against two reference
configurations:

-   GRCh38.p14 chromosome reference subset.
-   hg19 chromosome 8 reference.

The same trimmed FASTQ reads were used in both experiments.

**Dataset limitation:** The training reads are enriched for chromosome 8
and do not represent a complete human exome.

## 2. Software and Environment

Analysis environment: Ubuntu 24.04 under WSL2.

Conda environment: `wes`


| Tool | Version |
|---|---|
| FastQC | 0.13.0 |
| MultiQC | 1.35 |
| fastp | 1.4.0 |
| BWA | 0.7.19-r1273 |
| SAMtools | 1.25 |
| BEDTools | 2.31.1 |


Activate the environment:

``` bash
conda activate wes
```


## 3. Input Data

-   `data/raw/proband_R1.fq.gz`
-   `data/raw/proband_R2.fq.gz`

Source: Galaxy exome sequencing training dataset, Zenodo record 3243160.

## 4. Quality Control and Trimming

FastQC and MultiQC were used for initial quality assessment.

fastp was used for adapter detection and quality filtering:

``` bash
fastp \
-i data/raw/proband_R1.fq.gz \
-I data/raw/proband_R2.fq.gz \
-o data/processed/proband_R1.trimmed.fq.gz \
-O data/processed/proband_R2.trimmed.fq.gz \
--detect_adapter_for_pe \
--qualified_quality_phred 20 \
--length_required 50 \
--thread 4 \
-h results/qc/fastp/fastp_report.html \
-j results/qc/fastp/fastp_report.json
```

FastQC and MultiQC were subsequently run on the trimmed reads.

Output directories:

-   `results/qc/`
-   `results/qc/fastqc_trimmed/`
-   `results/qc/multiqc_trimmed/`

## 5. Reference Preparation

### Experiment A: GRCh38

Reference: `reference/GRCh38/GCF_GRCh38_primary_assembly.fa`

``` bash
bwa index reference/GRCh38/GCF_GRCh38_primary_assembly.fa
```

### Experiment B: hg19 chromosome 8

Reference: `reference/hg19_chr8/hg19_chr8.fa`

``` bash
bwa index reference/hg19_chr8/hg19_chr8.fa
```

## 6. Read Alignment

### GRCh38

``` bash
bwa mem -t 4 \
reference/GRCh38/GCF_GRCh38_primary_assembly.fa \
data/processed/proband_R1.trimmed.fq.gz \
data/processed/proband_R2.trimmed.fq.gz \
> results/alignment/proband.sam
```

### hg19 chromosome 8

``` bash
bwa mem -t 4 \
reference/hg19_chr8/hg19_chr8.fa \
data/processed/proband_R1.trimmed.fq.gz \
data/processed/proband_R2.trimmed.fq.gz \
> results/alignment_hg19/proband.sam
```
## 7. BAM Processing

Both reference experiments followed the same BAM processing workflow:

1. Coordinate sorting.
2. BAM indexing.
3. Name sorting.
4. Mate information correction using `samtools fixmate`.
5. Coordinate sorting after mate correction.
6. Duplicate marking using `samtools markdup`.
7. Indexing the final BAM.

### Experiment A: GRCh38

```bash
# Coordinate sort
samtools sort -@ 4 -o results/alignment/proband.sorted.bam results/alignment/proband.sam

# Index
samtools index results/alignment/proband.sorted.bam

# Name sort
samtools sort -n -@ 4 -o results/alignment/proband.namesort.bam results/alignment/proband.sorted.bam

# Fix mate information
samtools fixmate -m results/alignment/proband.namesort.bam results/alignment/proband.fixmate.bam

# Coordinate sort
samtools sort -@ 4 -o results/alignment/proband.fixmate.sorted.bam results/alignment/proband.fixmate.bam

# Mark duplicates
samtools markdup -@ 4 -s results/alignment/proband.fixmate.sorted.bam results/alignment/proband.markdup.bam

# Index final BAM
samtools index results/alignment/proband.markdup.bam
```

### Experiment B: hg19 chromosome 8

```bash
# Coordinate sort
samtools sort -@ 4 -o results/alignment_hg19/proband.sorted.bam results/alignment_hg19/proband.sam

# Index
samtools index results/alignment_hg19/proband.sorted.bam

# Name sort
samtools sort -n -@ 4 -o results/alignment_hg19/proband.namesort.bam results/alignment_hg19/proband.sorted.bam

# Fix mate information
samtools fixmate -m results/alignment_hg19/proband.namesort.bam results/alignment_hg19/proband.fixmate.bam

# Coordinate sort
samtools sort -@ 4 -o results/alignment_hg19/proband.fixmate.sorted.bam results/alignment_hg19/proband.fixmate.bam

# Mark duplicates
samtools markdup -@ 4 -s results/alignment_hg19/proband.fixmate.sorted.bam results/alignment_hg19/proband.markdup.bam

# Index final BAM
samtools index results/alignment_hg19/proband.markdup.bam

```

## 8. Alignment Assessment

### Experiment A: GRCh38

```bash
samtools flagstat results/alignment/proband.markdup.bam
samtools stats results/alignment/proband.markdup.bam
samtools coverage results/alignment/proband.markdup.bam
```

### Experiment B: hg19 chromosome 8

```bash
samtools flagstat results/alignment_hg19/proband.markdup.bam
samtools stats results/alignment_hg19/proband.markdup.bam
samtools coverage results/alignment_hg19/proband.markdup.bam

```


## 9. Target Coverage Analysis

A duplicate-excluded BAM was generated:

``` bash
samtools view -@ 4 -b -F 0xF04 \
results/alignment_hg19/proband.markdup.bam \
> results/alignment_hg19/proband.nodups.bam
```

The original hg19 Nextera target BED was used:

`reference/hg19_chr8/Nextera_Target.hg19.chr8.bed`

BEDTools target coverage:

``` bash
bedtools coverage \
-a reference/hg19_chr8/Nextera_Target.hg19.chr8.bed \
-b results/alignment_hg19/proband.nodups.bam \
> results/alignment_hg19/target_coverage.bed
```

Mean target depth:

``` bash
bedtools coverage -mean \
-a reference/hg19_chr8/Nextera_Target.hg19.chr8.bed \
-b results/alignment_hg19/proband.nodups.bam \
> results/alignment_hg19/target_coverage_mean.bed
```

Per-base target depth:

``` bash
samtools depth -a \
-b reference/hg19_chr8/Nextera_Target.hg19.chr8.bed \
results/alignment_hg19/proband.nodups.bam \
> results/alignment_hg19/target_depth.tsv
```

## 10. Coverage Threshold Assessment

AWK was used to calculate the percentage of target bases reaching 10x,
20x and 30x:

``` bash
awk '
{
    total++
    if ($3 >= 10) d10++
    if ($3 >= 20) d20++
    if ($3 >= 30) d30++
}
END {
    printf "Total target bases: %d\n", total
    printf "At least 10x: %.2f%%\n", 100*d10/total
    printf "At least 20x: %.2f%%\n", 100*d20/total
    printf "At least 30x: %.2f%%\n", 100*d30/total
}' results/alignment_hg19/target_depth.tsv
```

## 11. Reference Comparison Considerations

The hg19 target BED coordinates cannot be applied directly to GRCh38.

The intervals must first be converted to GRCh38 coordinates using an
appropriate chain file.

The hg19 reference contains only chromosome 8. Therefore, zero
cross-chromosome mate alignments in this experiment is expected.

## 12. Results and Future Work

Results summary: `docs/results_summary.md`

Important output directories:

-   `results/qc/`
-   `results/alignment/`
-   `results/alignment_hg19/`

Remaining work:

1.  Convert hg19 target coordinates to GRCh38.
2.  Calculate GRCh38 target coverage.
3.  Compare target coverage between references.
4.  Analyse padded target regions.
5.  Perform variant calling and annotation.
