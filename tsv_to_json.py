import sys
import json
import os

if len(sys.argv) < 3:
    sys.exit(1)

tsv_file = sys.argv[1]
json_file = sys.argv[2]

data = {}
with open(tsv_file, "r", encoding="utf-8") as f:
    for line in f:
        parts = line.split("\t", 1)
        if len(parts) == 2:
            key = parts[0]
            val = parts[1].strip("\n\r")
            data[key] = val

if os.path.exists(json_file):
    try:
        with open(json_file, "r", encoding="utf-8") as old_f:
            old_data = json.load(old_f)
            for k in old_data:
                if k in data and old_data[k].strip() != "":
                    data[k] = old_data[k]
    except:
        pass

with open(json_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
