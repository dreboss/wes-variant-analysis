import csv
from collections import defaultdict

base = "results/variants/hg19_chr8/"

evidence_file = base + "high_impact_evidence.tsv"
vep_file = base + "proband.vep_annotated.txt"
output_file = base + "high_impact_consolidated.tsv"

evidence = {}

with open(evidence_file) as f:
    for row in csv.reader(f, delimiter="\t"):
        chrom, pos, ref, alt = row[:4]
        variant_id = f"{chrom.replace('chr', '')}_{pos}_{ref}/{alt}"

        evidence[variant_id] = {
            "QUAL": row[4],
            "DP": row[5],
            "MQ": row[6],
            "GT": row[7],
            "AD": row[9],
        }

annotations = defaultdict(list)

with open(vep_file) as f:
    for line in f:
        if line.startswith("#"):
            continue

        row = line.rstrip("\n").split("\t")

        if len(row) < 14:
            continue

        variant_id = row[0]
        extra = dict(
            item.split("=", 1)
            for item in row[13].split(";")
            if "=" in item
        )

        if extra.get("IMPACT") != "HIGH":
            continue

        annotations[variant_id].append({
            "Gene": extra.get("SYMBOL", ""),
            "Consequence": row[6],
            "Transcript": row[4],
            "Canonical": extra.get("CANONICAL", ""),
            "Impact": extra.get("IMPACT", ""),
        })

fields = [
    "Variant_ID", "Gene", "Consequence", "Transcript",
    "Canonical", "Impact", "QUAL", "DP", "MQ", "GT", "AD"
]

with open(output_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
    writer.writeheader()

    for variant_id, records in annotations.items():
        ev = evidence.get(variant_id, {})

        for record in records:
            writer.writerow({
                "Variant_ID": variant_id,
                **record,
                **ev,
            })

print(f"Saved: {output_file}")
print(f"Unique HIGH-impact variants: {len(annotations)}")
print(f"Transcript annotations: {sum(map(len, annotations.values()))}")
