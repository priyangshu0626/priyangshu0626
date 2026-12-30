from PIL import Image,ImageDraw,ImageFont
import math,os,json,urllib.request,re
from pathlib import Path
font=next(p for p in ['/System/Library/Fonts/Supplemental/Arial Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'] if Path(p).exists())
def drawtext(x,y,t,size,c='#fff8eb'):
    d.text((x,y),t,font=ImageFont.truetype(font,size),fill=c,anchor='lm')
def car(x,y,color,angle=0):
    layer=Image.new('RGBA',(54,34))
    g=ImageDraw.Draw(layer)
    for a in [8,35]:
        for b in [2,23]:
            g.rounded_rectangle((a,b,a+10,b+8),2,'#020406',outline='#697487')
    g.polygon([(4,13),(16,8),(30,8),(35,13),(49,15),(49,19),(35,21),(29,26),(16,26),(4,21)],fill=color)
    g.rectangle((2,5,6,29),color)
    g.rectangle((47,6,50,28),color)
    g.ellipse((21,12,32,22),'#09101c',outline='white')
    layer=layer.rotate(angle,expand=True)
    im.paste(layer,(round(x-layer.width/2),round(y-layer.height/2)),layer)
def frame(h):
    global im,d
    im=Image.new('RGB',(1100,h),'#0d1117')
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,1099,h-1),17,'#090f19',outline='#293647')
def export(name,frames):
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=70,loop=0,disposal=1)
if __name__=='__main__':
    html=urllib.request.urlopen('https://github.com/users/priyangshu0626/contributions').read().decode()
    days=sorted(re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"',html))[-371:]
    assert len(days)>=364
    frames=[]
    for k in range(154):
        frame(352)
        drawtext(34,55,'Priyangshu',54)
        drawtext(721,56,'@priyangshu0626',29,'#d3ff53')
        for i,(date,level) in enumerate(days):
            x,y=48+i//7*19,137+i%7*19
            if date.endswith('-01') and i//7<52:
                import calendar
                drawtext(x,110,calendar.month_abbr[int(date[5:7])],16,'#bac6d4')
            d.rounded_rectangle((x,y,x+14,y+14),3,['#19232e','#10452a','#14763c','#2db857','#7af587'][int(level)])
        for n,color in enumerate(['#ff553f','#55e4ff']):
            t=(k/154+n*.31)%1
            x=52+990*(1-abs(2*t-1))
            y=201+45*math.sin(6*math.pi*t+n)
            for j in range(1,10):
                a=(t-j/600)%1
                u=52+990*(1-abs(2*a-1))
                v=201+45*math.sin(6*math.pi*a+n)
                d.ellipse((u-3,v-3,u+3,v+3),color)
            car(x,y,color,math.degrees(math.atan2(-848*math.cos(6*math.pi*t+n),1980 if t<.5 else -1980)))
        drawtext(48,307,'GitHub contributions',25)
        drawtext(768,307,'Last 52 weeks',22,'#bac6d4')
        frames.append(im)
    export('race',frames)
