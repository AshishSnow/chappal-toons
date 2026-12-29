#!/bin/bash
# make.sh <story> : renders long.mp4 + r1..r3.mp4
cd /home/claude/doc; S=$1; shift
python3 $S/film.py covers 2>/dev/null
for k in ${@:-long r1 r2 r3}; do
 for i in 0 1; do python3 $S/film.py $k $i 2 2>>$S/err.txt & done; wait
 printf "file ${k}_0.mp4\nfile ${k}_1.mp4\n" > $S/$k.txt
 ffmpeg -loglevel error -y -f concat -i $S/$k.txt -i $S/$k.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $S/$k.mp4 && echo $k done $(date +%T) >> $S/log.txt
done
