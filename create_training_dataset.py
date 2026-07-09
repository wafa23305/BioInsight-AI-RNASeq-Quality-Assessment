"""
==========================================================
BioInsight AI
Create Training Dataset
==========================================================
"""

import os
import pandas as pd

# ----------------------------------------------------------
# Folder containing all fastqc_data.txt files
# ----------------------------------------------------------

INPUT_FOLDER = "ML"

OUTPUT_FILE = os.path.join(INPUT_FOLDER, "training_dataset.csv")

# ----------------------------------------------------------
# FastQC Modules
# ----------------------------------------------------------

MODULES = [

    "Per base sequence quality",
    "Per sequence quality scores",
    "Per base sequence content",
    "Per sequence GC content",
    "Per base N content",
    "Sequence Length Distribution",
    "Sequence Duplication Levels",
    "Overrepresented sequences",
    "Adapter Content"

]

# ----------------------------------------------------------
# Read One FastQC File
# ----------------------------------------------------------

def parse_fastqc(file_path):

    # Sample Name
    sample = os.path.basename(file_path).replace(".fastqc_data.txt", "")

    data = {
        "Sample": sample
    }

    pass_count = 0
    warn_count = 0
    fail_count = 0

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # ------------------------------------------------------
    # Basic Statistics
    # ------------------------------------------------------

    for line in lines:

        line = line.strip()

        if line.startswith("Total Sequences"):
            data["Total Sequences"] = int(line.split("\t")[1])

        elif line.startswith("Sequence length"):
            data["Sequence Length"] = line.split("\t")[1]

        elif line.startswith("%GC"):
            data["GC Content"] = float(line.split("\t")[1])

    # ------------------------------------------------------
    # Module Status
    # ------------------------------------------------------

    for line in lines:

        line = line.strip()

        if line.startswith(">>") and "END_MODULE" not in line:

            parts = line[2:].split("\t")

            if len(parts) < 2:
                continue

            module = parts[0].strip()
            status = parts[1].strip().upper()

            if module in MODULES:

                data[module] = status

                if status == "PASS":
                    pass_count += 1

                elif status == "WARN":
                    warn_count += 1

                elif status == "FAIL":
                    fail_count += 1

    # ------------------------------------------------------
    # Fill Missing Modules (if any)
    # ------------------------------------------------------

    for module in MODULES:

        if module not in data:
            data[module] = "NA"

    # ------------------------------------------------------
    # PASS WARN FAIL
    # ------------------------------------------------------

    data["PASS"] = pass_count
    data["WARN"] = warn_count
    data["FAIL"] = fail_count

    # ------------------------------------------------------
    # BioInsight Score
    # ------------------------------------------------------

    score = ((pass_count * 10) + (warn_count * 5)) / 90 * 100

    data["BioInsight Score"] = round(score, 2)

    return data


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------

dataset = []

for file in os.listdir(INPUT_FOLDER):

    if file.endswith(".txt"):

        print(f"Reading : {file}")

        path = os.path.join(INPUT_FOLDER, file)

        dataset.append(parse_fastqc(path))

# ----------------------------------------------------------
# Create DataFrame
# ----------------------------------------------------------

df = pd.DataFrame(dataset)

# Arrange Columns

columns = [

    "Sample",
    "Total Sequences",
    "Sequence Length",
    "GC Content",

    "Per base sequence quality",
    "Per sequence quality scores",
    "Per base sequence content",
    "Per sequence GC content",
    "Per base N content",
    "Sequence Length Distribution",
    "Sequence Duplication Levels",
    "Overrepresented sequences",
    "Adapter Content",

    "PASS",
    "WARN",
    "FAIL",

    "BioInsight Score"

]

df = df[columns]

# Save CSV

df.to_csv(OUTPUT_FILE, index=False)

print("\n=========================================")
print("Dataset Created Successfully!")
print("=========================================\n")

print(df)

print("\nSaved to:")
print(OUTPUT_FILE)