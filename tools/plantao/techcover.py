"""Capa tecnológica para Lucro Zen etc.: fundo gerado no Gemini (sem texto) + título grande legível.
make(bg, out, kicker, line1, line2, foot='LUCRO ZEN')  ->  1280x720 JPG"""
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/inter/'
def font(w,s): return ImageFont.truetype(F+f'Inter-{w}.otf',s)
def make(bg,out,kicker,line1,line2,foot='LUCRO ZEN',W=1280,H=720,S=2):
    im=Image.open(bg).convert('RGB').resize((W*S,H*S),Image.LANCZOS)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    top=int(H*S*0.52)
    for y in range(top,H*S):  # degradê escuro na base
        a=int(235*((y-top)/(H*S-top))**0.8); d.line([(0,y),(W*S,y)],fill=(3,10,24,a))
    im=Image.alpha_composite(im.convert('RGBA'),ov); d=ImageDraw.Draw(im)
    kf=font('Bold',26*S); b=d.textbbox((0,0),kicker,font=kf); kw=b[2]-b[0]+44*S
    x0,y0=56*S,int(H*S*0.62)
    d.rounded_rectangle([x0,y0,x0+kw,y0+54*S],radius=10*S,fill=(4,18,38,230),outline=(255,214,64,255),width=2*S)
    d.text((x0+22*S,y0+10*S),kicker,font=kf,fill=(255,214,64))
    f1=font('Black',96*S); f2=font('ExtraBold',54*S); y=y0+74*S
    d.text((x0+4*S,y+4*S),line1,font=f1,fill=(0,0,0,150)); d.text((x0,y),line1,font=f1,fill=(255,255,255))
    y2=y+104*S
    d.text((x0,y2),line2,font=f2,fill=(80,230,170))
    ff=font('Bold',24*S); fb=d.textbbox((0,0),foot,font=ff)
    d.text((W*S-56*S-(fb[2]-fb[0]),H*S-52*S),foot,font=ff,fill=(150,200,235))
    im.convert('RGB').resize((W,H),Image.LANCZOS).save(out,quality=90)
