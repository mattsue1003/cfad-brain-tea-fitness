import re,qrcode,qrcode.image.svg,io
s=open('src.html',encoding='utf-8').read()
def qr(m):
    img=qrcode.make(m.group(1),image_factory=qrcode.image.svg.SvgPathImage,border=1)
    b=io.BytesIO();img.save(b);x=b.getvalue().decode()
    x=re.sub(r'<\?xml[^>]*>\s*','',x)
    x=re.sub(r'width="[^"]*"\s*height="[^"]*"','',x,count=1)
    return x
s=re.sub(r'\{\{QR:([^}]+)\}\}',qr,s)
open('index.html','w',encoding='utf-8').write(s)
print('ok',len(s))
