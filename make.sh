#!/bin/bash
# make.sh <story> long r1 r2 r3 : render in two halves, join
cd /home/claude/ink; S=$1; shift; export OMP_NUM_THREADS=1
for k in $@; do for i in 0 1; do python3 $S/film.py $k $i 2 2>>$S/err.txt & done; wait
 printf "file ${k}_0.mp4\nfile ${k}_1.mp4\n" > $S/$k.txt
 ffmpeg -loglevel error -y -f concat -i $S/$k.txt -i $S/$k.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $S/$k.mp4 && echo $k done $(date +%T) >> $S/log.txt
done
