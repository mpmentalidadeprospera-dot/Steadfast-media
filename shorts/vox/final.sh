#!/bin/sh
# final.sh s1 out.mp4 : static gain to -15 LUFS + true-peak limiter (keeps the punch of the hits)
# every part in order (2 or 4 renders): part0, part1, ...
ls $1.part*.mp4 | sort -V | sed "s/^/file /" > l_$1.txt
I=$(ffmpeg -hide_banner -i $1.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | sed 's/.*I: *\(.*\) LUFS/\1/'); G=$(python3 -c "print(-14.6-($I))")
ffmpeg -v error -y -f concat -i l_$1.txt -i $1.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.70:attack=1:release=60:level=disabled,aresample=48000" -c:v libx264 -profile:v high -crf 20 -preset medium -pix_fmt yuv420p -g 60 -c:a aac -b:a 192k -movflags +faststart -shortest $2
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $2
ffmpeg -hide_banner -i $2 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3
