import motion as m
from math import sin,cos,pi
from build import projects
for i,(slug,name,lang,desc,c,_) in enumerate(projects+[('seat','Seat Planner','JAVASCRIPT','Rotate five people through 120 seat arrangements.','#be9aff',''),('genz','Bridgify','REACT / TYPESCRIPT','Translate between Gen Z slang and office English.','#59dec9','')]):
 frames=[]
 for j in range(60):
    m.frame(190)
    d=m.d
    t=j*pi/30
    m.drawtext(37,35,lang,21,c)
    m.drawtext(35,91,name+' ↗',46)
    m.drawtext(37,148,desc,25)
    if i==0:
        d.rounded_rectangle((720,41,1030,149),54,outline='#526375',width=13)
        a=2*pi*j/60
        x=875+100*cos(a)+54*cos(a)
        y=95+54*sin(a)
        m.car(x,y,c,-__import__('math').degrees(__import__('math').atan2(54*cos(a),-154*sin(a))))
    if i==1:
        for k in range(3):
            x=735+k*100
            y=40+23*sin(t+2*k)
            d.rounded_rectangle((x,y,x+80,y+111),12,c)
            d.polygon([(x+30,y+38),(x+30,y+74),(x+56,y+56)],'#101423')
    if i==2:
        for k in range(24):
            x=713+k*14
            h=10+53*(.5+.5*sin(t*2+k*.52))**2
            d.rounded_rectangle((x,95-h,x+8,95+h),4,c)
    if i==3:
        for k in range(5):
            a=t+k*2*pi/5
            x,y=866+119*cos(a),95+62*sin(a)
            d.ellipse((x-22,y-22,x+22,y+22),c)
            d.text((x,y),str(k+1),fill='#101423',anchor='mm',font=m.ImageFont.truetype(m.font,22))
    if i==4:
        for k,word in enumerate(['Let’s sync.','Let’s talk.']):
            x,y=728+114*k,39+61*k+14*sin(t+k*3)
            d.rounded_rectangle((x,y,x+190,y+52),18,['#303e55','#19534f'][k])
            m.drawtext(x+21,y+25,word,24)
    frames.append(m.im)
 m.export(slug,frames)
