#!/usr/bin/env bash
# Stitch the teaser clips (S01..S22) into one mp4, in order.
# Needs ffmpeg:  brew install ffmpeg
set -euo pipefail
cd "$(dirname "$0")"

CLIPS=clips
OUT=marea-brava-teaser.mp4
LIST=$(mktemp)

missing=0
for id in S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 \
          S12 S13 S14 S15 S16 S17 S18 S19 S20 S21 S22; do
  f="$CLIPS/$id.mp4"
  if [[ -f "$f" ]]; then
    echo "file '$PWD/$f'" >> "$LIST"
  else
    echo "WARN: missing $f (skipping)"
    missing=$((missing+1))
  fi
done

if [[ ! -s "$LIST" ]]; then
  echo "No clips found in $CLIPS/. Run generate_teaser.py first."
  exit 1
fi

# Re-encode on concat so clips with differing params join cleanly.
ffmpeg -y -f concat -safe 0 -i "$LIST" \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart "$OUT"

rm -f "$LIST"
echo "Wrote $OUT ($missing clip(s) were missing)."
