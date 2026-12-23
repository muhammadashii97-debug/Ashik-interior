# Beat-synced LUXE cut for the reference track (83.4 BPM, first beat 0.10 s, drop at beat 15 = 10.90 s)
import subprocess, os
S='/tmp/claude-0/s/842192937780/scratchpad/fh'; L=S+'/luxe'; O=S+'/luxbeat'; os.makedirs(O,exist_ok=True)
FM=S+'/../fonts/Montserrat.ttf'; FP=S+'/../fonts/Playfair.ttf'
P=0.7198; B=lambda k: 0.10+P*k
# (source, start, beats, move, transition INTO this shot (type, dur))
shots=[('clip_K12-luxe.mp4',0.1,2,'down',None),
 ('clip_K11-luxe.mp4',1.5,2,'in',('fade',0.15)),
 ('clip_K5-luxe.mp4',2.0,2,'left',('fade',0.15)),
 ('clip_K9-luxe.mp4',0.0,2,'in',('fade',0.15)),
 ('clip_K7-luxe.mp4',0.2,2,'up',('fade',0.15)),
 ('clip_K8-luxe.mp4',3.0,2,'right',('fade',0.15)),
 ('clip_L4-luxe.mp4',0.2,1,'in',('smoothleft',0.25)),
 ('clip_L3-luxe.mp4',0.1,1,'up',('fade',0.12)),
 ('clip_L2-luxe.mp4',0.1,1,'left',('fade',0.12)),
 ('clip_B1-luxe.mp4',0.8,2,'in',('fadewhite',0.2)),          # DROP
 ('H04-storage-bed-open-luxe.jpg',0,1,'in',('fade',0.06)),
 ('H05-storage-bed-angle2-luxe.jpg',0,1,'right',('fade',0.06)),
 ('clip_B3-luxe.mp4',0.2,1,'left',('fade',0.06)),
 ('H07-wardrobe-inside-luxe.jpg',0,2,'in',('wipeleft',0.2)),
 ('clip_T1b-luxe.mp4',0.2,2,'up',('smoothup',0.25)),
 ('clip_L1-luxe.mp4',2.0,2,'in',('fade',0.12)),
 ('clip_K11-luxe.mp4',6.0,1,'in',('fade',0.06)),
 ('clip_K9-luxe.mp4',0.2,1,'up',('fade',0.06)),
 ('H04-storage-bed-open-luxe.jpg',0,1,'out',('fade',0.06)),
 ('clip_B1-luxe.mp4',3.0,1,'in',('fade',0.06)),
 ('END',0,6,None,('fadeblack',0.35))]
cuts=[0.0]; k=0
for s in shots: k+=s[2]; cuts.append(B(k))
cuts[0]=0.0
def cam(mv,d):
    W,H=1156,2054; DX,DY=W-1080,H-1920
    return {'in':f"scale=w='trunc(1080*(1+0.07*t/{d})/2)*2':h='trunc(1920*(1+0.07*t/{d})/2)*2':eval=frame,crop=1080:1920",
     'out':f"scale=w='trunc(1080*(1.07-0.07*t/{d})/2)*2':h='trunc(1920*(1.07-0.07*t/{d})/2)*2':eval=frame,crop=1080:1920",
     'left':f"scale={W}:{H},crop=1080:1920:x='{DX}*(1-t/{d})':y={DY//2}",'right':f"scale={W}:{H},crop=1080:1920:x='{DX}*t/{d}':y={DY//2}",
     'up':f"scale={W}:{H},crop=1080:1920:x={DX//2}:y='{DY}*(1-t/{d})'",'down':f"scale={W}:{H},crop=1080:1920:x={DX//2}:y='{DY}*t/{d}'"}[mv]
jobs=[]; durs=[]
for i,(src,ss,nb,mv,tin) in enumerate(shots):
    tin_d = tin[1] if tin else 0
    tout_d = shots[i+1][4][1] if i+1<len(shots) else 0
    d = (cuts[i+1]-cuts[i]) + tin_d/2 + tout_d/2
    d = round(d,3); durs.append(d); out=f'{O}/s{i:02d}.mp4'
    if src=='END':
        vf=(f"drawtext=fontfile={FM}:text='F O R M A   S T U D I O':fontsize=44:fontcolor=0xF6EFE6:x=(w-tw)/2:y=880:alpha='min(1,max(0,(t-0.3)/0.7))',"
            f"drawbox=x=480:y=960:w=120:h=2:color=0xC9A46A@1:t=fill:enable='gte(t,0.7)',"
            f"drawtext=fontfile={FP}:text='Plan your space. Plan your home.':fontsize=40:fontcolor=0xC9A46A:x=(w-tw)/2:y=995:alpha='min(1,max(0,(t-1.0)/0.7))',"
            f"drawtext=fontfile={FM}:text='formastudio.site':fontsize=28:fontcolor=0xF6EFE6@0.8:x=(w-tw)/2:y=1080:alpha='min(1,max(0,(t-1.4)/0.7))',format=yuv420p")
        cmd=['ffmpeg','-nostdin','-v','error','-y','-f','lavfi','-i',f'color=c=0x1C140E:s=1080x1920:r=30:d={d}','-vf',vf,'-c:v','libx264','-crf','15',out]
    elif src.endswith('.jpg'):
        cmd=['ffmpeg','-nostdin','-v','error','-y','-loop','1','-t',str(d),'-framerate','30','-i',f'{L}/{src}','-vf',f'format=yuv420p,{cam(mv,d)},fps=30,format=yuv420p','-c:v','libx264','-crf','15','-preset','fast',out]
    else:
        fr=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',f'{L}/{src}']).decode()
        dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{L}/{src}']))
        slow=2.0
        if (dur-ss)*slow < d: slow=round(d/(dur-ss)+0.02,3)   # stretch short clips a little more
        pre='minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if fr.startswith('30') else ''
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-i',f'{L}/{src}','-vf',f'{pre}setpts={slow}*PTS,fps=30,{cam(mv,d)},format=yuv420p','-t',str(d),'-an','-c:v','libx264','-crf','15','-preset','fast',out]
    jobs.append(cmd)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(6) as ex: list(ex.map(subprocess.run, jobs))
# chain
parts=[]; cur='[0:v]'
for i in range(1,len(shots)):
    t,td=shots[i][4]; off=cuts[i]-td/2
    parts.append(f'{cur}[{i}:v]xfade=transition={t}:duration={td}:offset={off:.3f}[x{i}]'); cur=f'[x{i}]'
title=(f"drawtext=fontfile={FM}:text='L I V E D   I N':fontsize=58:fontcolor=white:shadowcolor=black@0.35:shadowy=3:x=(w-tw)/2:y=880:"
       f"alpha='if(lt(t,0.25),0,if(lt(t,0.75),(t-0.25)/0.5,if(lt(t,1.35),1,max(0,1-(t-1.35)/0.25))))'")
parts.append(f'{cur}{title},format=yuv420p[v]')
open(f'{O}/fc.txt','w').write(';'.join(parts))
ins=sum([['-i',f'{O}/s{i:02d}.mp4'] for i in range(len(shots))],[])
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*ins,'-filter_complex_script',f'{O}/fc.txt','-map','[v]','-t',f'{cuts[-1]:.3f}',
  '-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',f'{S}/Forma-LivedIn-LUXE-beat.mp4'],check=True)
print('cuts',[round(c,2) for c in cuts])
