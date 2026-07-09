"""
==========================================================
BioInsight AI
Machine Learning Model Training
Author : Wafa Thabassum
==========================================================
"""

import pandas as pd
import matplotlib.pyplot as plt
import joblib
import numpy as np

from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)

from sklearn.preprocessing import LabelEncoder

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

# ---------------------------------------------------------
# Load Dataset
# ---------------------------------------------------------

print("="*60)
print("BIOINSIGHT AI - MACHINE LEARNING TRAINING")
print("="*60)

df = pd.read_csv("ML/training_dataset_labeled.csv")

print("\nDataset Loaded Successfully\n")
print(df.head())

print("\nDataset Shape :", df.shape)
print("Total Samples :", len(df))
print("Total Features :", len(df.columns)-2)

# ---------------------------------------------------------
# Encode Target Labels
# ---------------------------------------------------------

encoder = LabelEncoder()
df["Quality"] = encoder.fit_transform(df["Quality"])

joblib.dump(
    encoder,
    "ML/label_encoder.pkl"
)

print("\nLabel Mapping")
for label in encoder.classes_:
    print(
        f"{label} --> {encoder.transform([label])[0]}"
    )

# ---------------------------------------------------------
# Feature Selection
# ---------------------------------------------------------

X = df[[
    "Total Sequences",
    "Sequence Length",
    "GC Content",
    "PASS",
    "WARN",
    "FAIL"
]]

y = df["Quality"]

print("\nSelected Features")
for feature in X.columns:
    print("•", feature)

# ---------------------------------------------------------
# Train-Test Split
# ---------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ---------------------------------------------------------
# Models
# ---------------------------------------------------------

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=42
    ),
    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),
    "K-Nearest Neighbors": KNeighborsClassifier(
        n_neighbors=3
    ),
    "Support Vector Machine": SVC(
        kernel="rbf",
        probability=True,
        random_state=42
    )
}

# ---------------------------------------------------------
# Model Training Setup (STEP 1 Modified)
# ---------------------------------------------------------

print("\n")
print("="*70)
print("MODEL TRAINING & PERFORMANCE EVALUATION")
print("="*70)

results = []

best_model = None
best_name = ""
best_accuracy = 0
best_precision = 0
best_recall = 0
best_f1 = 0
best_cv_score = 0
best_prediction = None

# ---------------------------------------------------------
# Train Every Model (STEP 2, 3, 4 Modified)
# ---------------------------------------------------------

for name, model in models.items():

    print("\n")
    print("="*60)
    print(name)
    print("="*60)

    # Train Model
    model.fit(X_train, y_train)

    # Prediction
    prediction = model.predict(X_test)

    # Evaluation Metrics
    accuracy = accuracy_score(y_test, prediction)
    
    precision = precision_score(
        y_test,
        prediction,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_test,
        prediction,
        average="weighted",
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        prediction,
        average="weighted",
        zero_division=0
    )

    # Cross Validation
    cv_scores = cross_val_score(
        model,
        X,
        y,
        cv=5,
        scoring="accuracy"
    )
    cv_score = np.mean(cv_scores)

    # Print Results
    print(f"Accuracy              : {accuracy:.3f}")
    print(f"Precision             : {precision:.3f}")
    print(f"Recall                : {recall:.3f}")
    print(f"F1 Score              : {f1:.3f}")
    print(f"Cross Validation Mean : {cv_score:.3f}")

    print("\nClassification Report\n")
    print(
        classification_report(
            y_test,
            prediction,
            target_names=encoder.classes_,
            zero_division=0
        )
    )

    # Save Results array (STEP 4 Modified)
    results.append([
        name,
        round(accuracy, 3),
        round(precision, 3),
        round(recall, 3),
        round(f1, 3),
        round(cv_score, 3)
    ])

    # Select Best Model with CV tie-breaker (STEP 3 Modified)
    if (
        accuracy > best_accuracy
        or (accuracy == best_accuracy and cv_score > best_cv_score)
    ):
        best_accuracy = accuracy
        best_precision = precision
        best_recall = recall
        best_f1 = f1
        best_cv_score = cv_score

        best_model = model
        best_name = name
        best_prediction = prediction

print("\n")
print("="*70)
print("MODEL COMPARISON SUMMARY")
print("="*70)

# Create DataFrame with all evaluation columns (STEP 5 Modified)
results_df = pd.DataFrame(
    results,
    columns=[
        "Model",
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "Cross Validation"
    ]
)

print(results_df)

results_df.to_csv(
    "ML/model_results.csv",
    index=False
)

# ---------------------------------------------------------
# Save Best Model
# ---------------------------------------------------------

joblib.dump(
    best_model,
    "ML/best_model.pkl"
)

print("\nBest model saved successfully.")

# ---------------------------------------------------------
# Save Detailed Classification Report
# ---------------------------------------------------------

best_report = classification_report(
    y_test,
    best_prediction,
    target_names=encoder.classes_,
    output_dict=True,
    zero_division=0
)

report_df = pd.DataFrame(best_report).transpose()
report_df.to_csv("ML/best_model_report.csv")
print("Classification report saved.")

# ---------------------------------------------------------
# Confusion Matrix
# ---------------------------------------------------------

cm = confusion_matrix(y_test, best_prediction)
cm_df = pd.DataFrame(
    cm,
    index=encoder.classes_,
    columns=encoder.classes_
)
cm_df.to_csv("ML/confusion_matrix_values.csv")

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=encoder.classes_
)

fig, ax = plt.subplots(figsize=(6, 6))
disp.plot(cmap="Blues", ax=ax, colorbar=False)
plt.title(f"Confusion Matrix\n({best_name})", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("ML/confusion_matrix.png", dpi=300)
plt.close()
print("Confusion Matrix generated.")

# ---------------------------------------------------------
# Accuracy Comparison Plot
# ---------------------------------------------------------

plt.figure(figsize=(8, 5))
bars = plt.bar(
    results_df["Model"],
    results_df["Accuracy"]
)
plt.ylabel("Accuracy")
plt.xlabel("Machine Learning Model")
plt.title("Machine Learning Model Comparison")
plt.ylim(0, 1)

for bar in bars:
    y_val = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        y_val + 0.02,
        f"{y_val:.2f}",
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("ML/model_accuracy.png", dpi=300)
plt.close()
print("Accuracy comparison plot saved.")

# ---------------------------------------------------------
# Feature Importance (Triggers if Random Forest is selected)
# ---------------------------------------------------------

if best_name == "Random Forest":
    importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": best_model.feature_importances_
    })
    importance = importance.sort_values(by="Importance", ascending=False)
    importance.to_csv("ML/feature_importance.csv", index=False)

    plt.figure(figsize=(7, 5))
    bars = plt.bar(
        importance["Feature"],
        importance["Importance"]
    )
    plt.xticks(rotation=25)
    plt.ylabel("Importance")
    plt.title("Random Forest Feature Importance")

    for bar in bars:
        y_val = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            y_val + 0.01,
            f"{y_val:.2f}",
            ha="center",
            fontsize=9
        )

    plt.tight_layout()
    plt.savefig("ML/feature_importance.png", dpi=300)
    plt.close()
    print("Feature importance generated.")

# ---------------------------------------------------------
# Save Prediction Example
# ---------------------------------------------------------

prediction_results = X_test.copy()
prediction_results["Actual"] = encoder.inverse_transform(y_test)
prediction_results["Predicted"] = encoder.inverse_transform(best_prediction)
prediction_results.to_csv("ML/prediction_examples.csv", index=False)
print("Prediction examples saved.")

# ---------------------------------------------------------
# Final Output (STEP 6 & 7 Modified)
# ---------------------------------------------------------

print("\n")
print("="*70)
print("BIOINSIGHT AI TRAINING COMPLETED SUCCESSFULLY")
print("="*70)

print()
print("Best Model           :", best_name)
print("Accuracy            :", round(best_accuracy, 3))
print("Precision           :", round(best_precision, 3))
print("Recall              :", round(best_recall, 3))
print("F1 Score            :", round(best_f1, 3))
print("Cross Validation    :", round(best_cv_score, 3))

print("\nGenerated Files")
print("-"*40)

files = [
    "best_model.pkl",
    "label_encoder.pkl",
    "model_results.csv",
    "best_model_report.csv",
    "prediction_examples.csv",
    "confusion_matrix.png",
    "confusion_matrix_values.csv",
    "model_accuracy.png"
]

if best_name == "Random Forest":
    files.extend([
        "feature_importance.csv",
        "feature_importance.png"
    ])

for file in files:
    print("✔", file)

print("\nMachine Learning Pipeline Completed Successfully!")
print("="*70)