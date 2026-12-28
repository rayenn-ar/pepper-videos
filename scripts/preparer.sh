#!/bin/bash
# preparer.sh DOSSIER : copie le moteur, installe three, récupère les voix. Relançable.
set -e; ICI=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; cp -n "$ICI"/../moteur/* "$1"/ || true; cd "$1"
[ -d node_modules/three ] || npm i three@0.170.0 --no-audit --no-fund --silent
pip install --break-system-packages -q kokoro-onnx soundfile librosa scipy opencv-python-headless 2>&1 | grep -v WARN || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || curl -sfL -o $f $B/$f; done
ls -la kokoro-v1.0.onnx voices-v1.0.bin; echo PRET
