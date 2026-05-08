from pydub import AudioSegment
import os

# Input and output paths
INPUT_DIR = "data/raw"
OUTPUT_DIR = "data/processed"

# Supported formats
SUPPORTED_FORMATS = ["wav", "mp3", "3gp", "ogg", "flac"]

def convert_audio():
    for category in os.listdir(INPUT_DIR):
        input_category_path = os.path.join(INPUT_DIR, category)
        output_category_path = os.path.join(OUTPUT_DIR, category)

        # Skip if not a folder
        if not os.path.isdir(input_category_path):
            continue

        os.makedirs(output_category_path, exist_ok=True)

        for file_name in os.listdir(input_category_path):
            file_path = os.path.join(input_category_path, file_name)

            # Skip non-audio files
            ext = file_name.split('.')[-1].lower()
            if ext not in SUPPORTED_FORMATS:
                continue

            try:
                audio = AudioSegment.from_file(file_path)

                # Standardization
                audio = audio.set_frame_rate(16000).set_channels(1)

                new_file_name = os.path.splitext(file_name)[0] + ".wav"
                output_path = os.path.join(output_category_path, new_file_name)

                audio.export(output_path, format="wav")

                print(f"Converted: {file_name}")

            except Exception as e:
                print(f"Error processing {file_name}: {e}")


if __name__ == "__main__":
    convert_audio()