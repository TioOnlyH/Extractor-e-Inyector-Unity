import sys
import json

if len(sys.argv) < 3:
    sys.exit(1)

json_file = sys.argv[1]
tsv_file = sys.argv[2]

with open(json_file, "r", encoding="utf-8") as f:
    data = json.load(f)

with open(tsv_file, "w", encoding="utf-8") as f:
    for k, v in data.items():
        if k:
            f.write(f"{k}\t{v}\n")
