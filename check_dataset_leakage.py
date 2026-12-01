import os
import hashlib
from collections import defaultdict

splits = ['train', 'val', 'test']
base = 'dataset/processed_subset'

hashes = defaultdict(list)
split_counts = {s: defaultdict(int) for s in splits}

for s in splits:
    split_dir = os.path.join(base, s)
    if not os.path.exists(split_dir):
        print(f"Missing {split_dir}")
        continue
    for cls in os.listdir(split_dir):
        cls_dir = os.path.join(split_dir, cls)
        if not os.path.isdir(cls_dir):
            continue
        files = os.listdir(cls_dir)
        split_counts[s][cls] = len(files)
        for f in files:
            p = os.path.join(cls_dir, f)
            with open(p, 'rb') as fp:
                h = hashlib.md5(fp.read()).hexdigest()
            hashes[h].append((s, cls, f))

print("=== DATASET SPLIT COUNTS ===")
classes = sorted(list(split_counts['train'].keys()))
print(f"Total Classes: {len(classes)}")
header = f"{'Class Name':45} | {'Train':6} | {'Val':5} | {'Test':5} | {'Total':6}"
print(header)
print("-" * len(header))
total_train = total_val = total_test = 0
for c in classes:
    tr = split_counts['train'].get(c, 0)
    va = split_counts['val'].get(c, 0)
    te = split_counts['test'].get(c, 0)
    total_train += tr
    total_val += va
    total_test += te
    print(f"{c:45} | {tr:6d} | {va:5d} | {te:5d} | {tr+va+te:6d}")

print("-" * len(header))
print(f"{'TOTAL':45} | {total_train:6d} | {total_val:5d} | {total_test:5d} | {total_train+total_val+total_test:6d}")

# Check for cross-split duplicates
leakage_train_test = []
leakage_val_test = []
leakage_train_val = []

for h, occurrences in hashes.items():
    sp_set = set(x[0] for x in occurrences)
    if 'train' in sp_set and 'test' in sp_set:
        leakage_train_test.append(occurrences)
    if 'val' in sp_set and 'test' in sp_set:
        leakage_val_test.append(occurrences)
    if 'train' in sp_set and 'val' in sp_set:
        leakage_train_val.append(occurrences)

print("\n=== DATA LEAKAGE & DUPLICATE ANALYSIS ===")
total_files = total_train + total_val + total_test
print(f"Total image files across splits: {total_files}")
print(f"Unique image content hashes:     {len(hashes)}")
print(f"Duplicates between Train and Test: {len(leakage_train_test)}")
print(f"Duplicates between Val and Test:   {len(leakage_val_test)}")
print(f"Duplicates between Train and Val:  {len(leakage_train_val)}")

if len(leakage_train_test) == 0 and len(leakage_val_test) == 0:
    print(">>> VERIFIED: Test dataset is strictly independent with ZERO leakage from Train or Val!")
else:
    print(">>> WARNING: Data leakage detected!")
