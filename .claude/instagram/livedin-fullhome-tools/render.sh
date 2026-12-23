#!/bin/bash
# render.sh CODE  -> graded/clip_CODE-graded.mp4
S=/tmp/claude-0/s/842192937780/scratchpad/fh; c=$1
f=$(ls $S/final/clip_$c.mp4 $S/final/clip_$c-clean.mp4 2>/dev/null | head -1)
/tmp/claude-0/s/842192937780/scratchpad/menv/bin/python /tmp/claude-0/s/842192937780/scratchpad/tools/grade.py $f $S/lut/$c.cube > $S/lut/$c.json
PRE=""; STAB=""
case $c in K1|K2|K2b|K3|K4|K5|K6|K7|K8|K11|K12|K9) ;; *) PRE="hqdn3d=1.5:1.5:4:4,";; esac
case $c in L1|L2|L3|L4|B1|B2|B3|T1b|K10)
  ffmpeg -nostdin -v error -y -i $f -vf vidstabdetect=shakiness=6:accuracy=12:result=$S/lut/$c.trf -f null - && STAB="vidstabtransform=input=$S/lut/$c.trf:smoothing=12:optzoom=1:interpol=bicubic,";;
esac
ffmpeg -nostdin -v error -y -i $f -vf "${STAB}${PRE}scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb48le,lut3d=$S/lut/$c.cube:interp=tetrahedral,format=rgb24,unsharp=13:13:0.3,unsharp=5:5:0.4,vignette=PI/6,scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p" \
  -c:v libx264 -crf 14 -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a copy -movflags +faststart $S/graded/clip_$c-graded.mp4 && echo "$c done $(cat $S/lut/$c.json)"
