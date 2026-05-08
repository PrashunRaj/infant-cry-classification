import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import os

INPUT_DIR = "data/processed"
OUTPUT_DIR = "data/features/spectrogram"

SAMPLE_RATE = 16000


def extract_spectrogram():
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

                spec = librosa.feature.melspectrogram(y=audio, sr=sr)
                spec_db = librosa.power_to_db(spec, ref=np.max)

                plt.figure(figsize=(3,3))
                librosa.display.specshow(spec_db, sr=sr)
                plt.axis('off')

                output_file = os.path.splitext(file_name)[0] + ".png"
                plt.savefig(os.path.join(output_category_path, output_file),
                            bbox_inches='tight', pad_inches=0)
                plt.close()

                print("Done:", file_name)

            except Exception as e:
                print("Error:", file_name, e)


if __name__ == "__main__":
    extract_spectrogram()