from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json
def font(size, bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif'+('-Bold' if bold else '')+'.ttf',size)
def wrap(draw,text,f,width):
    lines=[]; line=''
    for word in text.split():
        trial=(line+' '+word).strip()
        if draw.textlength(trial,font=f)>width and line:
            lines.append(line); line=word
        else: line=trial
    return '\n'.join(lines+[line])
for source in sorted(Path('campaigns').glob('*.json')):
    data=json.loads(source.read_text())
    for platform,h in [('tiktok',1920),('linkedin',1350)]:
        out=Path('assets')/source.stem/platform; out.mkdir(parents=True,exist_ok=True)
        pages=[]
        for i,slide in enumerate(data['slides'],1):
            im=Image.new('RGB',(1080,h),'#191b1d'); d=ImageDraw.Draw(im)
            d.rectangle((90,110,990,116),fill='#c9a66b')
            d.text((90,155), 'COLLINS UTOR  /  SOFTWARE ENGINEER',font=font(27),fill='#c9a66b')
            title=wrap(d,slide['title'],font(70,True),870)
            d.multiline_text((90,330),title,font=font(70,True),fill='#f6f0e5',spacing=18)
            bottom=d.multiline_textbbox((90,330),title,font=font(70,True),spacing=18)[3]
            body=wrap(d,slide['body'],font(42),870)
            d.multiline_text((90,bottom+65),body,font=font(42),fill='#e3dcd0',spacing=20)
            d.line((90,h-190,990,h-190),fill='#c9a66b',width=3)
            d.text((90,h-145),f'{i:02d} / {len(data["slides"]):02d}',font=font(30),fill='#c9a66b')
            d.text((650,h-145),'SOFTWARE ENGINEERING',font=font(23),fill='#f6f0e5')
            im.save(out/f'slide-{i:02d}.jpg',quality=95,subsampling=0)
            pages.append(im)
        if platform=='linkedin':
            pages[0].save(out/'carousel.pdf',save_all=True,append_images=pages[1:],resolution=144)
