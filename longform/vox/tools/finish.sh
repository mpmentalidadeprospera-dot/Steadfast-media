#!/bin/bash
# The whole finishing line of a film: voice → render (8 parts, 2 at a time) → score → mix → final encode under 100 MB → gate.
#   VSCO=/path/VSCO-2-CE tools/finish.sh <film> <workdir> [music %, default 32]
# Run it in the background; progress in <workdir>/finish.log. A finished step is not repeated (delete its file to redo it).
set -e
F=$1; mkdir -p "$2"; D=$(cd "$2" && pwd); PCT=${3:-32}; V=$(cd "$(dirname "$0")/.." && pwd); export PYTHONPATH=$V OPENCV_LOG_LEVEL=ERROR; cd "$D"
exec >> finish.log 2>&1; s() { echo "[$(date +%T)] $*"; }
[ -f voz.wav ] || { s voz; python3 "$V/tools/voice_join.py" "$F" voz.wav; }
s render; for i in 0 2 4 6; do W=""; for j in $i $((i+1)); do [ -f ok$j ] || { { python3 "$V/$F.py" $j 8 && touch ok$j; } & W="$W $!"; }; done; for q in $W; do wait $q || true; done; done
for j in 0 1 2 3 4 5 6 7; do [ -f ok$j ] || { s "a parte $j falhou"; exit 1; }; done
for j in 0 1 2 3 4 5 6 7; do echo "file '$D/$F.part$j.mp4'"; done > l.txt; [ -f full_v.mp4 ] || ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy full_v.mp4
[ -f musica.wav ] || { s trilha; (cd "$V" && python3 score.py "$F" "$D/musica.wav"); }
[ -f mix.wav ] || { s mixagem; python3 "$V/mix.py" "$F" voz.wav musica.wav mix.wav "$PCT" | tee mix.json; }          # ~4 GB for 7 min: never together with the render
python3 "$V/tools/clarity.py" "$F" || true
DUR=$(python3 -c "import $F as m; print(m.DUR)" | tail -1); BR=$(python3 -c "print(int(min(6000, 95e6*8/$DUR/1000-192)))")
if [ ! -f final.mp4 ]; then s "encode final a ${BR}k"
  P="-c:v libx264 -preset medium -b:v ${BR}k -maxrate $((BR*35/10))k -bufsize $((BR*5))k -pix_fmt yuv420p"; X="-vf hqdn3d=2:2:8:8"
  ffmpeg -v error -y -i full_v.mp4 $X $P -pass 1 -an -f null /dev/null
  ffmpeg -v error -y -i full_v.mp4 -i mix.wav $X -map 0:v -map 1:a $P -pass 2 -c:a aac -b:a 192k -movflags +faststart -t "$DUR" tmp_final.mp4 && mv tmp_final.mp4 final.mp4
fi
s verificação; python3 "$V/tools/gate.py" "$F" final.mp4 mix.json; s pronto
