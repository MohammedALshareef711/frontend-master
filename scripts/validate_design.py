import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
themes=json.loads((ROOT/'design-system/themes/themes.json').read_text())
def lum(hex):
    c=[int(hex[i:i+2],16)/255 for i in (1,3,5)]
    a=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]
    return sum(x*y for x,y in zip(a,(.2126,.7152,.0722)))
def contrast(a,b):
    x,y=sorted((lum(a),lum(b)))
    return (y+.05)/(x+.05)
issues=[];count=0
for name,t in themes.items():
    for mode in ['light','dark']:
        p=t[mode]
        for foreground,background in [('text','surface'),('text','background'),('muted','surface'),('muted','background'),('accentText','accent')]:
            r=contrast(p[foreground],p[background]);count+=1
            if r<4.5:issues.append((name,mode,foreground,background,round(r,2)))
print(f'{len(themes)} themes, {count} token contrast checks, {len(issues)} failures')
for e in issues:print(e)
sys.exit(bool(issues))
