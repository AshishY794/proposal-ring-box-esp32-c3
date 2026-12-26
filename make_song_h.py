#!/usr/bin/env python3
# Turns a WAV, MP3 or M4A file into song.h for the Proposal Ring Box.
# By OLED Animator: https://www.oledanimationmaker.com
#
#   python make_song_h.py mysong.mp3              first 30 seconds
#   python make_song_h.py mysong.mp3 45 20        starts at 0:45, takes 20 seconds
#
# Needs Python 3 and ffmpeg (https://ffmpeg.org). Put the new song.h next to ProposalBox.ino.
import subprocess
import sys

RATE = 16000

if len(sys.argv) < 2:
    sys.exit("Use: python make_song_h.py mysong.mp3 [start seconds] [length seconds]")
src = sys.argv[1]
start = sys.argv[2] if len(sys.argv) > 2 else "0"
length = sys.argv[3] if len(sys.argv) > 3 else "30"

# A small speaker can't play bass, so cut it and even out the loudness
filters = "highpass=f=250,loudnorm=I=-14:TP=-1.5"
try:
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", start, "-t", length, "-i", src,
         "-af", filters, "-ac", "1", "-ar", str(RATE), "-f", "mulaw", "-"],
        stdout=subprocess.PIPE, check=True).stdout
except FileNotFoundError:
    sys.exit("ffmpeg was not found. Install it from https://ffmpeg.org and try again.")
except subprocess.CalledProcessError:
    sys.exit("ffmpeg could not read that file.")
if not raw:
    sys.exit("No sound in that part of the file. Check the start time.")

with open("song.h", "w", newline="\n") as f:
    f.write("// Song for the Proposal Ring Box, by OLED Animator: https://www.oledanimationmaker.com\n")
    f.write(f"// {len(raw)} samples = {len(raw) / RATE:.1f} seconds, {RATE} Hz, mono, mu-law 8-bit\n")
    f.write("#pragma once\n#include <Arduino.h>\n\n")
    f.write(f"#define SONG_RATE {RATE}\n")
    f.write(f"const uint32_t SONG_LEN = {len(raw)};\n")
    f.write(f"const uint8_t SONG_DATA[{len(raw)}] = {{\n")
    for i in range(0, len(raw), 32):
        f.write(",".join(map(str, raw[i:i + 32])) + ",\n")
    f.write("};\n")
print(f"song.h written: {len(raw) / RATE:.1f} seconds, {len(raw) // 1024} KB in the ESP32")
