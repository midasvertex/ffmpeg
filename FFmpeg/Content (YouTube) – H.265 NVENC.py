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
while True:
    try:
        print("Select the \"Profile\" specification:")
        valueProfile = input().strip()
        value = valueProfile.split()
        if len(value) != 3:
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[0]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[1]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[2]):
            raise ValueError
        valueScaleA, valueScaleB, valueFrame = map(int, value)
        if not (1 <= valueScaleA <= 7680):
            raise ValueError
        if not (1 <= valueScaleB <= 7680):
            raise ValueError
        if not (2 <= valueFrame <= 120 and valueFrame % 2 == 0):
            raise ValueError
        print("\033[1A\033[2K", end="")
        print(f"{valueScaleA}×{valueScaleB}@{valueFrame}")
        valueFPS = str(int(valueFrame / 1))
        valueGOP = str(int(valueFrame / 2))
        break
    except ValueError:
        print("Invalid \"Profile\" specification.")
# – – – – – #
while True:
    try:
        print("Select the \"Quality\" specification:")
        valueQuality = input().strip()
        value = valueQuality
        if not re.fullmatch(r"[0-9]+", value):
            raise ValueError
        value = int(value)
        if not (0 <= value <= 50):
            raise ValueError
        valueQuality = str(value)
        print("\033[1A\033[2K", end="")
        print(f"{valueQuality}")
        break
    except ValueError:
        print("Invalid \"Quality\" specification.")
# – – – – – #
valueProcess1 = [
                "-tune", "uhq",
                "-preset","p7",
]
valueProcess2 = [
                "-tune", "hq",
                "-preset","p7",
]
valueProcess3 = [
                "-tune", "hq",
                "-preset","p6",
]
valueProcess4 = [
                "-tune", "uhq",
                "-preset","p5",
]
valueProcess5 = [
                "-tune", "hq",
                "-preset","p5",
]
while True:
    print("Select the \"Process\" specification:")
    print("1. P7 (UHQ)")
    print("2. P7")
    print("3. P6")
    print("4. P5 (UHQ)")
    print("5. P5")
    value = input().strip()
    if value == "1":
        valueProcess = valueProcess1
        break
    if value == "2":
        valueProcess = valueProcess2
        break
    if value == "3":
        valueProcess = valueProcess3
        break
    if value == "4":
        valueProcess = valueProcess4
        break
    if value == "5":
        valueProcess = valueProcess5
        break
    else:
        print("Invalid \"Process\" specification.")
# – – – – – #
valueAudio0 = [
                "-an",
]
valueAudio1 = [
                "-map", "0:a:0",
                "-c:a", "flac",
                "-b:a", "128k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s32",
                "-compression_level", "12",
                "-lpc_type", "3",
                "-exact_rice_parameters", "true",
]
valueAudio2 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "320k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio3 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "256k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
valueAudio4 = [
                "-map", "0:a:0",
                "-c:a", "aac",
                "-b:a", "128k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "fltp",
                "-aac_pns", "1",
                "-aac_tns", "1",
                "-aac_ms", "auto",
                "-aac_is", "1",
                "-aac_coder", "nmr",
]
while True:
    print("Select the \"Audio\" specification:")
    print("0. (no audio inclusion)")
    print("1. FLAC (24-bit)")
    print("2. AAC-LC (320 kbit/s)")
    print("3. AAC-LC (256 kbit/s)")
    print("4. AAC-LC (128 kbit/s)")
    value = input().strip()
    if value == "0":
        valueAudio = valueAudio0
        break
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
    else:
        print("Invalid \"Audio\" specification.")
# – – – – – #
while True:
    try:
        print("Select the \"Point A\" specification:")
        valuePointA = input().strip()
        if valuePointA == "":
            print("\033[1A\033[2K", end="")
            print("Point A – N/A")
            valuePointA = ()
            break
        value = valuePointA.split()
        if len(value) != 4:
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[0]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[1]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[2]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[3]):
            raise ValueError
        H, M, S, ms = map(int, value)
        if not (0 <= H <= 23):
            raise ValueError
        if not (0 <= M <= 59):
            raise ValueError
        if not (0 <= S <= 59):
            raise ValueError
        if not (0 <= ms <= 999):
            raise ValueError
        valuePointA = f"{H:02d}:{M:02d}:{S:02d}.{ms:03d}"
        valuePointA = ("-ss", valuePointA)
        print("\033[1A\033[2K", end="")
        print(valuePointA[1])
        break
    except ValueError:
        print("Invalid \"Point A\" specification.")
# – – – – – #
while True:
    try:
        print("Select the \"Point B\" specification:")
        valuePointB = input().strip()
        if valuePointB == "":
            print("\033[1A\033[2K", end="")
            print("Point B – N/A")
            valuePointB = ()
            break
        value = valuePointB.split()
        if len(value) != 4:
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[0]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[1]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[2]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[3]):
            raise ValueError
        H, M, S, ms = map(int, value)
        if not (0 <= H <= 23):
            raise ValueError
        if not (0 <= M <= 59):
            raise ValueError
        if not (0 <= S <= 59):
            raise ValueError
        if not (0 <= ms <= 999):
            raise ValueError
        valuePointB = f"{H:02d}:{M:02d}:{S:02d}.{ms:03d}"
        valuePointB = ("-to", valuePointB)
        print("\033[1A\033[2K", end="")
        print(valuePointB[1])
        break
    except ValueError:
        print("Invalid \"Point B\" specification.")
# – – – – – #
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".mkv", ".mov", ".mp4")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".MKV")
            command = [
                "ffmpeg",
                "-hide_banner",
                "-nostdin",
                "-y",
                # Decode
                "-hwaccel", "cuda",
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
                *valuePointA,
                *valuePointB,
                "-vf", f"libplacebo=w={valueScaleA}:h={valueScaleB}:normalize_sar=true:upscaler=lanczos:downscaler=lanczos:dithering=none:format=p010le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
                "-r", f"{valueFPS}",
                "-g", f"{valueGOP}",
                "-keyint_min", f"{valueGOP}",
                "-map", "0:v:0",
                "-c:v", "hevc_nvenc",
                "-tier", "high",
                *valueProcess,
                "-level:v", "6.2",
                "-profile:v", "main10",
                "-b:v", "0",
                "-rc", "vbr",
                "-cq", f"{valueQuality}",
                "-no-scenecut", "1",
                "-forced-idr", "1",
                "-bf", "4",
                "-b_ref_mode", "each",
                "-temporal-aq", "0",
                "-spatial-aq", "1",
                "-aq-strength", "10",
                "-rc-lookahead", "25",
                "-multipass", "fullres",
                *valueAudio,
                "-f", "matroska",
                output_path
                ]
            subprocess.run(command, check=False)
    input("Press \"Enter\" to exit…")
# – – – – – #
if __name__ == "__main__":
    requirement()
    encode()
# – – – – – #