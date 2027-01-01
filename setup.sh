#!/bin/bash
# puts the engine in /home/claude/ink, installs packages, downloads the free voice model (about 1.2 GB, 1-2 minutes)
D=/home/claude/ink; mkdir -p $D/cache $D/models/cbturbo && cp -r "$(dirname "$0")"/* $D/ && cd $D/models/cbturbo
pip install --break-system-packages -q skia-python opencv-python-headless numpy scipy soundfile faster-whisper onnxruntime tokenizers
HF=https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX/resolve/main
for f in tokenizer.json onnx/embed_tokens.onnx onnx/embed_tokens.onnx_data onnx/language_model_q4.onnx onnx/language_model_q4.onnx_data onnx/conditional_decoder.onnx onnx/conditional_decoder.onnx_data; do b=$(basename $f); [ -s $b ] || curl -sfL --retry 4 -o $b $HF/$f || echo "MISSING $b"; done; ls -la
# music for the beaver style
pip install --break-system-packages -q --no-deps tinysoundfont
[ -s /usr/share/sounds/sf2/TimGM6mb.sf2 ] || apt-get install -y timgm6mb-soundfont >/dev/null 2>&1 || (apt-get update >/dev/null 2>&1; apt-get install -y timgm6mb-soundfont >/dev/null 2>&1)
[ -s /usr/share/sounds/sf2/TimGM6mb.sf2 ] || echo "MISSING soundfont TimGM6mb.sf2"
