"""Generate the additional illustrated gallery options using fictional data."""
from html import escape
from math import cos, pi, sin, sqrt
from pathlib import Path

ROOT = Path(__file__).parent
INK, SUB, GRID = "#172825", "#47615c", "#dce6e1"
HERO, SAGE, EXPLORER, CREATOR, GRAY = "#a53b54", "#346193", "#087e76", "#7551a3", "#65716d"

def text(x, y, value, size=16, col=INK, weight=400, align="start"):
    return (f'<text x="{x}" y="{y}" fill="{col}" font-family="Arial,sans-serif" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{align}">{escape(value)}</text>')

def rect(x,y,w,h,c,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'

def line(x1,y1,x2,y2,c=GRID,dash=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.5" stroke-dasharray="{dash}"/>'

def dot(x,y,c=INK,r=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

def save(file, title, takeaway, marks, h=418):
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{escape(title)}</title><desc id="desc">{escape(takeaway)} Fictional example, not brand measurements.</desc>',
           rect(0,0,900,h,"#f2f5ef",18), text(30,31,"JUNG AI  /  SUGGESTED VISUALIZATION  /  FICTIONAL EXAMPLE",13,SUB,700),
           text(30,65,title,27,INK,700), *marks, text(30,h-22,takeaway,15,SUB), "</svg>"]
    (ROOT / (file+".svg")).write_text("\n".join(svg)+"\n",encoding="utf-8")

m=[]
for i,(name,p,examples,col) in enumerate([
    ("Independence",40,"Innocent · Explorer · Sage",EXPLORER),
    ("Mastery",30,"Hero · Rebel · Magician",HERO),
    ("Belonging",20,"Everyman · Lover · Jester",CREATOR),
    ("Stability",10,"Caregiver · Creator · Ruler",SAGE),
]):
    y=103+i*66
    m += [text(32,y+14,name,16,INK,700),text(32,y+36,examples,13,SUB),
          rect(280,y,520,24,"#e4ebe6",3),rect(280,y,520*p/100,24,col,3),
          text(294+520*p/100,y+18,f"{p}%",15,col,700)]
save("06-motivation-balance","Four motivations, before the twelve labels",
     "Roll up passage counts into four families, then click to see which archetypes contribute.",m)

m=[]
for i,(label,phrase,why,col) in enumerate([
    ("01  HERO","Keep training until you clear the final hurdle.","The promise is overcoming a challenge.",HERO),
    ("02  SAGE","See how we tested the results.","The writer invites readers to inspect the evidence.",SAGE),
    ("03  UNCLEAR","Available in three sizes next month.","Availability alone does not establish a motive.",GRAY),
]):
    y=102+i*83
    m += [rect(30,y,840,71,"#ffffff",7),rect(30,y,6,71,col),text(48,y+28,label,13,col,700),
          text(193,y+28,phrase,19,INK,700),text(193,y+52,why,15,SUB)]
save("07-phrase-evidence","Evidence strip: which line earned the label?",
     "Selecting a chart mark should open its passages, sources, alternate readings and unclear cases.",m,h=385)

m=['<path d="M 435 112 L 250 334 L 622 334 Z" fill="#ffffff" stroke="#9db4ad" stroke-width="2"/>',
   line(435,112,436,334),line(250,334,529,223),line(622,334,342,223),
   text(435,102,"EXPLORER",15,EXPLORER,700,"middle"),text(235,357,"SAGE",15,SAGE,700),
   text(571,357,"CREATOR",15,CREATOR,700),
   dot(417,201,EXPLORER,9),text(449,187,"60 / 25 / 15",17,INK,700),
   text(645,246,"Share within these three",14,SUB),
   text(645,269,"They cover 80% of all passages.",14,SUB)]
save("08-ternary-mix","Three-archetype pull map",
     "A point near Explorer leans that way. Show how much of the corpus the three represent.",m)

positions=[126,246,366,486,606,726]
m=[]
for y,label in [(104,"60%"),(174,"40%"),(244,"20%"),(314,"0%")]:
    m += [line(100,y,782,y),text(88,y+5,label,13,SUB,400,"end")]
m += [rect(322,104,86,210,"#e6eae7"),text(365,299,"No data",13,SUB,700,"middle")]
for labels,col,mark in [([20,32,None,41,48,44],HERO,"Hero"),([38,32,None,27,25,29],SAGE,"Sage")]:
    prev=None
    for x,val in zip(positions,labels):
        if val is None:
            prev=None
            continue
        y=314-val*3.5
        if prev: m.append(f'<path d="M {prev[0]} {prev[1]} L {x} {y}" fill="none" stroke="{col}" stroke-width="3"/>')
        m.append(dot(x,y,col))
        prev=x,y
    m.append(text(740,314-labels[-1]*3.5+5,mark,15,col,700))
for x,month,count in zip(positions,["Jan","Feb","Mar","Apr","May","Jun"],[50,50,0,100,100,100]):
    m += [text(x,338,month,14,SUB,700,"middle"),text(x,359,f"n={count}",12,SUB,400,"middle")]
save("09-time-series","Compare the same archetypes month by month",
     "Hero ends higher than it starts. Show counts and break the line when no sample was available.",m)

m=[]
for x,l in [(262,"Hero"),(611,"Sage")]:
    m.append(text(x,109,l,18,INK,700,"middle"))
    for p in [.25,.50,1.0]:
        m.append(f'<circle cx="{x}" cy="251" r="{96*sqrt(p):.2f}" fill="none" stroke="{GRID}"/>')
months="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
for cx,vals,col in [(262,[20,22,30,44,60,74,68,45,30,23,None,20],HERO),
                    (611,[54,45,41,22,22,15,19,35,44,49,None,54],SAGE)]:
    cy=251
    for j,(v,month) in enumerate(zip(vals,months)):
        a=2*pi*j/12-pi/2
        m.append(text(round(cx+113*cos(a)),round(cy+114*sin(a)+4),month,12,SUB,400,"middle"))
        if v is None:
            m.append(line(cx+55*cos(a),cy+55*sin(a),cx+92*cos(a),cy+92*sin(a),SUB,"3 4"))
            continue
        r=96*sqrt(v/100)
        p,q=a-.225,a+.225
        m.append(f'<path d="M {cx} {cy} L {cx+r*cos(p):.2f} {cy+r*sin(p):.2f} A {r:.2f} {r:.2f} 0 0 1 {cx+r*cos(q):.2f} {cy+r*sin(q):.2f} Z" fill="{col}"><title>{month}: {v}%</title></path>')
save("10-seasonal-roses","A calendar around the circle",
     "Compare repeated seasons on a shared area scale. Dashed slots mean no data, not zero.",m)

m=[rect(107,109,656,229,"#ffffff",5),line(435,109,435,338),line(107,224,763,224),
   text(27,115,"Higher",13,SUB),text(27,134,"archetype fit",13,SUB),
   text(27,315,"Lower",13,SUB),text(27,333,"archetype fit",13,SUB),
   text(107,362,"Less like the brand's own writing",13,SUB),
   text(763,362,"More like the brand's own writing",13,SUB,400,"end"),
   dot(310,164,HERO,7),text(325,169,"Campaign A",16,INK,700),
   dot(592,279,EXPLORER,7),text(608,284,"Product B",16,INK,700)]
save("11-archetype-and-consistency","Archetype fit and brand consistency are two axes",
     "A campaign can read strongly as Hero while sounding unlike the brand's usual writing.",m)

m=[]
for detail in [("ARCHETYPE FIELD GUIDE","EXPLORER","Unfamiliar ground and a chance to discover.",
                "A reference card explains a category. It does not quantify a brand.",EXPLORER),
               ("ANNOTATED PASSAGE","SAGE","Our test repeated all four trials.","A source card shows the phrase and the reason it was coded.",SAGE)]:
    j=0 if detail[0].startswith("ARCHETYPE") else 1
    x=30+j*431
    m += [rect(x,114,409,156,"#ffffff",10),text(x+16,144,detail[0],13,detail[4],700),
          text(x+16,179,detail[1],24,INK,700),text(x+16,210,detail[2],16,SUB)]
m += [text(46,305,"Use as a fixed-position wheel key or card grid.",15,SUB),
      text(477,305,"Add source, date, locator and alternate reading.",15,SUB)]
save("12-taxonomy-and-evidence-cards","Guide cards explain labels; evidence cards justify them",
     "Keep logos, swatches and example assignments out of the measured-frequency chart.",m,h=355)

m=[]
x=[130,280,430,580,730]
for p in [0,25,50,75,100]:
    y=316-p*2
    m += [line(110,y,760,y),text(96,y+4,f"{p}%",12,SUB,400,"end")]
bottom=[0]*5
for name,values,col in [
    ("Hero",[20,25,35,50,55],HERO),("Sage",[60,55,40,30,25],SAGE),
    ("Other + unclear",[20,20,25,20,20],GRAY),
]:
    top=[b+v for b,v in zip(bottom,values)]
    pts=list(zip(x,[316-t*2 for t in top]))+list(reversed(list(zip(x,[316-b*2 for b in bottom]))))
    m += [f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="{col}" stroke="#fff" stroke-width="1"/>',
          text(745,320-(top[-1]+bottom[-1]),name,13,col,700)]
    bottom=top
for i,xp in enumerate(x):
    m.append(text(xp,345,f"W{i+1}  ·  n=20",13,SUB,400,"middle"))
save("13-composition-through-time","Stacked area for a changing mix",
     "Use only for complete comparable bins. Check exact changes in the heatmap or aligned lines.",m)

m=[]
for i,(period,h,s,none) in enumerate([("Period A",4,1,5),("Period B",8,2,0)]):
    y=115+118*i
    m += [text(30,y+15,period,18,INK,700),text(30,y+42,f"{h+s}/10 have signal",15,SUB),
          text(218,y-8,"All 10 passages",14,INK,700),
          text(553,y-8,"Among passages with signal",14,INK,700)]
    x=218
    for val,col,name in [(h,HERO,"Hero"),(s,SAGE,"Sage"),(none,GRAY,"No signal")]:
        if val:
            w=280*val/10
            m += [rect(x,y,w-1,38,col,2),text(x+w/2,y+24,str(val),14,"#fff",700,"middle")]
            x += w
    x=553
    for p,col,name in [(80,HERO,"Hero"),(20,SAGE,"Sage")]:
        w=300*p/100
        m += [rect(x,y,w-1,38,col,2),text(x+w/2,y+24,f"{p}%",14,"#fff",700,"middle")]
        x += w
for i,(col,name) in enumerate([(HERO,"Hero"),(SAGE,"Sage"),(GRAY,"No signal")]):
    x=218+i*144
    m += [rect(x,309,14,14,col,2),text(x+21,321,name,14,SUB)]
save("14-coverage-and-mix","The blend can stay steady while coverage changes",
     "Both periods are 80/20 among passages with signal. That is 50% versus 100% coverage.",m,h=377)
