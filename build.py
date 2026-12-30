from pathlib import Path
import json, urllib.request, os
def save(name,height,body):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}">
    <style>text{{font-family:Arial,sans-serif;fill:#fff8eb}}.label{{font-family:monospace;letter-spacing:2px;fill:currentColor}}@media(prefers-reduced-motion:no-preference){{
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
readme=Path('README.md')
intro='[![Priyangshu · Finance, data and software](grid.svg)](https://priyangshu0626.github.io/priyangshu0626/)\n\n![Profile · Financial risk, SME IPOs and race telemetry](pass.svg)\n\n'
research=readme.read_text().split('### Research interests')[-1]
cards=''
for slug,title,lang,desc,color,art in projects:
    save(slug,180,f'''<g color="{color}"><text class="label" x="40" y="41" font-size="18">{lang}</text><text x="38" y="99" font-size="48" font-weight="bold">{title} ↗</text><text x="40" y="145" font-size="25">{desc}</text>{art}</g>''')
    cards+=f'[![{title} · {desc}]({slug}.svg)](https://github.com/priyangshu0626/{slug})\n\n'
stack=['TypeScript','JavaScript','Python','React','Next.js','Flask','pandas','NumPy','SciPy','Matplotlib','FastF1','Git']
save('stack',160,''.join(f'<g transform="translate({20+i%6*178} {18+i//6*66})"><rect width="168" height="57" rx="10" fill="#182332"/><circle cx="19" cy="29" r="5" fill="{projects[i%3][4]}"/><text x="35" y="36" font-size="21">{name}</text></g>' for i,name in enumerate(stack)))
req=urllib.request.Request('https://api.github.com/users/priyangshu0626/repos?per_page=100&type=owner')
if os.getenv('GH_TOKEN'):
    req.add_header('Authorization','Bearer '+os.environ['GH_TOKEN'])
repos=json.load(urllib.request.urlopen(req))
values=[len(repos),sum(r['stargazers_count'] for r in repos),sum(r['forks_count'] for r in repos),len(set(r['language'] for r in repos if r['language']))]
save('stats',190,'<text class="label" color="#d3ff53" x="44" y="35" font-size="17">GITHUB   /   TIMING BOARD</text><path stroke="#374452" d="M44 52H1056"/>'+''.join(f'<g transform="translate({44+i*268} 48)" color="#d3ff53"><text y="77" font-size="60" font-weight="bold">{value}</text><text class="label" y="116" font-size="18">{label}</text></g>' for i,(label,value) in enumerate(zip(['PUBLIC REPOS','STARS EARNED','FORKS RECEIVED','MAIN LANGUAGES'],values))))
summary = f"{values[0]} public repositories, {values[1]} stars, {values[2]} forks, {values[3]} primary languages"
readme.write_text(intro+'!['+summary+'](stats.svg)\n\n### Selected projects\n\n'+cards+'### Tech stack\n\n!['+', '.join(stack)+'](stack.svg)\n\n### Research interests'+research)
