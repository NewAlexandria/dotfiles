#!/usr/bin/env bash
# extract_audio_clip.sh — Extract a time-ranged audio clip from an MP4 to lossless WAV
# Usage: ./extract_audio_clip.sh <input.mp4> [output.wav]
#
# Defaults: start=8:46, end=9:13 (matching the security camera clip)
# Override times: START and END env vars, e.g.:
#   START=00:08:46 END=00:09:13 ./extract_audio_clip.sh myvideo.mp4

set -euo pipefail

INPUT="${1:-}"
if [[ -z "$INPUT" ]]; then
  echo "Usage: $0 <input.mp4> [output.wav]" >&2
  exit 1
fi

if [[ ! -f "$INPUT" ]]; then
  echo "Error: file not found: $INPUT" >&2
  exit 1
fi

START="${START:-00:08:46}"
END="${END:-00:09:13}"
DURATION=$(python3 -c "
import re
def to_sec(t):
    parts = t.split(':')
    parts = [float(p) for p in parts]
    if len(parts) == 3:
        return parts[0]*3600 + parts[1]*60 + parts[2]
    elif len(parts) == 2:
        return parts[0]*60 + parts[1]
    return parts[0]
print(to_sec('$END') - to_sec('$START'))
")

# Default output name: same as input with timestamp suffix + .wav
BASENAME="${INPUT%.*}"
OUTPUT="${2:-${BASENAME}_8m46s-9m13s.wav}"

echo "Input:    $INPUT"
echo "Start:    $START"
echo "End:      $END  (duration: ${DURATION}s)"
echo "Output:   $OUTPUT"
echo ""

ffmpeg -y \
  -ss "$START" \
  -to "$END" \
  -i "$INPUT" \
  -vn \
  -acodec pcm_s16le \
  -ar 44100 \
  -ac 1 \
  "$OUTPUT"

echo ""
echo "Done. File: $OUTPUT"
echo "Size: $(du -h "$OUTPUT" | cut -f1)"

