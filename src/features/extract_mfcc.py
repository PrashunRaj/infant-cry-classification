import librosa
import numpy as np
import os

INPUT_DIR = "data/processed"
OUTPUT_DIR = "data/features/mfcc"

SAMPLE_RATE = 16000
N_MFCC = 40


def extract_mfcc():
    for category in os.listdir(INPUT_DIR):
        input_category_path = os.path.join(INPUT_DIR, category)
        output_category_path = os.path.join(OUTPUT_DIR, category)

        if not os.path.isdir(input_category_path):
            continue

        os.makedirs(output_category_path, exist_ok=True)

        for file_name in os.listdir(input_category_path):
            file_path = os.path.join(input_category_path, file_name)

            try:
                audio, sr = librosa.load(file_path, sr=SAMPLE_RATE)

                mfcc = librosa.feature.mfcc(
                    y=audio,
                    sr=sr,
                    n_mfcc=N_MFCC
                )

                output_file = os.path.splitext(file_name)[0] + ".npy"
                np.save(os.path.join(output_category_path, output_file), mfcc)

                print(f"MFCC extracted: {file_name}")

            except Exception as e:
                print(f"Error processing {file_name}: {e}")


if __name__ == "__main__":
    extract_mfcc()