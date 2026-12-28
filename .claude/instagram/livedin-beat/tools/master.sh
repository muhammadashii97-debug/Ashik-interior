#!/bin/bash
# graded master, 1080 wide, FULL height kept (room for virtual camera moves)
S=/tmp/claude-0/s/842192937780/scratchpad; c=$1; f=$(ls $S/fh/final/clip_$c.mp4 $S/fh/final/clip_$c-clean.mp4 2>/dev/null|head -1)
$S/menv/bin/python $S/beat/tools/grade_clean.py $f $S/beat/lut/$c.cube
ST=""; DN=""; GEO="scale=1080:-2:flags=lanczos,"
case $c in L*|B*|T1b|K10) ffmpeg -nostdin -v error -y -i $f -vf vidstabdetect=shakiness=7:accuracy=15:result=$S/beat/lut/$c.trf -f null -; ST="vidstabtransform=input=$S/beat/lut/$c.trf:smoothing=20:optzoom=1:interpol=bicubic,"; DN="hqdn3d=2:2:5:5,";; esac
ffmpeg -nostdin -v error -y -i $f -vf "${ST}${DN}${GEO}scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb48le,lut3d=$S/beat/lut/$c.cube:interp=tetrahedral,format=rgb24,unsharp=5:5:0.6,scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p" -an -c:v libx264 -crf 10 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 $S/beat/m/$c.mp4
