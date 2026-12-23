#!/bin/bash
# render_lux.sh CODE -> luxe/clip_CODE-luxe.mp4  (stronger stabilisation, no vignette, soft bloom)
S=/tmp/claude-0/s/842192937780/scratchpad/fh; c=$1; mkdir -p $S/luxe $S/lutx
f=$(ls $S/final/clip_$c.mp4 $S/final/clip_$c-clean.mp4 2>/dev/null | head -1)
/tmp/claude-0/s/842192937780/scratchpad/menv/bin/python /tmp/claude-0/s/842192937780/scratchpad/tools/grade_lux.py $f $S/lutx/$c.cube > $S/lutx/$c.json
PRE=""; STAB=""; GEO=""
case $c in K1|K2|K2b|K3|K6|K7|K8|K11) GEO="scale=1080:-2:flags=lanczos,crop=1080:1920:0:310,";; K4) GEO="scale=1080:-2:flags=lanczos,crop=1080:1920:0:150,";; K5) GEO="scale=1080:-2:flags=lanczos,crop=1080:1920:0:200,";; B2) GEO="crop=608:1080:'min(iw-608,180+t*210)':0,scale=1080:1920:flags=lanczos,";; esac
case $c in K1|K2|K2b|K3|K4|K5|K6|K7|K8|K11|K12|K9) ;; *) PRE="hqdn3d=2:2:5:5,";; esac
case $c in K9|K12) ;; *)
  ffmpeg -nostdin -v error -y -i $f -vf vidstabdetect=shakiness=8:accuracy=15:result=$S/lutx/$c.trf -f null - && STAB="vidstabtransform=input=$S/lutx/$c.trf:smoothing=30:optzoom=1:interpol=bicubic,";;
esac
ffmpeg -nostdin -v error -y -i $f -filter_complex "[0:v]${STAB}${PRE}${GEO}scale=1080:1920:flags=lanczos,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb48le,lut3d=$S/lutx/$c.cube:interp=tetrahedral,format=gbrp,split[a][b];[b]gblur=sigma=30,curves=all='0/0 0.7/0.15 1/1'[gl];[a][gl]blend=all_mode=screen:all_opacity=0.16,unsharp=5:5:0.3,scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p[v]" -map "[v]" -an \
  -c:v libx264 -crf 15 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart $S/luxe/clip_$c-luxe.mp4 && echo "$c done"
