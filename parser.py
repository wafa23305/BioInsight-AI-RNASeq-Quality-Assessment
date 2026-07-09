"""
==========================================================
BioInsight AI
FastQC Parser Module
Author : Wafa Thabassum
==========================================================
"""

import os
import glob
import pandas as pd


class FastQCParser:

    def __init__(self):
        self.basic_stats = {}
        self.modules = {}

    def parse(self, filepath):

        self.basic_stats = {}
        self.modules = {}

        current_module = None
        module_data = []

        # Safe UTF-8 reading with errors ignored to avoid unexpected character crashes
        with open(filepath, "r", encoding="utf-8", errors="ignore") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                # Safe FastQC Version extraction for all versions
                if line.startswith("##FastQC"):
                    version = line.replace("##FastQC", "").strip()
                    self.basic_stats["FastQC Version"] = version

                # Start Module
                elif line.startswith(">>") and not line.startswith(">>END_MODULE"):

                    if current_module is not None:
                        self.modules[current_module["name"]] = {
                            "status": current_module["status"],
                            "data": module_data
                        }

                    module_data = []

                    temp = line.replace(">>", "").split("\t")

                    current_module = {
                        "name": temp[0],
                        "status": temp[1] if len(temp) > 1 else "UNKNOWN"
                    }

                # End Module
                elif line.startswith(">>END_MODULE"):

                    if current_module is not None:

                        self.modules[current_module["name"]] = {
                            "status": current_module["status"],
                            "data": module_data
                        }

                        current_module = None
                        module_data = []

                else:

                    if current_module is None:
                        continue

                    if current_module["name"] == "Basic Statistics":

                        if line.startswith("#"):
                            continue

                        values = line.split("\t")

                        if len(values) == 2:
                            self.basic_stats[values[0]] = values[1]

                    else:
                        module_data.append(line)

        return {
            "basic_statistics": self.basic_stats,
            "modules": self.modules
        }


# ==========================================================
# ✅ WRAPPER FUNCTION (THIS FIXES YOUR IMPORT ERROR)
# ==========================================================

def parse_fastqc(filepath):
    """
    Wrapper function for pipeline compatibility
    """
    parser = FastQCParser()
    return parser.parse(filepath)


# ==========================================================
# MULTI-SAMPLE PARSER
# ==========================================================

def parse_multiple_fastqc(folder):

    parser = FastQCParser()
    all_results = {}

    files = glob.glob(os.path.join(folder, "*.txt"))

    for file in files:

        if "fastqc_data" in file.lower():

            result = parser.parse(file)

            sample = result["basic_statistics"].get("Filename", file)

            all_results[sample] = result

    return all_results


# ==========================================================
# TEST RUN
# ==========================================================

if __name__ == "__main__":

    result = parse_fastqc("data/fastqc_data.txt")

    print("\n========== BASIC STATISTICS ==========\n")

    for k, v in result["basic_statistics"].items():
        print(f"{k:35} : {v}")

    print("\n========== QC MODULES ==========\n")

    for module, value in result["modules"].items():
        print(f"{module:40} {value['status']}")