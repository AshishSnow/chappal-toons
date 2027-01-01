#!/bin/bash
# bash make_one.sh <story> "<Name>.mp4"   (run in /home/claude/ink, after say.py)
cd /home/claude/ink/$1 && python3 audio.py && (python3 film.py video a.mp4 0 690 & python3 film.py video b.mp4 690 9999; wait)
printf "file 'a.mp4'\nfile 'b.mp4'\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$2" && ls -la "$2"
