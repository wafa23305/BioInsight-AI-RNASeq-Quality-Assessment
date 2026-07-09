# ============================================================
# BioInsight AI v1.0
# FastQC Runner
# ============================================================

import os
import shutil
import zipfile
import subprocess
import tkinter as tk
from tkinter import filedialog

from config import *

# ============================================================
# Welcome Screen
# ============================================================

def welcome():

    print("=" * 70)
    print("🧬                 BioInsight AI v1.0")
    print("         Intelligent Quality Assessment Assistant")
    print("=" * 70)
    print()


# ============================================================
# Select Input File
# ============================================================

def choose_file():

    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(

        title="Select FASTQ or FastQC File",

        filetypes=[

            ("FASTQ Files", "*.fastq *.fastq.gz *.fq *.fq.gz"),

            ("FastQC Data", "fastqc_data.txt"),

            ("All Files", "*.*")

        ]

    )

    if not file_path:

        print("❌ No file selected.")

        return None

    print("📂 Selected File")
    print("-" * 60)
    print(file_path)
    print()

    return file_path


# ============================================================
# Detect Input Type
# ============================================================

def detect_input(file_path):

    filename = os.path.basename(file_path).lower()

    if filename.endswith(".fastq"):

        return "FASTQ"

    elif filename.endswith(".fastq.gz"):

        return "FASTQ_GZ"

    elif filename.endswith(".fq"):

        return "FQ"

    elif filename.endswith(".fq.gz"):

        return "FQ_GZ"

    elif filename == "fastqc_data.txt":

        return "FASTQC_DATA"

    else:

        return "UNKNOWN"
# ============================================================
# Check FastQC Installation
# ============================================================

def check_fastqc():

    print("🔍 Checking FastQC installation...")

    if os.path.exists(FASTQC_BAT):

        print("✅ FastQC Found")
        print()

        return True

    print("❌ FastQC not found.")
    print("Please check the path in config.py")
    print()

    return False


# ============================================================
# Run FastQC
# ============================================================

def run_fastqc(input_file):

    print("=" * 60)
    print("⚙ Running FastQC")
    print("=" * 60)
    print()

    try:

        # Run FastQC from its own folder
        result = subprocess.run(

    [FASTQC_BAT, input_file],

    cwd=FASTQC_DIR,

    shell=True

)

    except Exception as e:

        print("❌ Error while running FastQC")
        print(e)

        return None

    print("✅ FastQC Completed Successfully")
    print()

    # -------------------------------------------------------
    # Locate generated ZIP and HTML
    # -------------------------------------------------------

    input_folder = os.path.dirname(input_file)

    sample = os.path.basename(input_file)

    sample = sample.replace(".fastq.gz","")
    sample = sample.replace(".fastq","")
    sample = sample.replace(".fq.gz","")
    sample = sample.replace(".fq","")

    zip_file = os.path.join(input_folder, sample + "_fastqc.zip")

    html_file = os.path.join(input_folder, sample + "_fastqc.html")

    if not os.path.exists(zip_file):

        print("❌ FastQC ZIP file not found.")
        return None

    print("✅ FastQC ZIP Found")
    print(zip_file)
    print()

    # -------------------------------------------------------
    # Copy Results into BioInsight Output Folder
    # -------------------------------------------------------

    shutil.copy(

        zip_file,

        FASTQC_OUTPUT_FOLDER

    )

    if os.path.exists(html_file):

        shutil.copy(

            html_file,

            FASTQC_OUTPUT_FOLDER

        )

    print("✅ FastQC Results Copied")
    print()

    return os.path.join(

        FASTQC_OUTPUT_FOLDER,

        os.path.basename(zip_file)

    )
# ============================================================
# Extract FastQC Results
# ============================================================

def extract_fastqc(zip_file):

    print("=" * 60)
    print("📦 Extracting FastQC Results")
    print("=" * 60)
    print()

    if zip_file is None:

        print("❌ No FastQC ZIP file available.")
        return None

    if not os.path.exists(zip_file):

        print("❌ ZIP file not found.")
        return None

    # -------------------------------------------------------
    # Create Extraction Folder
    # -------------------------------------------------------

    extract_folder = zip_file.replace(".zip", "")

    with zipfile.ZipFile(zip_file, "r") as zip_ref:

        zip_ref.extractall(extract_folder)

    print("✅ ZIP Extracted Successfully")
    print()

    # -------------------------------------------------------
    # Locate fastqc_data.txt
    # -------------------------------------------------------

    inner_folder = os.path.join(

    extract_folder,

    os.path.basename(extract_folder)

)

    fastqc_data = os.path.join(

        inner_folder,

        "fastqc_data.txt"

)

    if not os.path.exists(fastqc_data):

        print("❌ fastqc_data.txt not found.")
        return None

    print("✅ fastqc_data.txt Found")
    print(fastqc_data)
    print()

    # -------------------------------------------------------
    # Copy to BioInsight data folder
    # -------------------------------------------------------

    destination = os.path.join(

        DATA_FOLDER,

        "fastqc_data.txt"

    )

    shutil.copy(

        fastqc_data,

        destination

    )

    print("✅ File Copied Successfully")
    print(destination)
    print()

    return destination
# ============================================================
# Main
# ============================================================

def main():

    welcome()

    file_path = choose_file()

    if file_path is None:

        return None

    input_type = detect_input(file_path)

    print("Detected Input :", input_type)
    print()

    # -------------------------------------------------------
    # If user selected FASTQ
    # -------------------------------------------------------

    if input_type != "FASTQC_DATA":

        if not check_fastqc():

            return None

        zip_file = run_fastqc(file_path)

        if zip_file is None:

            return None

        extracted_file = extract_fastqc(zip_file)

        if extracted_file is None:

            return None

        print("=" * 60)
        print("🎉 FastQC Pipeline Completed Successfully")
        print("=" * 60)
        print()

        print("Ready for Parser Module")
        print(extracted_file)
        print()

        return extracted_file

    # -------------------------------------------------------
    # If user selected fastqc_data.txt
    # -------------------------------------------------------

    else:

        print("✔ FastQC Report Selected")
        print()

        destination = os.path.join(

            DATA_FOLDER,

            "fastqc_data.txt"

        )

        shutil.copy(

            file_path,

            destination

        )

        print("📁 File Copied Successfully")
        print(destination)
        print()

        return destination
# ============================================================
# Run FastQC Pipeline
# ============================================================

def run_fastqc_pipeline():

    return main()


# ============================================================
# Start Program
# ============================================================

if __name__ == "__main__":

    fastqc_data = run_fastqc_pipeline()

    if fastqc_data is not None:

        print("\n✅ FastQC Pipeline Finished Successfully!")