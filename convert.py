import os
import shutil
import random
from pathlib import Path

# --- CONFIGURATION ---
# 1. Set the path to your current "data" folder
SOURCE_DATA_PATH = Path("C:\\Users\\hegde\\OneDrive\\Desktop\\MS AI\\CV\\candy_detection\\data") 

# 2. Set the path for your new YOLO dataset
YOLO_DATASET_PATH = Path("my_dataset")

# 3. Set the train/validation split ratio
VALIDATION_SPLIT = 0.2  # 20% for validation, 80% for training
# ---------------------

# Get paths for source images and labels
source_images_path = SOURCE_DATA_PATH / "images"
source_labels_path = SOURCE_DATA_PATH / "labels"

# Create target directories
train_images_path = YOLO_DATASET_PATH / "train" / "images"
train_labels_path = YOLO_DATASET_PATH / "train" / "labels"
valid_images_path = YOLO_DATASET_PATH / "valid" / "images"
valid_labels_path = YOLO_DATASET_PATH / "valid" / "labels"

# Use makedirs() to create parent directories as well
os.makedirs(train_images_path, exist_ok=True)
os.makedirs(train_labels_path, exist_ok=True)
os.makedirs(valid_images_path, exist_ok=True)
os.makedirs(valid_labels_path, exist_ok=True)

print("Created target directories.")

# Get list of all image files (assuming .jpg)
# Make sure to filter for actual files to avoid .DS_Store etc.
image_files = [
    f
    for f in os.listdir(source_images_path)
    if f.endswith(".jpg") and os.path.isfile(source_images_path / f)
]
random.shuffle(image_files)

# Calculate split index
split_index = int(len(image_files) * (1 - VALIDATION_SPLIT))

# Divide files
train_files = image_files[:split_index]
valid_files = image_files[split_index:]

print(f"Total images: {len(image_files)}")
print(f"Training images: {len(train_files)}")
print(f"Validation images: {len(valid_files)}")

# Function to copy files
def copy_files(file_list, img_dest, label_dest):
    for img_file in file_list:
        # Define source paths
        base_name = os.path.splitext(img_file)[0]
        label_file = f"{base_name}.txt"
        
        src_img = source_images_path / img_file
        src_label = source_labels_path / label_file

        # Define destination paths
        dest_img = img_dest / img_file
        dest_label = label_dest / label_file

        # Copy image
        if src_img.exists():
            shutil.copy(src_img, dest_img)
        else:
            print(f"Warning: Image file not found {src_img}")

        # Copy label
        if src_label.exists():
            shutil.copy(src_label, dest_label)
        else:
            print(f"Warning: Label file not found {src_label}")

# Copy files to their new destinations
print("Copying training files...")
copy_files(train_files, train_images_path, train_labels_path)

print("Copying validation files...")
copy_files(valid_files, valid_images_path, valid_labels_path)

print("---")
print("Conversion complete!")
print(f"Your YOLOv8 dataset is ready at: {YOLO_DATASET_PATH}")
print(f"Your YAML file is at: {YOLO_DATASET_PATH / 'data.yaml'}")