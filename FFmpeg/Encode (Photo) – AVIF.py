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
        if not (0 <= value <= 50):
            raise ValueError
        valueQuality = str(value)
        print("\033[1A\033[2K", end="")
        print(f"{valueQuality}")
        break
    except ValueError:
        print("Invalid \"Quality\" specification.")
# – – – – – #
valueControl1 = [
                [
                        "-crf", f"{valueQuality}",
                ],
                [
                        "-aom-params", "row-mt=1",
                ],
]
valueControl2 = [
                [
                        "-crf", "0",
                ],
                [
                        "-aom-params", "row-mt=1:lossless=1",
                ],
]
while True:
    print("Select the \"Control\" specification:")
    print("1. Standard")
    print("2. Lossless")
    value = input().strip()
    if value == "1":
        valueControl = valueControl1
        break
    if value == "2":
        valueControl = valueControl2
        break
    else:
        print("Invalid \"Control\" specification.")
# – – – – – #
valuePhoto1 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p:range=pc:colorspace=bt709:color_primaries=bt709:color_trc=iec61966-2-1",
]
valuePhoto2 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p10le:range=pc:colorspace=bt709:color_primaries=bt709:color_trc=iec61966-2-1",
]
valuePhoto3 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p10le:range=pc:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valuePhoto4 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p:range=pc:colorspace=bt709:color_primaries=bt709:color_trc=iec61966-2-1",
]
valuePhoto5 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p10le:range=pc:colorspace=bt709:color_primaries=bt709:color_trc=iec61966-2-1",
]
valuePhoto6 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p10le:range=pc:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valuePhoto7 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=gbrp:range=pc:colorspace=gbr:color_primaries=bt709:color_trc=iec61966-2-1",
]
valuePhoto8 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=gbrp10le:range=pc:colorspace=gbr:color_primaries=bt709:color_trc=iec61966-2-1",
]
while True:
    print("Select the \"Photo\" specification:")
    print("1. YUV 4:2:0 – SDR")
    print("2. YUV 4:2:0 – SDR (10-bit)")
    print("3. YUV 4:2:0 – HDR (10-bit)")
    print("4. YUV 4:4:4 – SDR")
    print("5. YUV 4:4:4 – SDR (10-bit)")
    print("6. YUV 4:4:4 – HDR (10-bit)")
    print("7. RGB – sRGB")
    print("8. RGB – sRGB (10-bit)")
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
    if value == "4":
        valuePhoto = valuePhoto4
        break
    if value == "5":
        valuePhoto = valuePhoto5
        break
    if value == "6":
        valuePhoto = valuePhoto6
        break
    if value == "7":
        valuePhoto = valuePhoto7
        break
    if value == "8":
        valuePhoto = valuePhoto8
        break
    else:
        print("Invalid \"Photo\" specification.")
# – – – – – #
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".avif")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".avif")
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
                "-c:v", "libaom-av1",
                "-still-picture", "1",
                "-cpu-used", "1",
                "-b:v", "0",
                *valueControl[0],
                *valueControl[1],
                "-f", "avif",
                output_path
                ]
            subprocess.run(command, check=False)
    input("Press \"Enter\" to exit…")
# – – – – – #
if __name__ == "__main__":
    requirement()
    encode()
# – – – – – #