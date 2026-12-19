"""Regenerates docs/install*.svg. Run: python3 docs/tools/install.py"""
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T=14.0
def kf(n,on,off):
    p=lambda t:round(t/T*100,2)
    return f"@keyframes {n}{{0%,{p(on)-0.01}%{{opacity:0}}{p(on)}%,{p(off)}%{{opacity:1}}{p(off)+0.4}%,100%{{opacity:0}}}}"
L=[]
def add(y,m,on,cls=""): L.append((y,m,on,cls))
add(50,'<tspan class="d">$</tspan> git clone https://github.com/Pug-03/Slice ~/.claude/skills/slice',0.4)
add(80,"Cloning into '/Users/you/.claude/skills/slice'...",1.6,"d")
add(120,'<tspan class="d">$</tspan> ls ~/.claude/skills/slice',3.0)
add(150,'LICENSE&#160;&#160;README.md&#160;&#160;SKILL.md&#160;&#160;docs',3.8)
add(190,'<tspan class="ok">✓</tspan> installed. Restart your agent.',5.2)
add(230,'<tspan class="d">you ›</tspan>&#160;&#160;git commit and push',7.2)
add(260,'<tspan class="d">claude ›</tspan>&#160;&#160;1. feat(ui): add dark mode toggle',8.4)
add(288,'&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;2. fix(api): handle empty response',8.8)
add(316,'&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;3. style: tweak button spacing',9.2)
OFF=13.2
css="".join(kf(f"k{i}",e[2],OFF) for i,e in enumerate(L))
body="".join(f'<text class="a {c}" style="animation-name:k{i}" x="30" y="{y}">{m}</text>\n' for i,(y,m,on,c) in enumerate(L))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="360" viewBox="0 0 860 360" role="img" aria-label="Terminal animation of installing Slice: git clone into the skills folder, list the files, restart the agent, then say git commit and push.">
<style>
text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:15px;fill:#e6e6e6}}
.d{{fill:#8a8a8a}} .ok{{fill:#4ade80}}
.a{{opacity:0;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:linear}}
{css}
@media (prefers-reduced-motion:reduce){{.a{{animation:none;opacity:1}}}}
</style>
<rect width="860" height="360" rx="14" fill="#161616"/>
<rect width="860" height="38" rx="14" fill="#232323"/><rect y="24" width="860" height="14" fill="#232323"/>
<circle cx="24" cy="19" r="6" fill="#ff5f57"/><circle cx="46" cy="19" r="6" fill="#febc2e"/><circle cx="68" cy="19" r="6" fill="#28c840"/>
<text x="430" y="24" text-anchor="middle" style="font-size:13px;fill:#8a8a8a">install Slice</text>
<g transform="translate(0,28)">
{body}</g>
</svg>'''
open(D + "/install.svg","w").write(svg)

cards=[("1","Clone","Put it in your skills folder.","git clone …/Pug-03/Slice"),
("2","Restart","Open a new session.","restart your agent"),
("3","Say it","In a repo with changes:","git commit and push")]
c=""
for i,(n,t,s,code) in enumerate(cards):
    x=20+i*280
    c+=f'''<g transform="translate({x},20)"><rect width="260" height="190" rx="16" fill="#161616" stroke="#30363d"/>
<circle cx="34" cy="38" r="16" fill="#f2f2f2"/><text x="34" y="44" text-anchor="middle" style="font:700 17px system-ui,sans-serif;fill:#111">{n}</text>
<text x="62" y="45" style="font:700 20px system-ui,sans-serif;fill:#f2f2f2">{t}</text>
<text x="24" y="86" style="font:14px system-ui,sans-serif;fill:#a1a1aa">{s}</text>
<rect x="20" y="120" width="220" height="46" rx="10" fill="#0d1117" stroke="#30363d"/>
<text x="34" y="148" style="font:12px ui-monospace,Menlo,monospace;fill:#e6e6e6"><tspan fill="#8a8a8a">$ </tspan>{code}</text></g>
'''
    if i<2: c+=f'<text x="{x+270}" y="126" text-anchor="middle" style="font:22px system-ui;fill:#52525b">›</text>'
steps=f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="230" viewBox="0 0 860 230" role="img" aria-label="Three install steps: 1 clone Slice into the skills folder, 2 restart your agent, 3 say git commit and push.">
<rect width="860" height="230" rx="16" fill="#0d1117"/>
{c}</svg>'''
open(D + "/steps.svg","w").write(steps)
