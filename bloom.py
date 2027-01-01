import motion as m
from math import sin,cos,pi
frames=[]
for j in range(60):
    m.frame(190)
    m.drawtext(37,35,'HTML',21,'#ffa9ce')
    m.drawtext(35,91,'Bloom ↗',46)
    m.drawtext(37,148,'Plan tasks, run focus timers and grow a habit garden.',25)
    for x,y,r in [(777,110,20),(883,84,32),(991,110,20)]:
        m.d.line((x,y,x,166),'#59dec9',5)
        for k in range(8):
            a=k*pi/4+j*pi/120
            h=r*(.88+.12*sin(j*pi/30+x))
            u,v=x+h*cos(a),y+h*sin(a)
            m.d.ellipse((u-h*.57,v-h*.57,u+h*.57,v+h*.57),'#ffa9ce')
        m.d.ellipse((x-13,y-13,x+13,y+13),'#ffdc70')
    frames.append(m.im)
m.export('bloom-public',frames)
