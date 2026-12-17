from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
r=Path(__file__).resolve().parents[1]
out=r/'reports/visual-comparison';out.mkdir(exist_ok=True)
for name,reference,implementation in [('desktop','desktop-hero.jpg','desktop-final.jpg'),('mobile','mobile-hero.jpg','mobile-final.jpg'),('collection','desktop-collection.jpg','desktop-collection.jpg')]:
    a=Image.open(r/'reference/screenshots'/reference).convert('RGB')
    b=Image.open(r/'reports/screenshots'/implementation).convert('RGB')
    width=620 if name!='mobile' else 390
    a=ImageOps.contain(a,(width,1000));b=ImageOps.contain(b,(width,1000))
    canvas=Image.new('RGB',(width*2+30,max(a.height,b.height)+55),'#eae6de')
    d=ImageDraw.Draw(canvas);d.text((10,12),'TYSHA reference - inspection only',fill='#111110');d.text((width+20,12),'Prakash Dealers - independent adaptation',fill='#111110')
    canvas.paste(a,(0,45));canvas.paste(b,(width+30,45));canvas.save(out/f'{name}.jpg',quality=90)
print('Saved 3 reference/implementation comparison sheets.')
