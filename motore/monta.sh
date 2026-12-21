#!/bin/bash
# bash motore/monta.sh episodi/<storia>/ep<n>   (servono scene.py con run('v',...), suoni.py, voce.wav) -> video.mp4
set -e; D=$(realpath "$1"); cd "$D"; mkdir -p out
ffmpeg -y -loglevel error -i voce.wav -ac 1 -ar 48000 -c:a pcm_s16le out/voce48.wav
python3 scene.py & python3 suoni.py; wait %1
ffmpeg -y -loglevel error -i out/v_v.mp4 -i out/v.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 video.mp4; ls -la video.mp4
