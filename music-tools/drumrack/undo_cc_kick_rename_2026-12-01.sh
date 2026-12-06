#!/bin/bash
# Undo 2026-12-01: CC tag added to 4 Digitakt Witch House kick copies
set -e
cd "$HOME/Desktop/SAMPLES MAC/Digitakt/Witch House/Kicks"
mv "Kick E 6 CC WH.wav" "Kick E 6 WH.wav"
mv "Kick A# 2 CC WH.wav" "Kick A# 2 WH.wav"
mv "Kick 11 CC WH.wav" "Kick 11 WH.wav"
mv "Kick B 15 CC WH.wav" "Kick B 15 WH.wav"
# Lkick / Vkick (added later on 2026-12-01), in both folders
for D in "$HOME/Desktop/SAMPLES MAC/Digitakt/Witch House/Kicks" "$HOME/Desktop/SAMPLES MAC/Digitakt MAC set 2026-12-01/MAC/Witch House/Kicks"; do
  mv "$D/Kick D# Lkick CC WH.wav" "$D/Kick D# Lkick WH.wav"
  mv "$D/Kick G# Vkick CC WH.wav" "$D/Kick G# Vkick WH.wav"
done
