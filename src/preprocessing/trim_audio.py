import librosa
import soundfile as sf
import os
import numpy as np

INPUT_DIR = "data/processed"
OUTPUT_DIR = "data/processed"  # overwrite or create new if you want

TARGET_DURATION = 4  # seconds
SAMPLE_RATE = 16000


def process_audio():
    for category in os.listdir(INPUT_DIR):
        input_category_path = os.path.join(INPUT_DIR, category)
        output_category_path = os.path.join(OUTPUT_DIR, category)

        if not os.path.isdir(input_category_path):
            continue

        os.makedirs(output_category_path, exist_ok=True)

        for file_name in os.listdir(input_category_path):
            file_path = os.path.join(input_category_path, file_name)

            try:
                # Load audio
                audio, sr = librosa.load(file_path, sr=SAMPLE_RATE)

                # Trim silence
                audio, _ = librosa.effects.trim(audio)

                # Fix length
                target_length = TARGET_DURATION * SAMPLE_RATE

                if len(audio) > target_length:
                    audio = audio[:target_length]  # trim
                else:
                    pad_length = target_length - len(audio)
                    audio = np.pad(audio, (0, pad_length))  # pad

                # Save back
                sf.write(os.path.join(output_category_path, file_name), audio, SAMPLE_RATE)

                print(f"Processed: {file_name}")

            except Exception as e:
                print(f"Error processing {file_name}: {e}")


if __name__ == "__main__":
    process_audio()