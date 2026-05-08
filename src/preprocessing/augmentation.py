import librosa
import numpy as np
import os
import soundfile as sf

INPUT_DIR = "data/processed"
OUTPUT_DIR = "data/processed"   # same folder (adds new files)

SAMPLE_RATE = 16000


def augment_audio():
    TARGET_CLASSES = ["belly_pain", "burping", "discomfort"]
    for category in TARGET_CLASSES:
        input_category_path = os.path.join(INPUT_DIR, category)

        if not os.path.isdir(input_category_path):
            continue

        for file_name in os.listdir(input_category_path):
            file_path = os.path.join(input_category_path, file_name)

            try:
                audio, sr = librosa.load(file_path, sr=SAMPLE_RATE)

                base_name = os.path.splitext(file_name)[0]

                # 🔹 1. Add Noise
                noise = np.random.randn(len(audio))
                noisy_audio = audio + 0.005 * noise
                sf.write(os.path.join(input_category_path, base_name + "_noise.wav"), noisy_audio, sr)

                # 🔹 2. Pitch Shift
                pitch_audio = librosa.effects.pitch_shift(audio, sr=sr, n_steps=2)
                sf.write(os.path.join(input_category_path, base_name + "_pitch.wav"), pitch_audio, sr)

                # 🔹 3. Time Stretch
                stretch_audio = librosa.effects.time_stretch(audio, rate=1.2)
                sf.write(os.path.join(input_category_path, base_name + "_stretch.wav"), stretch_audio, sr)

                print("Augmented:", file_name)

            except Exception as e:
                print("Error:", file_name, e)


if __name__ == "__main__":
    augment_audio()