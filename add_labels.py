import pandas as pd

df = pd.read_csv("ML/training_dataset.csv")

quality = []

for score in df["BioInsight Score"]:

    if score >= 80:
        quality.append("Good")

    elif score >= 65:
        quality.append("Moderate")

    else:
        quality.append("Poor")

df["Quality"] = quality

df.to_csv("ML/training_dataset_labeled.csv", index=False)

print(df[["Sample","BioInsight Score","Quality"]])

print("\nSaved Successfully!")