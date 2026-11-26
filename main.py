"""Writes the diagnosis line to the MakeFun output directory.

Fridge Light Attachment Disorder entry.
"""

import os

DIAGNOSIS_LINE = "Diagnosis: you open the fridge every ten minutes hoping the light is a friend. I've run the numbers. It isn't. Prognosis: still hungry."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w") as f:
        f.write(DIAGNOSIS_LINE)


if __name__ == "__main__":
    main()