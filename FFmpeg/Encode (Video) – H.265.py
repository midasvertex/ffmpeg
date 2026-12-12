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
        if not re.fullmatch(r"(?:-1|[0-9]+)", value[0]):
            raise ValueError
        if not re.fullmatch(r"(?:-1|[0-9]+)", value[1]):
            raise ValueError
        if not re.fullmatch(r"[0-9]+", value[2]):
            raise ValueError
        valueScaleA, valueScaleB, valueFrame = map(int, value)
        if not (valueScaleA == -1 or 1 <= valueScaleA <= 7680):
            raise ValueError
        if not (valueScaleB == -1 or 1 <= valueScaleB <= 7680):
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
while True:
    print("Select the \"Process\" specification:")
    print("1. Tier \"C\" — [fast]")
    print("2. Tier \"B\" — [medium]")
    print("3. Tier \"A\" — [slow]")
    print("4. Tier \"S\" — [veryslow]")
    value = input().strip()
    if value == "1":
        valueProcess = "fast"
        break
    if value == "2":
        valueProcess = "medium"
        break
    if value == "3":
        valueProcess = "slow"
        break
    if value == "4":
        valueProcess = "veryslow"
        break
    else:
        print("Invalid \"Process\" specification.")
# – – – – – #
valueControl1 = [
                [
                        "-r", f"{valueFPS}",
                ],
                [
                        "-crf", f"{valueQuality}",
                ],
                [
                        "-x265-params", "no-info=1",
                ],
]
valueControl2 = [
                [
                        "-r", f"{valueFPS}",
                        "-g", f"{valueGOP}",
                        "-keyint_min", f"{valueGOP}",
                ],
                [
                        "-crf", f"{valueQuality}",
                ],
                [
                        "-x265-params", "no-info=1:open-gop=0:no-scenecut=1:repeat-headers=1",
                ],
]
valueControl3 = [
                [
                        "-r", f"{valueFPS}",
                ],
                [
                        "-crf", "0",
                ],
                [
                        "-x265-params", "no-info=1:lossless=1",
                ],
]
valueControl4 = [
                [
                        "-r", f"{valueFPS}",
                        "-g", "1",
                        "-keyint_min", "1",
                ],
                [
                        "-crf", "0",
                ],
                [
                        "-x265-params", "no-info=1:lossless=1",
                ],
]
while True:
    print("Select the \"Control\" specification:")
    print("1. Adaptive GOP")
    print("2. Standard GOP")
    print("3. Lossless")
    print("4. Lossless (Intra)")
    value = input().strip()
    if value == "1":
        valueControl = valueControl1
        break
    if value == "2":
        valueControl = valueControl2
        break
    if value == "3":
        valueControl = valueControl3
        break
    if value == "4":
        valueControl = valueControl4
        break
    else:
        print("Invalid \"Control\" specification.")
# – – – – – #
valueVideo1 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo2 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p10le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo3 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv420p10le:range=tv:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valueVideo4 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv422p:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo5 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv422p10le:range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo6 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv422p10le:range=tv:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
valueVideo7 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p10le:range=pc:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
]
valueVideo8 = [
                "-vf", f"scale={valueScaleA}:{valueScaleB}:flags=lanczos,setsar=1:1,libplacebo=dithering=none:format=yuv444p10le:range=pc:colorspace=bt2020nc:color_primaries=bt2020:color_trc=smpte2084",
]
while True:
    print("Select the \"Video\" specification:")
    print("1. SDR – YUV 4:2:0")
    print("2. SDR – YUV 4:2:0 (10-bit)")
    print("3. HDR – YUV 4:2:0 (10-bit)")
    print("4. SDR – YUV 4:2:2")
    print("5. SDR – YUV 4:2:2 (10-bit)")
    print("6. HDR – YUV 4:2:2 (10-bit)")
    print("7. SDR – YUV 4:4:4 (10-bit)")
    print("8. HDR – YUV 4:4:4 (10-bit)")
    value = input().strip()
    if value == "1":
        valueVideo = valueVideo1
        break
    if value == "2":
        valueVideo = valueVideo2
        break
    if value == "3":
        valueVideo = valueVideo3
        break
    if value == "4":
        valueVideo = valueVideo4
        break
    if value == "5":
        valueVideo = valueVideo5
        break
    if value == "6":
        valueVideo = valueVideo6
        break
    if value == "7":
        valueVideo = valueVideo7
        break
    if value == "8":
        valueVideo = valueVideo8
        break
    else:
        print("Invalid \"Video\" specification.")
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
valueAudio3 = [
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
valueAudio4 = [
                "-map", "0:a:0",
                "-c:a", "libopus",
                "-b:a", "64k",
                "-ar", "48000",
                "-ac", "2",
                "-sample_fmt", "s16",
                "-compression_level", "10",
                "-vbr", "on",
                "-application", "audio",
                "-apply_phase_inv", "true",
]
while True:
    print("Select the \"Audio\" specification:")
    print("0. (no audio inclusion)")
    print("1. FLAC (24-bit)")
    print("2. AAC-LC (256 kbit/s)")
    print("3. AAC-LC (128 kbit/s)")
    print("4. Opus (64 kbit/s)")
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
def encode():
    for filename in sorted(os.listdir(input_folder), key=sort_algorithm):
        if filename.lower().endswith((".mkv", ".mov", ".mp4")):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".mp4")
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
                *valueVideo,
                *valueControl[0],
                "-map", "0:v:0",
                "-c:v", "libx265",
                "-preset", f"{valueProcess}",
                "-b:v", "0",
                *valueControl[1],
                *valueControl[2],
                *valueAudio,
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