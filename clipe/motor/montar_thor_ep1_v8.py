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
enc=['-an','-c:v','libx264','-preset','veryfast','-crf','20']
# 0-2.38 cachorro comendo grama (flagra): fundo borrado + primeiro plano
def abertura(src,ss,x0,x1,H2,out,D=1.19):
    fc=f"[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5[bg];[0:v]fps=30,scale=-2:{H2},crop=1080:ih:'{x0}+({x1}-{x0})*t/{D}':0[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1,format=yuv420p[v]"
    run(['ffmpeg','-y','-ss',str(ss),'-i',src,'-t',str(D),'-filter_complex',fc,'-map','[v]']+enc+[out])
abertura('/home/claude/work/c_12363703.mp4',23.3,740,780,1300,f'{B}/s_g1.mp4',0.9); segs.append('s_g1.mp4')
abertura('/home/claude/work/c_13002664.mp4',9.9,380,380,1200,f'{B}/s_g2.mp4',1.48); segs.append('s_g2.mp4')
# 2.38-5.05 Thor (HeyGen jardim), sincronizado: voz t -> hg 0.89+t
run(['ffmpeg','-y','-ss','3.27','-i',heygen,'-t','2.67','-vf',vf]+enc+[f'{B}/s_open.mp4']); segs.append('s_open.mp4')
cuts=[(5.05, 6.55, 9), (6.55, 8.15, 55), (8.15, 9.0, 37), (9.0, 9.9, 17), (9.9, 11.2, 63), (11.2, 12.3, 43), (12.3, 13.7, 26), (13.7, 15.4, 36), (15.4, 16.8, 11), (16.8, 17.9, 32), (17.9, 19.0, 62), (19.0, 20.78, 50), (20.78, 22.3, 13), (22.3, 23.8, 4), (23.8, 25.2, 15), (25.2, 26.5, 47), (26.5, 27.8, 31), (27.8, 29.2, 5), (29.2, 30.2, 21), (30.2, 31.15, 20), (31.15, 32.0, 36), (32.0, 32.8, 62)]
for k,(a,b,c) in enumerate(cuts):
    run(['ffmpeg','-y','-ss','0.3','-i',clip(c),'-t',f'{b-a:.3f}','-vf',vf]+enc+[f'{B}/s_{k:02d}.mp4']); segs.append(f's_{k:02d}.mp4')
open(f'{B}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
run(['ffmpeg','-y','-f','concat','-safe','0','-i',f'{B}/list.txt','-c','copy',f'{B}/base.mp4'])
# legendas (palavra a palavra em blocos de 1-3 palavras): inicio, fim, texto, destaque
caps=[(0.00,0.60,'ME PEGOU'),(0.60,1.32,'COMENDO GRAMA'),(1.32,2.20,'DE NOVO, NÉ?'),(2.38,3.02,'E JÁ ACHOU'),(3.02,4.00,'QUE EU TÔ DOENTE!'),
(4.24,5.00,'ERROU!'),(5.55,6.27,'ISSO ACONTECE'),(6.30,7.03,'POR PELO MENOS'),(7.03,8.30,'DOIS MOTIVOS,'),(8.37,9.00,'E O SEGUNDO'),(9.00,10.30,'É CULPA SUA!'),
(10.46,11.10,'UM:'),(11.14,11.80,'EU GOSTO,'),(11.82,12.20,'UÉ!'),(12.36,13.10,'DOIS:'),(13.14,13.80,'TÉDIO.'),
(13.90,14.60,'NINGUÉM BRINCOU'),(14.60,15.60,'COMIGO HOJE!'),(15.94,16.54,'MAS SE COMEÇAR'),(16.54,17.24,'DO NADA,'),(17.24,17.84,'OU EU'),
(17.84,18.80,'FICAR MOLINHO,'),(19.00,19.44,'AÍ É'),(19.44,20.50,'VETERINÁRIO, TÁ?'),
(20.78,21.50,'QUER O GUIA'),(21.50,22.05,'QUE ENSINA,'),(22.20,22.95,'PASSO A PASSO,'),(22.95,24.00,'A DESCOBRIR POR QUE'),(24.00,24.60,'SEU CACHORRO'),(24.60,25.20,'COME GRAMA'),(25.20,25.90,'E COMO FAZER'),(25.90,26.50,'ELE PARAR?'),
(26.80,27.60,'ME SEGUE E'),(27.60,27.92,'COMENTA'),(27.92,28.50,'GRAMA'),(28.58,29.40,'SÓ RECEBE'),(29.40,29.95,'QUEM ME SEGUE!'),(30.34,31.26,'E NO PRÓXIMO VÍDEO,'),(31.42,32.18,'EU VOU DEDURAR'),(32.18,32.80,'O GATO!'),
]
fx=ImageFont.truetype('/home/claude/tutorialpet/clipe/motor/fonte/Inter-ExtraBold.otf',104)
ov=[]
for k,(a,b,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=fx
    while d.textlength(t,font=f)>960: f=ImageFont.truetype(f.path,f.size-4)
    col=(255,221,0,255) if t in('GRAMA','O GATO!','QUEM ME SEGUE!') else (255,255,255,255)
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
# audio: voz (0-19.76) + 0.12 s + trecho final novo; musica baixinha
MUS='/home/claude/tutorialpet/biblioteca/musica/alex-morgan-upbeat-591314.mp3'
run(['ffmpeg','-y','-i','/home/claude/work/voz.mp3','-i','/home/claude/work/cta1.mp3','-i','/home/claude/work/meio.mp3','-filter_complex',
 '[0:a]atrim=0:5.55,asetpts=PTS-STARTPTS,afade=t=out:st=5.50:d=0.05[p1];[2:a]atrim=0:4.80,asetpts=PTS-STARTPTS,afade=t=out:st=4.70:d=0.10[p2];[0:a]atrim=9.45:19.76,asetpts=PTS-STARTPTS,afade=t=out:st=10.25:d=0.06[p3];[1:a]asetpts=PTS-STARTPTS,adelay=120|120[a1];[p1][p2][p3][a1]concat=n=4:v=0:a=1[v]','-map','[v]',f'{B}/voz_final.wav'])
run(['ffmpeg','-y','-i',f'{B}/voz_final.wav','-stream_loop','-1','-i',MUS,'-filter_complex',
 '[0:a]volume=1.0[v];[1:a]atrim=0:32.9,volume=0.07,afade=t=in:d=0.4,afade=t=out:st=31.6:d=1.2[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]','-map','[a]','-c:a','aac','-b:a','160k',f'{B}/audio.m4a'])
run(['ffmpeg','-y','-i',f'{B}/video_legendado.mp4','-i',f'{B}/audio.m4a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',out])
print('ok',out)
