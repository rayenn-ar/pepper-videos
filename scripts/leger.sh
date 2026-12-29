#!/bin/bash
# leger.sh video.mp4 sortie.mp4 : version de moins de 3,8 Mo pour Instagram par le navigateur (30 s, 720x1280). Essayé le 29/12/2026 : à l'œil, pas de différence sur un téléphone.
set -e; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); K=$(python3 -c "print(int(3.62*8192/$D-96))"); T=$(mktemp -d)
for p in 1 2; do ffmpeg -y -loglevel error -i "$1" -vf "scale=720:1280:flags=lanczos,format=yuv420p" -c:v libx264 -preset veryslow -tune animation -profile:v high -b:v ${K}k -maxrate 2500k -bufsize 4000k -pass $p -passlogfile "$T/p" $( [ $p = 1 ] && echo "-an -f null /dev/null" || echo "-c:a aac -b:a 96k -ar 44100 -movflags +faststart" ) $( [ $p = 2 ] && echo "$T/s.mp4" ); done
[ $(stat -c %s "$T/s.mp4") -lt 3890000 ] || { echo "TROP GROS"; exit 1; }; mv "$T/s.mp4" "$2"; rm -rf "$T"; ls -la "$2"
