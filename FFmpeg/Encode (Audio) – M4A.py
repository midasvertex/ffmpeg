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
                "-b:a", "32k",
                "-ar", "44100",
                "-ac", "1",
                "-sample_fmt", "fltp",
]
valueAudio2 = [
                "-b:a", "64k",
                "-ar", "44100",
                "-ac", "1",
                "-sample_fmt", "fltp",
]
valueAudio3 = [
                "-b:a", "128k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
]
valueAudio4 = [
                "-b:a", "192k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
]
valueAudio5 = [
                "-b:a", "256k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
]
valueAudio6 = [
                "-b:a", "320k",
                "-ar", "44100",
                "-ac", "2",
                "-sample_fmt", "fltp",
]
while True:
    print("Select the \"Audio\" specification:")
    print("1. 32 kbit/s (Mono)")
    print("2. 64 kbit/s (Mono)")
    print("3. 128 kbit/s (Stereo)")
    print("4. 192 kbit/s (Stereo)")
    print("5. 256 kbit/s (Stereo)")
    print("6. 320 kbit/s (Stereo)")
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
    else:
        print("Invalid \"Audio\" specification.")
# – – – – – #
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".wav", ".mp3", ".m4a", ".flac")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".m4a")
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
                "-c:a", "aac",
                *valueAudio,
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
                "-movflags", "+faststart",
                "-f", "mp4",
                output_path
                ]
            subprocess.run(command, check=False)
    input("Press \"Enter\" to exit…")
# – – – – – #
if __name__ == "__main__":
    requirement()
    encode()
# – – – – – #