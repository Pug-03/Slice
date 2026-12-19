"""Regenerates docs/demo*.svg. Run: python3 docs/tools/demo.py"""
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T=16.0; H=440
def kf(n,on,off):
    p=lambda t:round(t/T*100,2)
    return f"@keyframes {n}{{0%,{p(on)-0.01}%{{opacity:0}}{p(on)}%,{p(off)}%{{opacity:1}}{p(off)+0.4}%,100%{{opacity:0}}}}"
E=[]
def add(y,m,on,off,cls=""): E.append((y,m,on,off,cls))
sp="&#160;"
you=f'<tspan class="d">you{sp}›</tspan>{sp}{sp}'
cl=f'<tspan class="d">claude{sp}›</tspan>{sp}{sp}'
ind=sp*10
# scene 1: without (illustration)
add(60,'WITHOUT SLICE',0.2,4.6,"lbl bad x")
add(100,you+'git commit and push',0.6,4.6,"x")
add(140,'<tspan class="d">$</tspan> git log --oneline',1.8,4.6,"x")
add(170,'<tspan class="bad">a1b2c3d</tspan>'+sp*2+'update files',2.6,4.6,"x")
# scene 2: real session
add(60,'WITH SLICE · REAL CLAUDE CODE SESSION',5.0,15.4,"lbl good")
add(100,you+'add a Welcome header',5.3,15.4)
add(126,you+'make it blue',5.8,15.4)
add(152,you+'fix the typo Helo → Hello in the footer',6.3,15.4)
add(188,you+'git commit and push',7.2,15.4)
add(224,cl+'1. feat: add blue Welcome heading'+sp*3+'<tspan class="d">index.html (h1 hunk), style.css</tspan>',8.2,15.4)
add(250,ind+'2. fix: correct footer typo'+sp*9+'<tspan class="d">index.html (footer hunk)</tspan>',8.7,15.4)
add(276,ind+'OK to commit these 2 and push to origin/main?',9.3,15.4)
add(312,you+'ok',10.6,15.4)
add(348,'<tspan class="good">✓</tspan>'+sp*2+'<tspan class="hash">61a00ba</tspan>'+sp*2+'feat: add blue Welcome heading',11.6,15.4)
add(374,'<tspan class="good">✓</tspan>'+sp*2+'<tspan class="hash">acb2e42</tspan>'+sp*2+'fix: correct footer typo',12.0,15.4)
add(400,'<tspan class="good">✓</tspan>'+sp*2+'pushed to origin/main · working tree clean',12.6,15.4)
css="".join(kf(f"k{i}",e[2],e[3]) for i,e in enumerate(E))
body="".join(f'<text class="a {c}" style="animation-name:k{i}" x="30" y="{y}">{m}</text>\n' for i,(y,m,on,off,c) in enumerate(E))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{H}" viewBox="0 0 860 {H}" role="img" aria-label="Terminal animation. Without Slice, git commit and push makes one commit named update files. With Slice, in a real Claude Code session with three requests, it shows a two-commit plan, splits index.html by hunk, commits and pushes.">
<style>
text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:15px;fill:#e6e6e6}}
.d{{fill:#8a8a8a}} .bad{{fill:#f87171}} .good{{fill:#4ade80}} .hash{{fill:#a1a1aa}}
.lbl{{font-size:13px;font-weight:700;letter-spacing:.14em}}
.a{{opacity:0;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:linear}}
{css}
@media (prefers-reduced-motion:reduce){{.a{{animation:none;opacity:1}}.x{{display:none}}}}
</style>
<rect width="860" height="{H}" rx="14" fill="#161616"/>
<rect width="860" height="38" rx="14" fill="#232323"/><rect y="24" width="860" height="14" fill="#232323"/>
<circle cx="24" cy="19" r="6" fill="#ff5f57"/><circle cx="46" cy="19" r="6" fill="#febc2e"/><circle cx="68" cy="19" r="6" fill="#28c840"/>
<text x="430" y="24" text-anchor="middle" style="font-size:13px;fill:#8a8a8a">git commit and push</text>
<g transform="translate(0,28)">
{body}</g>
</svg>'''
open(D + "/demo.svg","w").write(svg)
