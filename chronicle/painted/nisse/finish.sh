#!/bin/bash
# Join the recorded chunks and the song into the MP4s. Run from painted/nisse/: FONTS=<IM Fell ttf folder> bash finish.sh <chunks dir> <out dir>
set -e; C=$1; O=$2; mkdir -p $O
( for f in $(ls $C/k*/frames.mp4 | sort); do echo "file '$f'"; done ) > $O/concat.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i $O/concat.txt -c copy $O/picture.mp4
ENC="-c:v libx264 -preset slow -crf 19 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -r 30"
ffmpeg -loglevel error -y -i $O/picture.mp4 -i ../../../public/chronicle/levels/96-nisse.mp3 -map 0:v -map 1:a -vf "ass=NisseNillesFest.ass:fontsdir=$FONTS" $ENC -c:a aac -b:a 192k -shortest -movflags +faststart $O/NisseNillesFest.mp4
ffmpeg -loglevel error -y -i $O/picture.mp4 -i ../../../public/chronicle/levels/96-nisse.mp3 -map 0:v -map 1:a $ENC -c:a aac -b:a 192k -shortest -movflags +faststart $O/NisseNillesFest_uden_tekst.mp4
ls -la $O/*.mp4
