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
        if len(value) != 2:
            raise ValueError
        if not re.fullmatch(r"(?:-1|[0-9]+)", value[0]):
            raise ValueError
        if not re.fullmatch(r"(?:-1|[0-9]+)", value[1]):
            raise ValueError
        valueScaleA, valueScaleB = map(int, value)
        if not (valueScaleA == -1 or 1 <= valueScaleA <= 15360):
            raise ValueError
        if not (valueScaleB == -1 or 1 <= valueScaleB <= 15360):
            raise ValueError
        print("\033[1A\033[2K", end="")
        print(f"{valueScaleA}×{valueScaleB}")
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
        if not (1 <= value <= 10):
            raise ValueError
        valueQuality = str(value)
        print("\033[1A\033[2K", end="")
        print(f"{valueQuality}")
        break
    except ValueError:
        print("Invalid \"Quality\" specification.")
# – – – – – #
valuePhoto1 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
valuePhoto2 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv422p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
valuePhoto3 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p:range=pc:colorspace=bt470bg:color_primaries=unknown:color_trc=unknown",
]
while True:
    print("Select the \"Photo\" specification:")
    print("1. YUV 4:2:0")
    print("2. YUV 4:2:2")
    print("3. YUV 4:4:4")
    value = input().strip()
    if value == "1":
        valuePhoto = valuePhoto1
        break
    if value == "2":
        valuePhoto = valuePhoto2
        break
    if value == "3":
        valuePhoto = valuePhoto3
        break
    else:
        print("Invalid \"Photo\" specification.")
# – – – – – #
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".avif")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".jpeg")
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
                *valuePhoto,
                "-map", "0:v:0",
                "-c:v", "mjpeg",
                "-q:v", f"{valueQuality}",
                "-huffman", "optimal",
                "-framerate", "1",
                "-update", "1",
                output_path
                ]
            subprocess.run(command, check=False)
    input("Press \"Enter\" to exit…")
# – – – – – #
if __name__ == "__main__":
    requirement()
    encode()
# – – – – – #