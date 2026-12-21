#!/bin/bash
# Everything a clean session needs to make a film, once per session (~3 min). Prints the VSCO folder to export.
set -e
python3 -c "import skia, cv2, scipy, soundfile, pocketsphinx" 2>/dev/null || pip install -q --break-system-packages skia-python opencv-python-headless scipy soundfile pocketsphinx pillow
V=${VSCO:-$HOME/vsco}
if [ ! -f "$V/ok" ]; then rm -rf "$V"; git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/sgossner/VSCO-2-CE.git "$V"
  git -C "$V" sparse-checkout set --no-cone '/Strings/Cello Section/susvib/' '/Strings/Cello Section/spic/' '/Strings/Cello Section/trem/' '/Strings/Solo Contrabass/SusVib/' '/Strings/Solo Contrabass/Pizz/' '/Strings/Viola Section/susvib/' '/Strings/Violin Section/susVib/' '/Percussion/Timpani/' '/Keys/Upright Nr1/' '/Strings/Harp/' '/Strings/Solo Violin/Arco Vib/' '/LICENSE'
  git -C "$V" checkout -q; touch "$V/ok"; fi
[ -d "$V/Strings/Harp" ] || git -C "$V" sparse-checkout add '/Strings/Harp/' '/Strings/Solo Violin/Arco Vib/'          # harp and solo violin (f08 on)
cd "$(dirname "$0")/.." && python3 sheet.py _modelo /tmp/_modelo.png 3,9 2 .2 2>/dev/null && echo "pronto · export VSCO=$V"
