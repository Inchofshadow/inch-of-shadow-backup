#!/bin/bash
# Undo 2026-11-30: move Bedroom Drummer TCI folder back to Downloads
set -e
mv "$HOME/Documents/Slate Digital Trigger 2 VST/Trigger2Library/Bedroom Drummer" "$HOME/Downloads/TCI Bedroom Drummer Files"
echo restored
