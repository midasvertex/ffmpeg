# – – – – – #
import os
import re
import shutil
import subprocess
import sys
# – – – – – #
def sort_algorithm(string):
    return [int(part) if part.isdigit() else part.lower()
            for part in re.split(r"(\d+)", string)]
# – – – – – #
def requirement():
    if shutil.which("ffmpeg"):
        return
    print("FFmpeg is not in the PATH.")
    input("Press \"Enter\" to exit…")
    sys.exit(1)
# – – – – – #
def directory():
    return os.path.dirname(os.path.realpath(__file__))
# – – – – – #
base_path = directory()
input_folder = os.path.join(base_path, "Input")
output_folder = os.path.join(base_path, "Output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)
# – – – – – #
valueAudio1 = [
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "s16",
]
valueAudio2 = [
                "-b:a", "128k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s16",
]
valueAudio3 = [
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio4 = [
                "-b:a", "128k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio5 = [
                "-b:a", "128k",
                "-ar", "88200",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio6 = [
                "-b:a", "128k",
                "-ar", "96000",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio7 = [
                "-b:a", "128k",
                "-ar", "176400",
                "-ac", "2",
                "-sample_fmt", "s32",
]
valueAudio8 = [
                "-b:a", "128k",
                "-ar", "192000",
                "-ac", "2",
                "-sample_fmt", "s32",
]
while True:
    print("Select the \"Audio\" specification:")
    print("1. 44100 Hz")
    print("2. 48000 Hz")
    print("3. 44100 Hz (24-bit)")
    print("4. 48000 Hz (24-bit)")
    print("5. 88200 Hz (24-bit)")
    print("6. 96000 Hz (24-bit)")
    print("7. 176400 Hz (24-bit)")
    print("8. 192000 Hz (24-bit)")
    value = input().strip()
    if value == "1":
        valueAudio = valueAudio1
        break
    if value == "2":
        valueAudio = valueAudio2
        break
    if value == "3":
        valueAudio = valueAudio3
        break
    if value == "4":
        valueAudio = valueAudio4
        break
    if value == "5":
        valueAudio = valueAudio5
        break
    if value == "6":
        valueAudio = valueAudio6
        break
    if value == "7":
        valueAudio = valueAudio7
        break
    if value == "8":
        valueAudio = valueAudio8
        break
    else:
        print("Invalid \"Audio\" specification.")
# – – – – – #
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".wav", ".mp3", ".m4a", ".flac")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".flac")
            command = [
                "ffmpeg",
                "-hide_banner",
                "-nostdin",
                "-y",
                # Decode
                "-i",
                input_path,
                # Metadata (1)
                "-fflags", "+bitexact",
                "-flags", "+bitexact",
                # Metadata (2)
                "-map_chapters", "-1",
                # Metadata (3)
                "-map_metadata", "-1",
                # Metadata (4)
                "-map_metadata:g", "-1",
                "-map_metadata:s", "-1",
                # Metadata (5)
                "-metadata:s", "handler_name=",
                "-metadata:s", "encoder=",
                # Encode
                "-map", "0:a:0",
                "-c:a", "flac",
                *valueAudio,
                "-compression_level", "12",
                "-lpc_type", "3",
                "-exact_rice_parameters", "true",
                "-f", "flac",
                output_path
                ]
            subprocess.run(command, check=False)
    input("Press \"Enter\" to exit…")
# – – – – – #
if __name__ == "__main__":
    requirement()
    encode()
# – – – – – #