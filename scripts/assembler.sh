#!/bin/bash
# assembler.sh mix.wav "DOSSIER/Part N" N : colle les segments, ajoute le son -> "Part N.mp4" (< 100 Mo)
set -e; ls seg/p_*.mp4 | sort | sed "s/^/file '/;s/$/'/" > l.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -c copy v0.mp4
mkdir -p "$2"; ffmpeg -y -loglevel error -i v0.mp4 -i "$1" -map 0:v -map 1:a -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset medium -crf 19 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart "$2/Part $3.mp4"; ls -la "$2"
