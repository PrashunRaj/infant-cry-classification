import os
import shutil
from sklearn.model_selection import train_test_split

INPUT_DIR = "data/features/mfcc"
OUTPUT_DIR = "data/split_dataset"

SPLIT_RATIO = (0.7, 0.15, 0.15)  # train, val, test


def split_data():
    for category in os.listdir(INPUT_DIR):
        category_path = os.path.join(INPUT_DIR, category)

        if not os.path.isdir(category_path):
            continue

        files = os.listdir(category_path)

        train_files, temp_files = train_test_split(files, test_size=0.3, random_state=42)
        val_files, test_files = train_test_split(temp_files, test_size=0.5, random_state=42)

        for split_name, split_files in zip(
            ["train", "validation", "test"],
            [train_files, val_files, test_files]
        ):
            split_path = os.path.join(OUTPUT_DIR, split_name, category)
            os.makedirs(split_path, exist_ok=True)

            for file in split_files:
                src = os.path.join(category_path, file)
                dst = os.path.join(split_path, file)
                shutil.copy(src, dst)

        print(f"Done splitting: {category}")


if __name__ == "__main__":
    split_data()