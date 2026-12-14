import subprocess, sys, json, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
R='/home/claude/tutorialpet/'
CL=R+'data/video_explicativo/clipes_pets/'
names={l.split()[0]:l.split()[1] for l in open('/home/claude/work/th/index.txt')}
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]
B=cfg['build']; os.makedirs(B,exist_ok=True)
def run(a): subprocess.run(a,check=True,capture_output=True)
def dims(p):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height:format=duration','-of','json',p],capture_output=True,text=True)
    j=json.loads(r.stdout);return j['streams'][0]['width'],j['streams'][0]['height'],float(j['format']['duration'])
enc=['-an','-c:v','libx264','-preset','veryfast','-crf','20']
bounds=cfg['bounds']; segs=[]
for k,(src,ss) in enumerate(cfg['cuts']):
    d=bounds[k+1]-bounds[k]
    p=src if src.startswith('/') else CL+names[src]
    w,h,dur=dims(p); ss=min(ss,max(0,dur-d-0.05))
    if w>h:
        fc=f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5[bg];[0:v]fps=30,scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1,format=yuv420p[v]"
        run(['ffmpeg','-y','-ss',str(ss),'-i',p,'-t',f'{d:.3f}','-filter_complex',fc,'-map','[v]']+enc+[f'{B}/s{k:02d}.mp4'])
    else:
        run(['ffmpeg','-y','-ss',str(ss),'-i',p,'-t',f'{d:.3f}','-vf',f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,format=yuv420p"]+enc+[f'{B}/s{k:02d}.mp4'])
    segs.append(f's{k:02d}.mp4')
open(f'{B}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'{B}/list.txt','-c','copy',f'{B}/base.mp4'])
fx=ImageFont.truetype(R+'clipe/motor/fonte/Inter-ExtraBold.otf',104)
ov=[]
for k,(a,b,t) in enumerate(cfg['caps']):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=fx
    while d.textlength(t,font=f)>960: f=ImageFont.truetype(f.path,f.size-4)
    col=(255,221,0,255) if t in cfg['yellow'] else (255,255,255,255)
    w=d.textlength(t,font=f); d.text(((W-w)/2,1330),t,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0,255))
    p=f'{B}/cap_{k:02d}.png'; im.save(p); ov.append((a,b,p))
st=Image.open(R+'assets/carimbo_tutorialpet.png'); st=st.resize((int(st.width*0.9),int(st.height*0.9))); sp=f'{B}/stamp.png'; st.save(sp)
# selo Thor: rosto circular
th=Image.open(R+'data/vsl/filme/fichas/thor_frente.png').convert('RGB').crop((95,235,415,555)).resize((230,230))
mask=Image.new('L',(230,230),0); ImageDraw.Draw(mask).ellipse((0,0,229,229),fill=255)
badge=Image.new('RGBA',(250,250),(0,0,0,0)); bd=ImageDraw.Draw(badge); bd.ellipse((0,0,249,249),fill=(255,255,255,255)); badge.paste(th,(10,10),mask); bp=f'{B}/thor.png'; badge.save(bp)
inputs=['-i',f'{B}/base.mp4','-i',sp,'-i',bp]+sum([['-i',p] for _,_,p in ov],[])
fc="[0:v][1:v]overlay=50:210[v0];[v0][2:v]overlay=800:1030[w0];"
for k,(a,b,p) in enumerate(ov):
    fc+=f"[w{k}][{k+3}:v]overlay=0:0:enable='between(t,{a},{b})'[w{k+1}];"
fc=fc.rstrip(';')
run(['ffmpeg','-y']+inputs+['-filter_complex',fc,'-map',f'[w{len(ov)}]','-an','-c:v','libx264','-preset','veryfast','-crf','21',f'{B}/video_legendado.mp4'])
T=bounds[-1]
MUS=R+'biblioteca/musica/alex-morgan-upbeat-591314.mp3'
run(['ffmpeg','-y','-i',cfg['voz'],'-stream_loop','-1','-i',MUS,'-filter_complex',f'[0:a]apad=pad_dur={T},volume=1.0[v];[1:a]atrim=0:{T},volume=0.07,afade=t=in:d=0.4,afade=t=out:st={T-1.2}:d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]','-map','[a]','-t',str(T),'-c:a','aac','-b:a','160k',f'{B}/audio.m4a'])
run(['ffmpeg','-y','-i',f'{B}/video_legendado.mp4','-i',f'{B}/audio.m4a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',out])
print('ok',out)
