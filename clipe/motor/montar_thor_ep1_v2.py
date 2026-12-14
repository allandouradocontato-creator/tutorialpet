import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
B='/home/claude/work/build'
CL='/home/claude/tutorialpet/data/video_explicativo/clipes_pets/'
names={l.split()[0]:l.split()[1] for l in open('/home/claude/work/th/index.txt')}
heygen=sys.argv[1]; out=sys.argv[2]
def clip(i): return CL+names[str(i)]
# (inicio,fim,clipe)
cuts=[(5.05,6.40,9),(6.40,7.84,55),(7.84,9.00,37),(9.00,10.30,63),(10.30,11.40,43),(11.40,12.80,26),
      (12.80,14.50,36),(14.50,15.90,11),(15.90,17.00,32),(17.00,18.10,62),(18.10,19.40,50),(19.40,20.60,42),(20.60,22.10,40)]
vf=f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,format=yuv420p"
segs=[]
def run(a): subprocess.run(a,check=True,capture_output=True)
run(['ffmpeg','-y','-ss','0.89','-i',heygen,'-t','5.05','-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20',f'{B}/s_open.mp4']); segs.append('s_open.mp4')
for k,(a,b,c) in enumerate(cuts):
    run(['ffmpeg','-y','-ss','0.3','-i',clip(c),'-t',f'{b-a:.3f}','-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20',f'{B}/s_{k:02d}.mp4']); segs.append(f's_{k:02d}.mp4')
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',heygen],capture_output=True,text=True).stdout)
run(['ffmpeg','-y','-ss','5.94','-i',heygen,'-t','2.43','-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20',f'{B}/s_close.mp4']); segs.append('s_close.mp4')
open(f'{B}/list.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'{B}/list.txt','-c','copy',f'{B}/base.mp4'])
# legendas (palavra a palavra em blocos de 1-3 palavras): inicio, fim, texto, destaque
caps=[(0.00,0.60,'ME PEGOU'),(0.60,1.32,'COMENDO GRAMA'),(1.32,2.20,'DE NOVO, NÉ?'),(2.38,3.02,'E JÁ ACHOU'),(3.02,4.00,'QUE EU TÔ DOENTE!'),
(4.24,5.00,'ERROU!'),(5.70,6.36,'SÃO DOIS'),(6.36,7.20,'MOTIVOS'),(7.28,7.84,'E O SEGUNDO'),(7.84,9.20,'É CULPA SUA!'),
(9.56,10.20,'UM:'),(10.24,10.90,'EU GOSTO,'),(10.92,11.30,'UÉ!'),(11.46,12.20,'DOIS:'),(12.24,12.90,'TÉDIO.'),
(13.00,13.70,'NINGUÉM BRINCOU'),(13.70,14.70,'COMIGO HOJE!'),(15.04,15.64,'MAS SE COMEÇAR'),(15.64,16.34,'DO NADA,'),(16.34,16.94,'OU EU'),
(16.94,17.90,'FICAR MOLINHO,'),(18.10,18.54,'AÍ É'),(18.54,19.60,'VETERINÁRIO, TÁ?'),(19.88,20.22,'COMENTA'),(20.22,20.74,'GRAMA'),
(20.74,21.40,'QUE EU TE MANDO'),(21.42,22.05,'O GUIA!'),(22.15,22.85,'E ME SEGUE,'),(22.90,23.52,'QUE O PRÓXIMO'),(23.52,24.45,'É O GATO!')]
fx=ImageFont.truetype('/home/claude/tutorialpet/clipe/motor/fonte/Inter-ExtraBold.otf',104)
ov=[]
for k,(a,b,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=fx
    while d.textlength(t,font=f)>960: f=ImageFont.truetype(f.path,f.size-4)
    col=(255,221,0,255) if t in('GRAMA',) else (255,255,255,255)
    w=d.textlength(t,font=f); x=(W-w)/2; y=1330
    d.text((x,y),t,font=f,fill=col,stroke_width=10,stroke_fill=(0,0,0,255))
    p=f'{B}/cap_{k:02d}.png'; im.save(p); ov.append((a,b,p))
st=Image.open('/home/claude/tutorialpet/assets/carimbo_tutorialpet.png'); st=st.resize((int(st.width*0.9),int(st.height*0.9))); 
sp=f'{B}/stamp.png'; st.save(sp)
inputs=['-i',f'{B}/base.mp4','-i',sp]+sum([['-i',p] for _,_,p in ov],[])
fc="[0:v][1:v]overlay=50:210[v0];"
for k,(a,b,p) in enumerate(ov):
    fc+=f"[v{k}][{k+2}:v]overlay=0:0:enable='between(t,{a},{b})'[v{k+1}];"
fc=fc.rstrip(';')
run(['ffmpeg','-y']+inputs+['-filter_complex',fc,'-map',f'[v{len(ov)}]','-an','-c:v','libx264','-preset','veryfast','-crf','21',f'{B}/video_legendado.mp4'])
# audio: voz + musica baixinha
MUS='/home/claude/tutorialpet/biblioteca/musica/alex-morgan-upbeat-591314.mp3'
run(['ffmpeg','-y','-i','/home/claude/work/voz.mp3','-stream_loop','-1','-i',MUS,'-filter_complex',
 '[0:a]volume=1.0[v];[1:a]atrim=0:24.53,volume=0.07,afade=t=in:d=0.4,afade=t=out:st=23.3:d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]','-map','[a]','-t','24.53','-c:a','aac','-b:a','160k',f'{B}/audio.m4a'])
run(['ffmpeg','-y','-i',f'{B}/video_legendado.mp4','-i',f'{B}/audio.m4a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',out])
print('ok',out)
