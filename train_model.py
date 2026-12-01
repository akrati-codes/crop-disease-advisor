"""
Optimized Model Training Script for AI-Powered Crop Disease Advisor.
Uses Feature Extraction with MobileNetV2 + Custom Classification Head,
then constructs and saves the complete end-to-end Keras model (.keras).
"""

import os
import json
import time
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import mobilenet_v2

# 1. Environment and Constants
IMG_SIZE = (224, 224)
BATCH_SIZE = 64
EPOCHS = 20

DATASET_ROOT = r'dataset\processed_subset'
TRAIN_DIR = os.path.join(DATASET_ROOT, 'train')
VAL_DIR = os.path.join(DATASET_ROOT, 'val')
TEST_DIR = os.path.join(DATASET_ROOT, 'test')
MODEL_DIR = r'models'
METRICS_DIR = r'assets\evaluation_metrics'

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(METRICS_DIR, exist_ok=True)

print("TensorFlow Version:", tf.__version__)

# 2. Load Datasets
train_ds = tf.keras.utils.image_dataset_from_directory(
    TRAIN_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
    label_mode='categorical'
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    VAL_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
    label_mode='categorical'
)

test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False,
    label_mode='categorical'
)

class_names = train_ds.class_names
num_classes = len(class_names)
print(f"Found {num_classes} classes: {class_names}")

# Save class mapping
class_mapping = {idx: name for idx, name in enumerate(class_names)}
mapping_path = os.path.join(MODEL_DIR, 'class_indices.json')
with open(mapping_path, 'w') as f:
    json.dump(class_mapping, f, indent=4)
print(f"Class mapping verified and saved to {mapping_path}")

# 3. Pretrained MobileNetV2 Base (Feature Extractor)
base_model = mobilenet_v2.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights='imagenet',
    pooling='avg'
)
base_model.trainable = False

def extract_features_and_labels(dataset, desc="Dataset"):
    print(f"Extracting MobileNetV2 features for {desc}...")
    t0 = time.time()
    features_list = []
    labels_list = []

    for images, labels in dataset:
        preprocessed = mobilenet_v2.preprocess_input(images)
        feats = base_model(preprocessed, training=False)
        features_list.append(feats.numpy())
        labels_list.append(labels.numpy())

    all_features = np.concatenate(features_list, axis=0)
    all_labels = np.concatenate(labels_list, axis=0)
    print(f"Done {desc} in {round(time.time() - t0, 1)}s. Features shape: {all_features.shape}")
    return all_features, all_labels

X_train, y_train = extract_features_and_labels(train_ds, "Train Set")
X_val, y_val = extract_features_and_labels(val_ds, "Val Set")
X_test, y_test = extract_features_and_labels(test_ds, "Test Set")

# 4. Classification Head on Extracted Features
head_input = keras.Input(shape=(1280,), name="feature_input")
x = layers.Dense(256, activation="relu", name="dense_features")(head_input)
x = layers.BatchNormalization()(x)
x = layers.Dropout(0.3)(x)
head_output = layers.Dense(num_classes, activation="softmax", name="classification_output")(x)

head_model = keras.Model(inputs=head_input, outputs=head_output, name="Classification_Head")
head_model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=1e-3),
    loss="categorical_crossentropy",
    metrics=["accuracy", keras.metrics.Precision(name="precision"), keras.metrics.Recall(name="recall")]
)

callbacks = [
    keras.callbacks.EarlyStopping(monitor="val_loss", patience=5, restore_best_weights=True, verbose=1),
    keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=2, min_lr=1e-6, verbose=1)
]

print("\n--- Training Classification Head ---")
history = head_model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=EPOCHS,
    batch_size=32,
    callbacks=callbacks
)

# 5. Build Complete End-to-End Model for Deployment
print("\n--- Assembling Complete End-to-End Model ---")
full_input = keras.Input(shape=(224, 224, 3), name="input_image")
x_prep = mobilenet_v2.preprocess_input(full_input)
features = base_model(x_prep, training=False)
full_output = head_model(features)

end_to_end_model = keras.Model(inputs=full_input, outputs=full_output, name="CropDisease_Advisor_MobileNetV2")
end_to_end_model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy", keras.metrics.Precision(name="precision"), keras.metrics.Recall(name="recall")]
)

model_path = os.path.join(MODEL_DIR, 'crop_disease_model.keras')
end_to_end_model.save(model_path)
print(f"SUCCESS: Complete model saved directly to: {model_path}")

# 6. Evaluate and Save History Graphs
print("\n--- Saving Training & Validation Graphs ---")
acc = history.history['accuracy']
val_acc = history.history['val_accuracy']
loss = history.history['loss']
val_loss = history.history['val_loss']

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(acc, label='Training Accuracy', color='#2E7D32', lw=2.5)
plt.plot(val_acc, label='Validation Accuracy', color='#D84315', lw=2.5, linestyle='--')
plt.title('Training & Validation Accuracy', fontsize=12, fontweight='bold')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend(loc='lower right')
plt.grid(True, linestyle=':', alpha=0.6)

plt.subplot(1, 2, 2)
plt.plot(loss, label='Training Loss', color='#2E7D32', lw=2.5)
plt.plot(val_loss, label='Validation Loss', color='#D84315', lw=2.5, linestyle='--')
plt.title('Training & Validation Loss', fontsize=12, fontweight='bold')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend(loc='upper right')
plt.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
curves_path = os.path.join(METRICS_DIR, 'training_curves.png')
plt.savefig(curves_path, dpi=300)
plt.close()
print(f"Saved training history curves to: {curves_path}")
