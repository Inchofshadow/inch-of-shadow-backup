#!/bin/zsh
# Undo: put SWAM files back from the Trash to their original paths (needs admin).
# Run BEFORE emptying the Trash. Reads the manifest next to this script.
M="$(dirname "$0")/swam-removed-2026-12-04.txt"
while IFS= read -r p; do
  n="$(basename "$p")"
  if [ -e "$HOME/.Trash/$n" ]; then sudo mv "$HOME/.Trash/$n" "$p" && echo "restored $p"; else echo "NOT IN TRASH: $n"; fi
done < "$M"
