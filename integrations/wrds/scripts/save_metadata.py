"""Write a small, human-readable extraction metadata record.

This script does not connect to WRDS and never reads credentials.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--source", required=True)
    parser.add_argument("--table", required=True)
    parser.add_argument("--grain", required=True)
    parser.add_argument("--row-count", type=int, required=True)
    args = parser.parse_args()

    record = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": args.source,
        "table": args.table,
        "grain": args.grain,
        "row_count": args.row_count,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
