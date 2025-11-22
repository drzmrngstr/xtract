#!/usr/bin/env python3

import sys

def extract_overrep_sequences(fastqc_data, output_fasta):
    inside_section = False
    seq_index = 1

    with open(fastqc_data) as f, open(output_fasta, "w") as out:
        for line in f:
            line = line.strip()

            if line.startswith(">>Overrepresented sequences"):
                inside_section = True
                continue

            if inside_section and line.startswith(">>END_MODULE"):
                break

            if inside_section and line.startswith("#"):
                continue

            if inside_section and line:
                parts = line.split("\t")
                if len(parts) < 2:
                    continue

                seq = parts[0]
                

                out.write(f">seq{seq_index}\n{seq}\n")
                seq_index += 1

    print(f"Extracted sequences written to {output_fasta}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 extract_overrep.py fastqc_data.txt output.fasta")
        sys.exit(1)

    extract_overrep_sequences(sys.argv[1], sys.argv[2])
