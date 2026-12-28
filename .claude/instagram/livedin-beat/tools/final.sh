cd /tmp/claude-0/s/842192937780/scratchpad
menv/bin/python beat/tools/cut.py render || exit 1
C="-c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart"
ffmpeg -nostdin -v error -y -f concat -safe 0 -i beat/segs.txt -i beat/track.wav -map 0:v -map 1:a $C -c:a aac -b:a 256k -ar 48000 -af loudnorm=I=-13:TP=-1.2:LRA=7 -shortest beat/Forma-LivedIn-BEAT.mp4
ffmpeg -nostdin -v error -y -i beat/Forma-LivedIn-BEAT.mp4 -c copy -an -movflags +faststart beat/Forma-LivedIn-BEAT-no-music.mp4
echo DONE
