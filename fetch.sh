#!/bin/sh
# Fetch the exact files this project was built from (Hugging Face, CAMeL-Lab, CC BY-SA 4.0).
# Downloaded 2026-12-27. Run from the folder that should hold raw/.
set -e
mkdir -p raw && cd raw
B=https://huggingface.co/datasets/CAMeL-Lab
curl -sSL "$B/BAREC-X/resolve/main/annotations.parquet" -o BAREC-X__annotations.parquet
curl -sSL "$B/BAREC-X/resolve/main/gpt.parquet"         -o BAREC-X__gpt.parquet
curl -sSL "$B/BAREC-X/resolve/main/gemini.parquet"      -o BAREC-X__gemini.parquet
curl -sSL "$B/BAREC-X/resolve/main/rule_based.parquet"  -o BAREC-X__rule_based.parquet
curl -sSL "$B/BAREC-X/resolve/main/labels.parquet"      -o BAREC-X__labels.parquet
curl -sSL "$B/BAREC-X/resolve/main/README.md"           -o BAREC-X__README.md
for s in train validation test; do
  curl -sSL "$B/BAREC-Shared-Task-2026-doc/resolve/main/data/$s-00000-of-00001.parquet" \
       -o "BAREC-Shared-Task-2026-doc__$s-00000-of-00001.parquet"
done
curl -sSL "$B/BAREC-Shared-Task-2026-doc/resolve/main/README.md" -o BAREC-Shared-Task-2026-doc__README.md
sha256sum *
