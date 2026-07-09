"""
==============================================================
BioInsight AI v1.0
Main Pipeline
Author : Wafa Thabassum
==============================================================
"""

from fastqc_runner import run_fastqc_pipeline
from feature_extraction import run_feature_extraction
from interpreter import BioInsightInterpreter
from visualization import run_visualization_pipeline
from trimming_decision import run_trimming
from final_report import run_final_report


def main():

    print("=" * 70)
    print("🧬 BioInsight AI v1.0")
    print("AI-Powered FastQC Quality Assessment")
    print("=" * 70)

    # --------------------------------------------------
    # STEP 1 : FASTQC
    # --------------------------------------------------

    print("\n📂 STEP 1 : FASTQC ANALYSIS")

    fastqc_file = run_fastqc_pipeline()

    if fastqc_file is None:
        print("❌ Pipeline Stopped.")
        return

    # --------------------------------------------------
    # STEP 2 : FEATURE EXTRACTION
    # --------------------------------------------------

    print("\n📊 STEP 2 : FEATURE EXTRACTION")

    run_feature_extraction(fastqc_file)

    # --------------------------------------------------
    # STEP 3 : AI INTERPRETATION
    # --------------------------------------------------

    print("\n🤖 STEP 3 : AI INTERPRETATION")

    ai = BioInsightInterpreter()

    ai.generate(fastqc_file)

    # --------------------------------------------------
    # STEP 4 : VISUALIZATION
    # --------------------------------------------------

    print("\n📈 STEP 4 : VISUALIZATION")

    run_visualization_pipeline()

    # --------------------------------------------------
    # STEP 5 : TRIMMING DECISION
    # --------------------------------------------------

    print("\n✂ STEP 5 : TRIMMING DECISION")

    run_trimming()

    # --------------------------------------------------
    # STEP 6 : FINAL REPORT
    # --------------------------------------------------

    print("\n📄 STEP 6 : FINAL REPORT")

    run_final_report()

    print("\n" + "=" * 70)
    print("🎉 BioInsight AI Analysis Completed Successfully")
    print("=" * 70)

    print("\nGenerated Outputs")

    print("📄 BioInsight_Report.pdf")
    print("📊 features.csv")
    print("🖼 Figures/")
    print("📈 Quality Dashboard")
    print("📑 Publication-Ready PDF Report")

    print("\nRecommended Next Steps")

    print("➡ HISAT2 / STAR Alignment")
    print("➡ FeatureCounts Quantification")
    print("➡ DESeq2 / edgeR Differential Expression")
    print("➡ Functional Enrichment Analysis")

    print("\nThank you for using BioInsight AI™")


if __name__ == "__main__":
    main()