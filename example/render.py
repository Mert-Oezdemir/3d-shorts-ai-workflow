"""Offline, original stylized mechanical animation, no paid API."""
import argparse, math, subprocess
from PIL import Image, ImageDraw, ImageFont
p=argparse.ArgumentParser(); p.add_argument('--output',default='demo.mp4'); p.add_argument('--seconds',type=int,default=5); p.add_argument('--width',type=int,default=1080); a=p.parse_args()
if a.width < 160 or a.width % 2 or a.seconds < 1: p.error('Use an even width >=160 and seconds >=1')
w=a.width; h=round(w*16/9/2)*2; fps=30
proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',a.output],stdin=subprocess.PIPE)
font=ImageFont.load_default(size=max(12,w//23))
def gear(draw,cx,cy,r,n,angle,color):
    for depth in (0.10,0):
        pts=[]
        for k in range(n*4):
            t=angle+2*math.pi*k/(n*4); rr=r*(1 if k%4 in (1,2) else .83)
            pts.append((cx+rr*math.cos(t),cy+rr*.74*math.sin(t)+r*depth))
        draw.polygon(pts,fill=color if depth==0 else (36,55,72),outline=(170,202,214))
    draw.ellipse((cx-r*.23,cy-r*.17,cx+r*.23,cy+r*.17),fill=(14,24,38),outline=(190,210,220),width=max(1,w//300))
try:
    for i in range(a.seconds*fps):
        t=i/fps; im=Image.new('RGB',(w,h),(14,24,38)); d=ImageDraw.Draw(im)
        d.text((w/2,h*.19),'HOW GEARS WORK',font=font,anchor='mm',fill='white')
        gear(d,w*.33,h*.48,w*.22,16,t*1.5,(58,156,182))
        gear(d,w*.67,h*.48,w*.16,12,-t*2+math.pi/12,(231,159,71))
        d.text((w/2,h*.72),'Opposite rotation',font=font,anchor='mm',fill='white')
        d.rectangle((w*.12,h*.85,w*.88,h*.86),fill=(38,55,68)); d.rectangle((w*.12,h*.85,w*(.12+.76*(i+1)/(a.seconds*fps)),h*.86),fill=(58,156,182))
        proc.stdin.write(im.tobytes())
finally:
    proc.stdin.close(); code=proc.wait()
if code: raise SystemExit(code)
