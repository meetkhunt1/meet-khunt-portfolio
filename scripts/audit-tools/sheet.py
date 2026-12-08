import sys,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
slug=sys.argv[1]; im=Image.open(os.path.join(os.environ.get('AUDIT_SRC','/tmp/audits-src'),slug,'m_full.png'))
W=260; s=W/im.width; im=im.resize((W,int(im.height*s)))
colh=1500; n=-(-im.height//colh)
out=Image.new('RGB',(n*(W+10),colh),'white')
for i in range(n): out.paste(im.crop((0,i*colh,W,min((i+1)*colh,im.height))),(i*(W+10),0))
out.save(f'/tmp/sheet_{slug}.jpg',quality=70); print(n, im.height)
