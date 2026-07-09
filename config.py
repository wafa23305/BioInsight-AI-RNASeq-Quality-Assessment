# =====================================================
# BioInsight AI Configuration File
# =====================================================

import os

# -----------------------------------------------------
# Project Root Directory
# -----------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# -----------------------------------------------------
# FastQC Installation
# -----------------------------------------------------
FASTQC_DIR = r"C:\Users\ELCOT\Downloads\fastqc_v0.12.1\FastQC"
FASTQC_BAT = os.path.join(FASTQC_DIR, "run_fastqc.bat")

# -----------------------------------------------------
# Project Folders
# -----------------------------------------------------
DATA_FOLDER = os.path.join(PROJECT_ROOT, "data")
OUTPUT_FOLDER = os.path.join(PROJECT_ROOT, "output")

FASTQC_OUTPUT_FOLDER = os.path.join(OUTPUT_FOLDER, "FastQC")
REPORT_FOLDER = os.path.join(OUTPUT_FOLDER, "Reports")

# -----------------------------------------------------
# INPUT / OUTPUT FILES (IMPORTANT FIX)
# -----------------------------------------------------

FASTQC_INPUT_FILE = os.path.join(DATA_FOLDER, "sample.fastq")

FASTQC_OUTPUT_PATH = os.path.join(DATA_FOLDER, "fastqc_data.txt")

# -----------------------------------------------------
# Automatically Create Required Folders
# -----------------------------------------------------
os.makedirs(DATA_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(FASTQC_OUTPUT_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)