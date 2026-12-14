"""Validate a COCO bounding-box file before training."""
import argparse
import json
from pathlib import Path
from annotation_qc import parse, validate

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", type=Path)
    args = p.parse_args()
    report = validate(parse(args.input.read_text(encoding="utf-8"), "coco"))
    print(json.dumps(report, indent=2))
    return int(any(f["issue"] in ("invalid box", "duplicate box") for f in report["findings"]))

if __name__ == "__main__":
    raise SystemExit(main())
