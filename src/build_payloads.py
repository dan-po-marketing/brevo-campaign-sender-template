from __future__ import annotations

import csv
import json
import sys


def payloads(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as handle:
        return [
            {"to": row["email"], "params": {"name": row["name"], "segment": row["segment"]}}
            for row in csv.DictReader(handle)
        ]


if __name__ == "__main__":
    print(json.dumps(payloads(sys.argv[1]), indent=2))
