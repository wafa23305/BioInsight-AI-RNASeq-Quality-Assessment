"""
==========================================================
BioInsight AI
Feature Extraction Module
==========================================================
"""

import os
import pandas as pd
from parser import FastQCParser


# ----------------------------------------------------------
# Convert PASS / WARN / FAIL into numerical values
# ----------------------------------------------------------

STATUS_MAP = {
    "pass": 2,
    "warn": 1,
    "fail": 0
}


# ----------------------------------------------------------
# Calculate BioInsight QC Score
# ----------------------------------------------------------

MODULE_WEIGHTS = {
    "Per base sequence quality": 20,
    "Per sequence quality scores": 15,
    "Per base sequence content": 10,
    "Per sequence GC content": 15,
    "Per base N content": 10,
    "Sequence Length Distribution": 10,
    "Sequence Duplication Levels": 10,
    "Overrepresented sequences": 5,
    "Adapter Content": 5
}


class FeatureExtractor:

    def __init__(self):
        self.parser = FastQCParser()


    def extract_features(self, filepath):
        result = self.parser.parse(filepath)
        basic = result["basic_statistics"]
        modules = result["modules"]
        features = {}

        # -------------------------
        # Basic Statistics
        # -------------------------

        # Clean sample name (strips both .gz and .fastq)
        features["Sample"] = os.path.splitext(os.path.splitext(basic["Filename"])[0])[0]
        
        # FastQC Version
        features["FastQC Version"] = basic["FastQC Version"]

        features["Total Sequences"] = int(basic["Total Sequences"])
        features["Sequence Length"] = int(str(basic["Sequence length"]).split("-")[0])
        features["GC Content"] = float(basic["%GC"])

        # -------------------------
        # QC Status
        # -------------------------

        qc_score = 0
        max_score = sum(MODULE_WEIGHTS.values())

        pass_count = 0
        warn_count = 0
        fail_count = 0

        for module in MODULE_WEIGHTS:
            # Safe retrieval: Defaults to "fail" if the module is missing in the file
            status = modules.get(module, {"status": "fail"})["status"].lower()

            # Store Status
            features[module] = status.upper()

            # Store Numerical Score
            features[module + " Score"] = STATUS_MAP[status]

            if status == "pass":
                pass_count += 1
                qc_score += MODULE_WEIGHTS[module]
            elif status == "warn":
                warn_count += 1
                qc_score += MODULE_WEIGHTS[module] * 0.5
            else:
                fail_count += 1

        score = round((qc_score / max_score) * 100, 2)

        # Cleaner metrics directly used by the ML model
        features["PASS"] = pass_count
        features["WARN"] = warn_count
        features["FAIL"] = fail_count

        features["BioInsight Score"] = score

        return pd.DataFrame([features])


# ----------------------------------------------------------
# Run Feature Extraction
# ----------------------------------------------------------

def run_feature_extraction(filepath="data/fastqc_data.txt"):
    extractor = FeatureExtractor()
    df = extractor.extract_features(filepath)

    # Display Features
    print(df)

    # Save Features
    df.to_csv("output/features.csv", index=False)

    print("\n✅ Features saved successfully!")
    print("📁 output/features.csv")

    return df


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------

if __name__ == "__main__":
    run_feature_extraction()