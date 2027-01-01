#!/bin/bash
# Uso: render.sh CARPETA  ->  CARPETA/video.mp4
set -euo pipefail; C=${1%/}
python3 tiempos.py $C; python3 audio.py $C
python3 filmar.py $C parte 0 2 & A=$!; python3 filmar.py $C parte 1 2; wait $A
printf "file p0.mp4\nfile p1.mp4\n" > $C/l.txt
ffmpeg -y -v error -f concat -i $C/l.txt -i $C/mezcla.wav -af loudnorm=I=-14:TP=-2:LRA=11 -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $C/video.mp4
rm -f $C/p0.mp4 $C/p1.mp4 $C/l.txt
# Instagram rechazó (ProcessingFailedError) los videos de más de ~31 MB (30 MiB); los de 30 MB o menos pasaron. Si pesa más de 29 MB, se reduce.
if [ "$(stat -c%s $C/video.mp4)" -gt 29000000 ]; then ffmpeg -y -v error -i $C/video.mp4 -c:v libx264 -preset slow -crf 21 -maxrate 5500k -bufsize 11000k -c:a copy -movflags +faststart $C/v2.mp4 && mv $C/v2.mp4 $C/video.mp4; fi
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv $C/video.mp4
