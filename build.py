from pathlib import Path
import json, urllib.request, os
def save(name,height,body):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}">
    <style>text{{font-family:Arial,sans-serif;fill:#fff8eb}}.label{{font-family:monospace;letter-spacing:1px;fill:currentColor}}@media(prefers-reduced-motion:no-preference){{
    .trace{{animation:race 4s linear infinite}}@keyframes race{{to{{stroke-dashoffset:-600}}}}
    .float{{animation:lift 3s ease-in-out infinite alternate}}@keyframes lift{{to{{transform:translateY(-20px)}}}}
    .bar{{animation:grow 2s ease-in-out infinite alternate;transform-origin:center;transform-box:fill-box}}@keyframes grow{{to{{transform:scaleY(.45)}}}}
    }}</style>
    <rect width="1100" height="{height}" rx="18" fill="#090f19"/>{body}</svg>'''
    Path(name+'.svg').write_text(svg)
projects=[
('f1-analytics-os','F1 Analytics OS','TYPESCRIPT   /   NEXT.JS','Explore race telemetry and compare laps.','#d3ff53','''<path id="track" d="M750 116 Q710 85 775 60 L980 30 Q1050 30 1010 79 L950 135 Q922 154 898 117 T829 104 Q785 145 750 116Z" fill="none" stroke="currentColor" opacity=".4" stroke-width="12"/><use href="#track" class="trace" stroke="currentColor" fill="none" stroke-width="7" stroke-dasharray="60 540" pathLength="600"/>'''),
('reelshelf','ReelShelf','JAVASCRIPT','Search saved reels by movie, recipe or site.','#be9aff',''.join(f'<g transform="translate({745+i*95} 40)"><g class="float" style="animation-delay:-{i}s"><rect width="79" height="110" rx="12" fill="currentColor" opacity="{.35+.3*i}"/><path d="M31 40l24 15-24 15Z" fill="#090f19"/></g></g>' for i in range(3))),
('f1-tracker','F1 Tracker','PYTHON   /   FASTF1','Track Formula 1 data with Python.','#59dec9',''.join(f'<rect class="bar" style="animation-delay:-{i*.32}s" x="{730+i*22}" y="{90-h}" width="14" height="{2*h}" rx="6" fill="currentColor"/>' for i,h in enumerate([8,21,15,39,55,28,16,31,62,43,23,35,18,11])))]
stack=['TypeScript','JavaScript','Python','React','Next.js','Flask','pandas','NumPy','SciPy','Matplotlib','FastF1','Git']
req=urllib.request.Request('https://api.github.com/users/priyangshu0626/repos?per_page=100&type=owner')
if os.getenv('GH_TOKEN'):
    req.add_header('Authorization','Bearer '+os.environ['GH_TOKEN'])
repos=json.load(urllib.request.urlopen(req))
from collections import Counter
from datetime import datetime, timezone
from html import escape
from urllib.parse import quote

def label(x,y,content,color='#d3ff53',size=20):
    return f'<text class="label" color="{color}" x="{x}" y="{y}" font-size="{size}">{escape(content)}</text>'

def title(x,y,content,size=32):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="bold">{escape(content)}</text>'

def rule(y):
    return f'<path d="M38 {y}H1062" stroke="#344352"/>'

profile='https://github.com/priyangshu0626'
blocks=[]
def image(slug,alt,url=None):
    tag=f'<img src="{slug}.svg" width="100%" alt="{escape(alt,quote=True)}">'
    blocks.append(f'<a href="{url}">{tag}</a>' if url else tag)

image('grid','Priyangshu · Finance, data and software')
image('pass','I study financial risk and SME IPOs. I build tools for F1 telemetry and saved reels.')
def heading(slug,name,detail):
    save(slug,100,title(34,65,name,44)+label(740,60,detail))
    image(slug,name)

heading('garage','Selected projects','SOURCE CODE   ↗')
for slug,name,lang,desc,color,art in projects:
    save(slug,188,label(38,43,lang,color)+title(36,103,name+' ↗',48)+
         f'<text x="38" y="151" font-size="27">{desc}</text>'+art)
    image(slug,name+' · '+desc,profile+'/'+slug)
for slug,name,lang,desc,art in [
    ('seat','Seat Planner','JAVASCRIPT','Rotate five people through 120 seat arrangements.',
     ''.join(f'<circle cx="{850+int(66*__import__("math").cos(i*1.257))}" cy="{94+int(66*__import__("math").sin(i*1.257))}" r="19" fill="#be9aff" opacity="{1-i*.15}"/>' for i in range(5))),
    ('genz','Bridgify','REACT / TYPESCRIPT','Translate between Gen Z slang and office English.',
     '<g class="float"><rect x="728" y="56" width="196" height="57" rx="22" fill="#253643"/><text x="752" y="92" font-size="25">Let’s sync.</text><rect x="855" y="105" width="181" height="54" rx="22" fill="#245652"/><text x="882" y="140" font-size="25">Let’s talk.</text></g>')]:
    save(slug,188,label(38,43,lang,'#59dec9')+title(36,103,name+' ↗',48)+f'<text x="38" y="151" font-size="26">{desc}</text>'+art)
    image(slug,name+' · '+desc,profile+'/'+slug)

save('research',320,title(38,62,'Research questions',42)+rule(89)+
     label(40,139,'EQUITY MARKETS')+title(40,182,'How do SME IPOs perform on their first trading day?',32)+
     label(40,239,'FINANCIAL FORECASTING','#59dec9')+title(40,281,'How well do past earnings predict the next quarter?',32))
image('research','Research · SME IPO first-day returns and quarterly earnings forecasts')
groups=[('Languages','Python   /   TypeScript   /   JavaScript'),('Web','React   /   Next.js   /   Flask'),('Analysis','pandas   /   NumPy   /   SciPy'),('Tools','Matplotlib   /   FastF1   /   Git')]
save('stack',370,title(38,62,'Tech stack',42)+''.join(rule(90+i*67)+label(38,134+i*67,key.upper(),projects[i%3][4])+f'<text x="335" y="{134+i*67}" font-size="29">{value}</text>' for i,(key,value) in enumerate(groups)))
image('stack',', '.join(stack))

query=urllib.request.Request('https://api.github.com/search/issues?q='+quote('author:priyangshu0626 is:pr is:merged is:public'))
if os.getenv('GH_TOKEN'):
    query.add_header('Authorization','Bearer '+os.environ['GH_TOKEN'])
merged=json.load(urllib.request.urlopen(query))['total_count']
languages=Counter(r['language'] for r in repos if r['language'])
metrics=[('PUBLIC REPOS',len(repos)),('MERGED PRs',merged),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos))]
body=title(38,64,'GitHub activity',44)+label(775,57,datetime.now(timezone.utc).strftime('%d %b %Y · UTC').upper())+rule(91)
for i,(name,value) in enumerate(metrics):
    x=40+265*i
    body+=title(x,176,str(value),64)+label(x,216,name)
body+=rule(248)+label(40,298,'PRIMARY LANGUAGE BY REPOSITORY','#59dec9')
for i,(lang,count) in enumerate(languages.most_common(4)):
    y=353+i*52
    body+=title(40,y,lang,26)+f'<rect x="279" y="{y-19}" width="690" height="16" rx="8" fill="#202c3c"/><rect x="279" y="{y-19}" width="{690*count/max(languages.values())}" height="16" rx="8" fill="{["#d3ff53","#59dec9","#be9aff","#ff8968"][i]}"/>'+label(1005,y,str(count))
body+=rule(548)+label(40,598,'RECENTLY PUSHED','#be9aff')
for i,r in enumerate(sorted((r for r in repos if r['name']!='priyangshu0626'),key=lambda r:r['pushed_at'],reverse=True)[:3]):
    y=654+i*55
    body+=title(40,y,r['name'],29)+label(580,y,r['language'] or '—','#bbc8d6')+label(890,y,r['pushed_at'][:10])
save('stats',810,body)
image('stats',', '.join(f'{value} {key.lower()}' for key,value in metrics)+' · '+', '.join(f'{k}: {v}' for k,v in languages.items()),profile+'?tab=repositories')
save('finish',100,''.join(f'<rect x="{35+i*16}" y="{26+j*16}" width="16" height="16" fill="#d3ff53"/>' for i in range(10) for j in range(3) if (i+j)%2==0)+title(235,62,'Explore all repositories ↗',34)+label(820,59,'@priyangshu0626'))
image('finish','Explore all repositories',profile+'?tab=repositories')
Path('README.md').write_text('\n\n'.join(blocks)+'\n')
