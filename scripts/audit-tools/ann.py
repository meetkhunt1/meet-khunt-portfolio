from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
import sys
R=(238,33,36)
import os as _os
_FONTS=['/usr/share/fonts/opentype/inter/Inter-Bold.otf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']
_FP=next((p for p in _FONTS if _os.path.exists(p)),None)
F=lambda s: ImageFont.truetype(_FP, s) if _FP else ImageFont.load_default()
def label(d, xy, text, size, anchor_below=True):
    f=F(size); x,y=xy
    tw=d.textlength(text,font=f); pad=int(size*0.45)
    d.rounded_rectangle([x,y,x+tw+2*pad,y+size+2*pad], radius=int(size*0.35), fill=R)
    d.text((x+pad,y+pad*0.8), text, font=f, fill='white')
def box(d, rect, w=5): d.rounded_rectangle(rect, radius=10, outline=R, width=w)
def badge(d, xy, n, size):
    x,y=xy; r=size; d.ellipse([x-r,y-r,x+r,y+r], fill=R); f=F(int(r*1.2)); t=str(n)
    d.text((x-d.textlength(t,font=f)/2, y-r*0.72), t, font=f, fill='white')
def save(im, name, width=1200):
    im=im.convert('RGB')
    if im.width>width: im=im.resize((width, int(im.height*width/im.width)), Image.LANCZOS)
    im.save(name, 'JPEG', quality=78, optimize=True, progressive=True); print(name, im.size)
