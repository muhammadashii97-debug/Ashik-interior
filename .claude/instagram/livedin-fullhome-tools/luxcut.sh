#!/bin/bash
# Build a ~22 s luxury-minimal sample from fh/luxe
S=/tmp/claude-0/s/842192937780/scratchpad/fh; L=$S/luxe; O=$S/luxcut; mkdir -p $O; FM=$S/../fonts/Montserrat.ttf; FP=$S/../fonts/Playfair.ttf
# seg N src start dur move  (move: in|out|left|right|up|down)
seg(){ n=$1; src=$2; ss=$3; d=$4; mv=$5; Z=1.07
  W=1156; H=2054; DX=$((W-1080)); DY=$((H-1920))
  case $mv in
    in)    CAM="scale=w='trunc(1080*(1+0.07*t/$d)/2)*2':h='trunc(1920*(1+0.07*t/$d)/2)*2':eval=frame,crop=1080:1920";;
    out)   CAM="scale=w='trunc(1080*(1.07-0.07*t/$d)/2)*2':h='trunc(1920*(1.07-0.07*t/$d)/2)*2':eval=frame,crop=1080:1920";;
    left)  CAM="scale=$W:$H,crop=1080:1920:x='$DX*(1-t/$d)':y=$((DY/2))";;
    right) CAM="scale=$W:$H,crop=1080:1920:x='$DX*t/$d':y=$((DY/2))";;
    up)    CAM="scale=$W:$H,crop=1080:1920:x=$((DX/2)):y='$DY*(1-t/$d)'";;
    down)  CAM="scale=$W:$H,crop=1080:1920:x=$((DX/2)):y='$DY*t/$d'";;
  esac
  if [[ $src == *.jpg ]]; then
    ffmpeg -nostdin -v error -y -loop 1 -t $d -framerate 30 -i $L/$src -vf "format=yuv420p,$CAM,fps=30,format=yuv420p" -c:v libx264 -crf 15 -preset fast $O/s$n.mp4
  else
    fr=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 $L/$src)
    if [[ $fr == 30* ]]; then SLOW="minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"; else SLOW=""; fi
    ffmpeg -nostdin -v error -y -ss $ss -t $(python3 -c "print($d/2+0.05)") -i $L/$src -vf "${SLOW}setpts=2*PTS,fps=30,$CAM,format=yuv420p" -t $d -an -c:v libx264 -crf 15 -preset fast $O/s$n.mp4
  fi; }
seg 01 clip_K12-luxe.mp4 0.1 1.8 down &
seg 02 clip_K11-luxe.mp4 1.5 1.4 in &
seg 03 clip_K5-luxe.mp4 2.0 1.4 left &
seg 04 clip_K9-luxe.mp4 0.0 1.2 in &
seg 05 clip_K7-luxe.mp4 0.3 1.2 up &
seg 06 clip_K8-luxe.mp4 3.0 1.3 right &
wait
seg 07 clip_L4-luxe.mp4 0.2 1.3 in &
seg 08 clip_L3-luxe.mp4 0.1 1.2 up &
seg 09 clip_L2-luxe.mp4 0.1 1.2 left &
seg 10 clip_L1-luxe.mp4 2.0 1.4 in &
seg 11 clip_B1-luxe.mp4 1.0 1.5 down &
seg 12 H04-storage-bed-open-luxe.jpg 0 1.3 in &
wait
seg 13 H05-storage-bed-angle2-luxe.jpg 0 1.0 right &
seg 14 clip_B3-luxe.mp4 0.2 1.3 left &
seg 15 H07-wardrobe-inside-luxe.jpg 0 1.3 in &
seg 16 clip_T1b-luxe.mp4 0.2 1.4 up &
wait
# end card: deep brown, spaced title
ffmpeg -nostdin -v error -y -f lavfi -i "color=c=0x1C140E:s=1080x1920:r=30:d=2.4" -vf "drawtext=fontfile=$FM:text='F O R M A   S T U D I O':fontsize=44:fontcolor=0xF6EFE6:x=(w-tw)/2:y=880:alpha='min(1,max(0,(t-0.2)/0.6))',drawbox=x=480:y=960:w=120:h=2:color=0xC9A46A@1:t=fill:enable='gte(t,0.5)',drawtext=fontfile=$FP:text='Plan your space. Plan your home.':fontsize=40:fontcolor=0xC9A46A:x=(w-tw)/2:y=995:alpha='min(1,max(0,(t-0.8)/0.6))',drawtext=fontfile=$FM:text='formastudio.site':fontsize=28:fontcolor=0xF6EFE6@0.8:x=(w-tw)/2:y=1080:alpha='min(1,max(0,(t-1.1)/0.6))',format=yuv420p" -c:v libx264 -crf 15 $O/s17.mp4
