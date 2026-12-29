#!/bin/bash
# puts the engine in /home/claude/ink, installs packages, downloads the free voice model (about 1.2 GB, 1-2 minutes)
D=/home/claude/ink; mkdir -p $D/cache $D/models/cbturbo && cp -r "$(dirname "$0")"/* $D/ && cd $D/models/cbturbo
pip install --break-system-packages -q skia-python opencv-python-headless numpy scipy soundfile faster-whisper onnxruntime tokenizers
HF=https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX/resolve/main
for f in tokenizer.json onnx/embed_tokens.onnx onnx/embed_tokens.onnx_data onnx/language_model_q4.onnx onnx/language_model_q4.onnx_data onnx/conditional_decoder.onnx onnx/conditional_decoder.onnx_data; do b=$(basename $f); [ -s $b ] || curl -sfL --retry 4 -o $b $HF/$f || echo "MISSING $b"; done; ls -la
