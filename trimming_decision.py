"""
==========================================================
BioInsight AI
Trimming Decision Module
==========================================================
"""

import os
import pandas as pd
from config import OUTPUT_FOLDER


# ----------------------------------------------------------
# Load Features
# ----------------------------------------------------------

def load_features():

    feature_file = os.path.join(OUTPUT_FOLDER, "features.csv")

    if not os.path.exists(feature_file):

        print("❌ features.csv not found.")
        print("Please run feature_extraction.py first.")
        return None

    return pd.read_csv(feature_file)


# ----------------------------------------------------------
# Trimming Decision
# ----------------------------------------------------------

def trimming_decision(df):

    row = df.iloc[0]

    sample = row["Sample"]
    score = row["BioInsight Score"]

    print("=" * 70)
    print("          BioInsight AI - Trimming Decision")
    print("=" * 70)

    print(f"\nSample : {sample}")
    print(f"BioInsight Score : {score}/100\n")

    reasons = []
    trimming_required = False

    # ------------------------------------------------------
    # Read FastQC Status
    # ------------------------------------------------------

    quality = row["Per base sequence quality"]
    base_content = row["Per base sequence content"]
    gc = row["Per sequence GC content"]
    duplication = row["Sequence Duplication Levels"]
    overrep = row["Overrepresented sequences"]
    adapter = row["Adapter Content"]

    # ------------------------------------------------------
    # Build Reasons
    # ------------------------------------------------------

    if quality == "FAIL":
        trimming_required = True
        reasons.append("Poor base quality was detected.")

    elif quality == "WARN":
        reasons.append("Minor reduction in base quality was observed.")

    if adapter == "FAIL":
        trimming_required = True
        reasons.append("Adapter contamination was detected.")

    elif adapter == "WARN":
        trimming_required = True
        reasons.append("Possible adapter contamination was detected.")

    if duplication == "FAIL":
        reasons.append("High sequence duplication levels were detected.")

    if gc == "FAIL":
        reasons.append("Abnormal GC content distribution was observed.")

    if base_content == "WARN":
        reasons.append("Minor nucleotide composition bias was detected.")

    if overrep == "WARN":
        reasons.append("Some overrepresented sequences were identified.")

    # ------------------------------------------------------
    # Print Reasons
    # ------------------------------------------------------

    print("Reason(s):")

    if len(reasons) == 0:

        print("• No major quality concerns were detected.")

    else:

        for reason in reasons:

            print("•", reason)

    print("\n" + "=" * 70)

    # ------------------------------------------------------
    # Final Recommendation
    # ------------------------------------------------------

    if trimming_required:

        print("🔶 TRIMMING RECOMMENDATION\n")

        print("Recommendation : Trimming is Recommended\n")

        print("Explanation:")

        print("The dataset contains quality issues that may")
        print("reduce downstream analysis accuracy.")
        print("Quality trimming is recommended before alignment.\n")

        print("Recommended Next Step")
        print("➡ Perform Trimming")
        print("➡ Run FastQC Again")
        print("➡ Proceed to Alignment")

    else:

        print("🟢 TRIMMING RECOMMENDATION\n")

        print("Recommendation : Trimming is NOT Required\n")

        print("Explanation:")

        print("Excellent base quality was observed across the reads.")
        print("No adapter contamination was detected.")

        if duplication == "FAIL":

            print("\n• High sequence duplication is generally caused")
            print("  by PCR duplication or highly expressed transcripts.")
            print("  Trimming will not resolve this issue.")

        if gc == "FAIL":

            print("\n• Abnormal GC distribution may indicate")
            print("  biological characteristics or library preparation bias.")
            print("  Trimming does not usually correct GC bias.")

        if base_content == "WARN":

            print("\n• Minor nucleotide composition bias is commonly")
            print("  observed in RNA-seq datasets due to random hexamer priming.")

        if overrep == "WARN":

            print("\n• Overrepresented sequences should be reviewed to")
            print("  determine whether they represent biological sequences")
            print("  or technical artifacts.")

        print("\nOverall Conclusion")

        print("The sequencing data are suitable for downstream analysis.")
        print("Trimming is not expected to provide significant improvement.")

        print("\nRecommended Next Step")
        print("➡ Proceed to Alignment")

    print("=" * 70)


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------

def main():

    df = load_features()

    if df is None:
        return

    trimming_decision(df)


# ----------------------------------------------------------
# Run Trimming Decision
# ----------------------------------------------------------

def run_trimming():

    main()


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------

if __name__ == "__main__":

    run_trimming()