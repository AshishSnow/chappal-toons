#!/bin/bash
# puts the engine in /home/claude/doc and installs what it needs
mkdir -p /home/claude/doc && cp -r "$(dirname "$0")"/* /home/claude/doc/ && cd /home/claude/doc
pip install --break-system-packages -q skia-python opencv-python-headless numpy scipy soundfile faster-whisper kokoro-onnx OpenEXR
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || curl -sL -o $f $U/$f; done
ls /usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf /usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
