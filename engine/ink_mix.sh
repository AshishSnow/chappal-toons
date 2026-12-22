#!/bin/bash
# ink_mix.sh ink_<slug>: raw mix -> exactly -14 LUFS without squeezing the dynamics -> out/<NAME>_audio.wav
L=$(ffmpeg -hide_banner -nostats -i out/$1_raw.wav -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | awk '{print $2}')
ffmpeg -v error -y -i out/$1_raw.wav -af "volume=$(python3 -c "print(-14-($L))")dB,alimiter=limit=0.84:level=0" -ar 48000 out/$1_audio.wav
ffmpeg -hide_banner -nostats -i out/$1_audio.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):" | tr '\n' ' '; echo
