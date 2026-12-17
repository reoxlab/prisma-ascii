#!/bin/bash
# Extrae seis PNG del MP4, mide audio y comprueba el formato sin argumentos.
set -eu
mkdir -p frames
video=prisma-ascii-9x16-v100.mp4
for t in 0 6 22 30 39 43.5; do
    ffmpeg -loglevel error -y -ss "$t" -i "$video" -frames:v 1 "frames/t$t.png"
done
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration,nb_frames,sample_rate,channels -of compact "$video"
ffmpeg -i "$video" -vn -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume'
md5sum "$video"
python3 -m pytest -q
