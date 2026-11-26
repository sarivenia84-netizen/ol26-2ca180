#!/usr/bin/env python3
"""Fridge Light Attachment Disorder - MakeFun entry."""

import os

# Diagnosis/prognosis line
DIAGNOSIS_LINE = "Diagnosis: you open the fridge every ten minutes hoping the light is a friend. I've run the numbers. It isn't. Prognosis: still hungry."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(DIAGNOSIS_LINE)


if __name__ == "__main__":
    main()