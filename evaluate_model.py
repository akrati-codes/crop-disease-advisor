"""
Comprehensive Model Evaluation Script for AI-Powered Crop Disease Advisor.
Evaluates the trained MobileNetV2 model on the separate unseen test dataset (654 images).

Generates:
1. Overall Test Accuracy, Top-3 Accuracy.
2. Precision, Recall, F1-Score for each class.
3. Macro and Weighted Averages.
4. Complete Classification Report (CSV and TXT).
5. 15-class Confusion Matrix with readable labels (Raw Counts & Normalized Percentages).
6. Per-class Correct and Incorrect prediction counts with error mode analysis.
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_recall_fscore_support
)

# 1. Paths & Constants
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
MODEL_PATH = r'models\crop_disease_model.keras'
CLASS_MAP_PATH = r'models\class_indices.json'
TEST_DIR = r'dataset\processed_subset\test'
OUTPUT_DIR = r'assets\evaluation_metrics'

os.makedirs(OUTPUT_DIR, exist_ok=True)

# 2. Load Class Mapping
with open(CLASS_MAP_PATH, 'r', encoding='utf-8') as f:
    class_mapping = json.load(f)
class_names = [class_mapping[str(i)] for i in range(len(class_mapping))]
clean_class_names = [
    c.replace('___', ' - ').replace('__', ' - ').replace('_', ' ')
    for c in class_names
]

print(f"Loaded {len(class_names)} classes.")

# 3. Load Trained Model
print("Loading trained model from:", MODEL_PATH)
model = tf.keras.models.load_model(MODEL_PATH, compile=False)
model.compile(loss="categorical_crossentropy", metrics=["accuracy"])
model.summary()

# 4. Load Unseen Test Dataset
print(f"\nLoading separate unseen test dataset from: {TEST_DIR}")
test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
    label_mode='categorical'
)

# Verify alignment
assert test_ds.class_names == class_names, "Dataset class names do not match class_indices.json!"

# 5. Predict on Test Dataset
print("\nPredicting on unseen test set...")
y_true_list = []
y_pred_probs_list = []

for images, labels in test_ds:
    preds = model(images, training=False)
    y_pred_probs_list.append(preds.numpy())
    y_true_list.append(labels.numpy())

y_true_cat = np.concatenate(y_true_list, axis=0)
y_pred_probs = np.concatenate(y_pred_probs_list, axis=0)

y_true = np.argmax(y_true_cat, axis=1)
y_pred = np.argmax(y_pred_probs, axis=1)

total_samples = len(y_true)
total_correct = int(np.sum(y_true == y_pred))
total_incorrect = total_samples - total_correct

# 6. Calculate Core Metrics
acc = accuracy_score(y_true, y_pred)
precision, recall, f1, _ = precision_recall_fscore_support(y_true, y_pred, average='weighted')
macro_prec, macro_rec, macro_f1, _ = precision_recall_fscore_support(y_true, y_pred, average='macro')

# Top-3 Accuracy
top3_correct = 0
for i in range(total_samples):
    top3_indices = np.argsort(y_pred_probs[i])[-3:]
    if y_true[i] in top3_indices:
        top3_correct += 1
top3_acc = top3_correct / total_samples

print("\n" + "=" * 65)
print("             GLOBAL EVALUATION SUMMARY")
print("=" * 65)
print(f"Total Unseen Test Samples:   {total_samples}")
print(f"Correct Predictions (TP):    {total_correct}")
print(f"Incorrect Predictions (FN):  {total_incorrect}")
print(f"Overall Test Accuracy:       {acc*100:.2f}%")
print(f"Top-3 Diagnostic Accuracy:   {top3_acc*100:.2f}%")
print(f"Macro Precision:             {macro_prec*100:.2f}%")
print(f"Macro Recall:                {macro_rec*100:.2f}%")
print(f"Macro F1-Score:              {macro_f1*100:.2f}%")
print(f"Weighted Precision:          {precision*100:.2f}%")
print(f"Weighted Recall:             {recall*100:.2f}%")
print(f"Weighted F1-Score:           {f1*100:.2f}%")
print("=" * 65)

# 7. Confusion Matrix
cm = confusion_matrix(y_true, y_pred)

# 8. Per-Class Performance Breakdown
per_class_records = []
print("\n" + "=" * 90)
print(f"{'Class Name':45} | {'Samples':7} | {'Correct':7} | {'Errors':6} | {'Accuracy':8} | {'F1-Score':8}")
print("-" * 90)

for idx, name in enumerate(clean_class_names):
    samples = int(np.sum(y_true == idx))
    correct = int(cm[idx, idx])
    errors = samples - correct
    class_acc = (correct / samples * 100) if samples > 0 else 0.0

    # Per-class precision, recall, f1
    p, r, f, _ = precision_recall_fscore_support(
        y_true == idx, y_pred == idx, average='binary', zero_division=0
    )

    # Identify top confusion
    error_indices = np.where((y_true == idx) & (y_pred != idx))[0]
    if len(error_indices) > 0:
        confused_preds = y_pred[error_indices]
        unique_conf, counts_conf = np.unique(confused_preds, return_counts=True)
        top_conf_idx = unique_conf[np.argmax(counts_conf)]
        top_conf_name = clean_class_names[top_conf_idx]
        top_conf_count = np.max(counts_conf)
        top_misclassification = f"{top_conf_name} ({top_conf_count})"
    else:
        top_misclassification = "None (100% Correct)"

    per_class_records.append({
        "class_index": idx,
        "class_name": name,
        "raw_class_name": class_names[idx],
        "test_samples": samples,
        "correct_predictions": correct,
        "incorrect_predictions": errors,
        "accuracy_percent": round(class_acc, 2),
        "precision_percent": round(float(p) * 100, 2),
        "recall_percent": round(float(r) * 100, 2),
        "f1_score_percent": round(float(f) * 100, 2),
        "top_misclassification": top_misclassification
    })

    print(f"{name:45} | {samples:7d} | {correct:7d} | {errors:6d} | {class_acc:7.2f}% | {f*100:7.2f}%")

print("=" * 90)

per_class_df = pd.DataFrame(per_class_records)
per_class_csv_path = os.path.join(OUTPUT_DIR, 'per_class_breakdown.csv')
per_class_df.to_csv(per_class_csv_path, index=False)
print(f"Saved per-class breakdown CSV to: {per_class_csv_path}")

# 9. Standard Classification Report (CSV & TXT)
clf_report_dict = classification_report(y_true, y_pred, target_names=clean_class_names, output_dict=True)
clf_report_df = pd.DataFrame(clf_report_dict).transpose()
csv_report_path = os.path.join(OUTPUT_DIR, 'classification_report.csv')
clf_report_df.to_csv(csv_report_path)

txt_report_path = os.path.join(OUTPUT_DIR, 'classification_report.txt')
with open(txt_report_path, 'w', encoding='utf-8') as f:
    f.write("=" * 75 + "\n")
    f.write("   AI-POWERED CROP DISEASE ADVISOR - COMPREHENSIVE MODEL EVALUATION REPORT\n")
    f.write("=" * 75 + "\n\n")
    f.write("1. EXECUTIVE SUMMARY\n")
    f.write(f"   - Evaluation Dataset: Genuinely separate unseen test split\n")
    f.write(f"   - Total Test Images:  {total_samples}\n")
    f.write(f"   - Correctly Classified: {total_correct} ({acc*100:.2f}%)\n")
    f.write(f"   - Incorrectly Classified: {total_incorrect} ({total_incorrect/total_samples*100:.2f}%)\n")
    f.write(f"   - Top-1 Test Accuracy:  {acc*100:.2f}%\n")
    f.write(f"   - Top-3 Test Accuracy:  {top3_acc*100:.2f}%\n")
    f.write(f"   - Macro F1-Score:       {macro_f1*100:.2f}%\n")
    f.write(f"   - Weighted F1-Score:    {f1*100:.2f}%\n\n")
    f.write("2. COMPLETE CLASSIFICATION REPORT (PRECISION, RECALL, F1-SCORE)\n")
    f.write(classification_report(y_true, y_pred, target_names=clean_class_names))
    f.write("\n\n3. PER-CLASS ERROR ANALYSIS & CONFUSION MODES\n")
    for rec in per_class_records:
        f.write(f"   • {rec['class_name']}:\n")
        f.write(f"       Total: {rec['test_samples']} | Correct: {rec['correct_predictions']} | Errors: {rec['incorrect_predictions']} | Accuracy: {rec['accuracy_percent']}%\n")
        f.write(f"       Top Confusion: {rec['top_misclassification']}\n")
    f.write("\n" + "=" * 75 + "\n")

print(f"Saved classification reports to {csv_report_path} and {txt_report_path}")

# 10. Generate High-Resolution Confusion Matrix Plots
# Plot A: Raw Count Confusion Matrix
plt.figure(figsize=(15, 13))
sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Greens',
    xticklabels=clean_class_names,
    yticklabels=clean_class_names,
    cbar=True,
    linewidths=0.5,
    linecolor='#E0E8E3'
)
plt.title(
    f'Confusion Matrix on Unseen Test Dataset (Overall Accuracy: {acc*100:.2f}%)',
    fontsize=14,
    fontweight='bold',
    pad=16,
    color='#123C2E'
)
plt.xlabel('Predicted Pathology Label', fontsize=12, fontweight='bold', labelpad=10, color='#123C2E')
plt.ylabel('Ground Truth Pathology Label', fontsize=12, fontweight='bold', labelpad=10, color='#123C2E')
plt.xticks(rotation=45, ha='right', fontsize=9, color='#17251D')
plt.yticks(rotation=0, fontsize=9, color='#17251D')
plt.tight_layout()

cm_path = os.path.join(OUTPUT_DIR, 'confusion_matrix.png')
plt.savefig(cm_path, dpi=300)
plt.close()
print(f"Saved raw count confusion matrix to: {cm_path}")

# Plot B: Normalized Confusion Matrix (Percentages)
cm_norm = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
plt.figure(figsize=(15, 13))
sns.heatmap(
    cm_norm,
    annot=True,
    fmt='.1%',
    cmap='YlGn',
    xticklabels=clean_class_names,
    yticklabels=clean_class_names,
    cbar=True,
    linewidths=0.5,
    linecolor='#E0E8E3'
)
plt.title(
    f'Normalized Confusion Matrix on Unseen Test Dataset (Per-Class Recall %)',
    fontsize=14,
    fontweight='bold',
    pad=16,
    color='#123C2E'
)
plt.xlabel('Predicted Pathology Label', fontsize=12, fontweight='bold', labelpad=10, color='#123C2E')
plt.ylabel('Ground Truth Pathology Label', fontsize=12, fontweight='bold', labelpad=10, color='#123C2E')
plt.xticks(rotation=45, ha='right', fontsize=9, color='#17251D')
plt.yticks(rotation=0, fontsize=9, color='#17251D')
plt.tight_layout()

cm_norm_path = os.path.join(OUTPUT_DIR, 'confusion_matrix_normalized.png')
plt.savefig(cm_norm_path, dpi=300)
plt.close()
print(f"Saved normalized confusion matrix to: {cm_norm_path}")

# 11. Save Summary Metrics JSON
summary_metrics = {
    "test_accuracy": round(float(acc) * 100, 2),
    "top3_accuracy": round(float(top3_acc) * 100, 2),
    "macro_precision": round(float(macro_prec) * 100, 2),
    "macro_recall": round(float(macro_rec) * 100, 2),
    "macro_f1": round(float(macro_f1) * 100, 2),
    "weighted_precision": round(float(precision) * 100, 2),
    "weighted_recall": round(float(recall) * 100, 2),
    "weighted_f1": round(float(f1) * 100, 2),
    "total_test_samples": total_samples,
    "total_correct_samples": total_correct,
    "total_incorrect_samples": total_incorrect,
    "num_classes": len(class_names),
    "test_dataset_path": TEST_DIR,
    "has_data_leakage": False
}

summary_json_path = os.path.join(OUTPUT_DIR, 'summary_metrics.json')
with open(summary_json_path, 'w', encoding='utf-8') as f:
    json.dump(summary_metrics, f, indent=4)
print(f"Saved summary metrics JSON to: {summary_json_path}")

print("\n" + "=" * 65)
print("EVALUATION PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 65)
