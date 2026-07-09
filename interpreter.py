"""
==============================================================
BioInsight AI v1.0
Intelligent Quality Assessment Assistant
Part 1 - Executive Summary Generator
==============================================================
"""

import os
import joblib
import numpy as np
import pandas as pd
from datetime import datetime

from feature_extraction import FeatureExtractor


class BioInsightInterpreter:

    def __init__(self):
        print("Step 1")
        self.extractor = FeatureExtractor()

        print("Step 2")
        os.makedirs("output", exist_ok=True)

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        MODEL_PATH = os.path.join(BASE_DIR, "ML", "best_model.pkl")
        ENCODER_PATH = os.path.join(BASE_DIR, "ML", "label_encoder.pkl")

        print("Step 3")
        print(f"Target Model Path: {MODEL_PATH}")
        print(f"Target Encoder Path: {ENCODER_PATH}")

        print("Step 4")
        self.model = joblib.load(MODEL_PATH)

        print("Step 5")
        self.encoder = joblib.load(ENCODER_PATH)

        print("Step 6")
        self.model_name = type(self.model).__name__
        print(f"✅ Loaded AI Model : {self.model_name}")

    # ----------------------------------------------------------
    # AI Prediction Engine
    # ----------------------------------------------------------
    def ai_prediction(self, features):
        X = pd.DataFrame([{
            "Total Sequences": features.loc[0, "Total Sequences"],
            "Sequence Length": features.loc[0, "Sequence Length"],
            "GC Content": features.loc[0, "GC Content"],
            "PASS": features.loc[0, "PASS"],
            "WARN": features.loc[0, "WARN"],
            "FAIL": features.loc[0, "FAIL"]
        }])

        # Predict numeric class label
        prediction = self.model.predict(X)
        
        # Decode numeric prediction to actual quality label
        label = self.encoder.inverse_transform(prediction)[0]

        # Calculate prediction confidence based on class probabilities
        probabilities = self.model.predict_proba(X)[0]
        confidence = round(max(probabilities) * 100, 2)

        return label, confidence

    # ----------------------------------------------------------
    # Generate Report
    # ----------------------------------------------------------
    def generate(self, filepath):
        # Extract all features (redundant parser call removed)
        features = self.extractor.extract_features(filepath)

        sample = features.loc[0, "Sample"]
        fastqc_version = features.loc[0, "FastQC Version"]
        score = float(features.loc[0, "BioInsight Score"])
        passed = int(features.loc[0, "PASS"])
        warned = int(features.loc[0, "WARN"])
        failed = int(features.loc[0, "FAIL"])

        # Fetch quality metrics from the machine learning model
        quality, confidence = self.ai_prediction(features)

        report = []

        # Header Block
        report.append("=" * 70)
        report.append("                 BioInsight AI v1.0")
        report.append("        Intelligent Quality Assessment Assistant")
        report.append("=" * 70)
        report.append("")

        # Report Metadata & Unique Tracking ID
        report_id = "BI-" + datetime.now().strftime("%Y%m%d-%H%M%S")
        report.append(f"Report ID      : {report_id}")
        report.append(f"Generated      : {datetime.now().strftime('%d %B %Y %I:%M %p')}")
        report.append(f"Sample         : {sample}")
        report.append(f"FastQC Version : {fastqc_version}")
        report.append("")

        # FastQC Summary Statistics Section
        report.append("=" * 70)
        report.append("FASTQC SUMMARY STATISTICS")
        report.append("=" * 70)
        report.append(f"Total Reads     : {features.loc[0, 'Total Sequences']:,}")
        report.append(f"Sequence Length : {features.loc[0, 'Sequence Length']} bp")
        report.append(f"GC Content      : {features.loc[0, 'GC Content']} %")
        report.append("")

        # AI Quality Prediction Output
        report.append("=" * 70)
        report.append("AI QUALITY PREDICTION")
        report.append("=" * 70)
        report.append("")
        report.append(f"Predicted Quality     : {quality}")
        report.append(f"Prediction Model      : {self.model_name}")
        report.append(f"Prediction Confidence : {confidence}%")
        report.append(f"BioInsight Score      : {score}/100")
        report.append("")
        report.append(
            "Confidence is derived from the probability assigned by the trained "
            f"{self.model_name} model using sequencing statistics and FastQC quality metrics."
        )
        report.append("")

        # Biological Interpretation
        report.append("=" * 70)
        report.append("BIOLOGICAL INTERPRETATION")
        report.append("=" * 70)

        if failed == 0:
            report.append(
                "No critical quality issues were detected. "
                "The sequencing dataset is suitable for downstream analysis."
            )
        else:
            report.append(
                "The sequencing dataset passed the majority of quality checks. "
                "However, some FastQC modules reported warnings or failures that may influence downstream analysis."
            )

        if features.loc[0, "Per sequence GC content"] == "FAIL":
            report.append("- GC distribution deviates from the expected profile.")

        if features.loc[0, "Sequence Duplication Levels"] == "FAIL":
            report.append("- Elevated sequence duplication may introduce quantification bias.")

        if features.loc[0, "Adapter Content"] == "PASS":
            report.append("- Adapter contamination was not detected.")

        if features.loc[0, "Per base sequence quality"] == "PASS":
            report.append("- Base quality remained consistently high across reads.")
        report.append("")

        # Risk Assessment Section (Dynamic Logic)
        report.append("=" * 70)
        report.append("RISK ASSESSMENT")
        report.append("=" * 70)
        report.append(f"PASS Modules            {passed}")
        report.append(f"WARN Modules            {warned}")
        report.append(f"FAIL Modules            {failed}")
        
        # Safe Mapping Dict for dynamic risks
        risk_map = {"PASS": "Low", "WARN": "Medium", "FAIL": "High"}
        
        gc_status = features.loc[0, "Per sequence GC content"]
        dup_status = features.loc[0, "Sequence Duplication Levels"]
        adapter_status = features.loc[0, "Adapter Content"]

        report.append(f"GC Bias                 {risk_map.get(gc_status, 'Unknown')}")
        report.append(f"Sequence Duplication    {risk_map.get(dup_status, 'Unknown')}")
        report.append(f"Adapter Contamination   {risk_map.get(adapter_status, 'Unknown')}")
        
        # Calculate dynamic overall risk
        if failed == 0:
            overall_risk = "Low"
        elif failed <= 2:
            overall_risk = "Moderate"
        else:
            overall_risk = "High"
            
        report.append(f"Overall Risk            {overall_risk}")
        report.append("")

        # Recommendations Section (Dynamic Workflow-aware Rules)
        report.append("=" * 70)
        report.append("RECOMMENDATIONS")
        report.append("=" * 70)
        
        if failed == 0:
            report.append("✓ Proceed directly to HISAT2 or STAR alignment.")
        elif failed <= 2:
            report.append("✓ Proceed with alignment after reviewing failed FastQC modules.")
        else:
            report.append("✓ Perform trimming and quality correction before alignment.")
            
        report.append("✓ Monitor duplicate reads during downstream analysis.")
        report.append("✓ Perform MultiQC for project-wide quality assessment.")
        report.append("✓ Continue with downstream analyses including alignment, read quantification and differential expression analysis.")
        report.append("")

        # AI Compliance Disclaimer Block
        report.append("=" * 70)
        report.append(
            f"This report was generated using BioInsight AI v1.0. "
            f"AI predictions should be interpreted alongside the original FastQC report and expert review."
        )

        # Save and Output Operations
        report_text = "\n".join(report)
        print(report_text)

        report_path = os.path.join("output", "BioInsight_Report.txt")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_text)

        print(f"\n✅ Report saved to {report_path}")


if __name__ == "__main__":
    ai = BioInsightInterpreter()
    ai.generate("data/fastqc_data.txt")