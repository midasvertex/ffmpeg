### A GitHub repository dedicated to my FFmpeg encoding family.

<br>

This repository is for personal Python script(s) that help with FFmpeg encoding, bringing OCD-safe ease of use.

<br>

> REQUIREMENTS:

- [Python](https://www.python.org/downloads/)
- [FFmpeg](https://www.gyan.dev/ffmpeg/builds/)
<br><br>
- It is recommended to use Python 3.12.10 and FFmpeg 9.1 for the most stable experience.
<br><br>
- Python's built-in libraries are enough, no extra library installation is required.
- FFmpeg's Full Build is stable, Essentials Build may not be suitable and useful.
<br><br>
- The video and photo processing requires Vulkan support (software or hardware).

> CAPABILITIES (Video):

- AV1: Input = .MKV .MOV .MP4
- AV1: Output = .MP4 with web optimization
- AV1: Supports from 1×1@2 up to 7680×7680@120 ("-1"s are supported — FPS is limited to even integers)
- AV1: Supports from 0 to 50 for Constant Rate Factor
- AV1: Has semi-adjustable encoding speed (CPU 1, CPU 3, CPU 5, CPU 7)
- AV1: Has semi-adjustable encoding parameter (Adaptive GOP, Standard GOP, Lossless)
- AV1: Has semi-adjustable video stream options
- AV1: Has semi-adjustable audio stream options
- AV1: Has full metadata removal (limited to FFmpeg's metadata removal ability)
<br><br>
- H.265: Input = .MKV .MOV .MP4
- H.265: Output = .MP4 with web optimization
- H.265: Supports from 1×1@2 up to 7680×7680@120 ("-1"s are supported — FPS is limited to even integers)
- H.265: Supports from 0 to 50 for Constant Rate Factor
- H.265: Has semi-adjustable encoding speed (veryslow, slow, medium, fast)
- H.265: Has semi-adjustable encoding parameter (Adaptive GOP, Standard GOP, Lossless)
- H.265: Has semi-adjustable video stream options
- H.265: Has semi-adjustable audio stream options
- H.265: Has full metadata removal (limited to FFmpeg's metadata removal ability)

> CAPABILITIES (Photo):

- AVIF: Input = .PNG .JPG .JPEG .WEBP .AVIF
- AVIF: Output = .AVIF (still-picture)
- AVIF: Supports from 1×1 up to 15360×15360 ("-1"s are supported)
- AVIF: Supports from 0 to 50 for Constant Rate Factor
- AVIF: Has semi-adjustable encoding parameter (Standard, Lossless)
- AVIF: Has semi-adjustable photo stream options
- AVIF: Has full metadata removal (limited to FFmpeg's metadata removal ability)
<br><br>
- JPEG: Input = .PNG .JPG .JPEG .WEBP .AVIF
- JPEG: Output = .JPEG (non-sequence)
- JPEG: Supports from 1×1 up to 15360×15360 ("-1"s are supported)
- JPEG: Supports from 1 to 10 for JPEG Quantization
- JPEG: Has semi-adjustable photo stream options
- JPEG: Has full metadata removal (limited to FFmpeg's metadata removal ability)
<br><br>
- PNG: Input = .PNG .JPG .JPEG .WEBP .AVIF
- PNG: Output = .PNG (non-sequence)
- PNG: Supports from 1×1 up to 15360×15360 ("-1"s are supported)
- PNG: Supports strict sRGB pixel output
- PNG: Has semi-adjustable photo stream options
- PNG: Has full metadata removal (limited to FFmpeg's metadata removal ability)

> CAPABILITIES (Audio):

- FLAC: Input = .WAV .MP3 .M4A .FLAC
- FLAC: Output = .FLAC
- FLAC: Has semi-adjustable audio stream options
- FLAC: Has full metadata removal (limited to FFmpeg's metadata removal ability)
<br><br>
- M4A: Input = .WAV .MP3 .M4A .FLAC
- M4A: Output = .M4A with web optimization
- M4A: Has semi-adjustable audio stream options
- M4A: Has full metadata removal (limited to FFmpeg's metadata removal ability)

> Content (YouTube):

- H.265 NVENC: Input = .MKV .MOV .MP4
- H.265 NVENC: Output = .MKV (all capital letters)
- H.265 NVENC: Supports from 1×1@2 up to 7680×7680@120 (FPS is limited to even integers)
- H.265 NVENC: Supports from 0 to 50 for Constant Quality (0 will set "Automatic" mode)
- H.265 NVENC: Has semi-adjustable encoding speed (from P5 to P7 + limited UHQ mode)
- H.265 NVENC: Has semi-adjustable audio stream options
- H.265 NVENC: Has precise timestamp selection (Point A and Point B)
- H.265 NVENC: Has full metadata removal (limited to FFmpeg's metadata removal ability)
- Note: This script is recommended for RTX 30 series or higher.
