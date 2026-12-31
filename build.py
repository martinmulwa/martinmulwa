# Edit projects.json (or the text below), then run: python build.py
import base64,json,random,pathlib
from html import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
SITE='https://mulwa-dev.vercel.app/'; MAIL='loungecoding@gmail.com'
CREAM,INK,RED,GREY='#f4f1ea','#111111','#e63946','#5c5a57'
K,B,M,C=(TTFont('fonts/'+f) for f in ('Inter-Black.otf','Inter-Bold.otf','Inter-Medium.otf','DejaVuSansMono.ttf'))
def text(s,f,size,x,y,fill=INK,anchor='start',maxw=None,track=0):
    gs,cm,h,upm=f.getGlyphSet(),f.getBestCmap(),f['hmtx'],f['head'].unitsPerEm
    n=[cm.get(ord(c),'.notdef') for c in s]
    w=sum(h[g][0]*size/upm+track*size for g in n); r=min(1,maxw/w) if maxw else 1
    size*=r; w*=r; x-={'start':0,'middle':w/2,'end':w}[anchor]; k=size/upm
    pen=SVGPathPen(gs,lambda v:f'{v:.1f}'.removesuffix('.0'))
    for g in n:
        gs[g].draw(TransformPen(pen,(k,0,0,-k,x,y))); x+=h[g][0]*k+track*size
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'
def width(s,f,size,track=0):
    return sum(f['hmtx'][f.getBestCmap().get(ord(c),'.notdef')][0]*size/f['head'].unitsPerEm+track*size for c in s)
def rect(x,y,w,h,fill,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'
def save(name,w,h,title,body):
    pathlib.Path(f'assets/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{escape(title)}</title>{body}</svg>')
pathlib.Path('assets').mkdir(exist_ok=True)
for old in pathlib.Path('assets').glob('*.svg'): old.unlink()

def hero():
    random.seed(7)
    pts=[(random.randint(10,440),random.randint(66,420)) for _ in range(34)]
    net=''.join(f'<path d="M{a} {b}L{c} {d}" stroke="#999" stroke-opacity=".25"/>' for i,(a,b) in enumerate(pts) for c,d in pts[i+1:] if (a-c)**2+(b-d)**2<6400)
    net+=''.join(f'<circle class="d" style="animation-delay:{i%7*.6}s" cx="{a}" cy="{b}" r="2.5" fill="{RED if i%6==0 else "#888"}"/>' for i,(a,b) in enumerate(pts))
    s=('<style>.d{animation:p 4s ease-in-out infinite}@keyframes p{50%{opacity:.25}}.l{animation:i .01s both}@keyframes i{from{opacity:0}}'
       '.c{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>')
    s+=rect(0,0,850,430,'#e6e9ee')+net+rect(0,0,850,60,CREAM)+rect(0,60,850,2,INK)
    s+=text('MULWA',K,26,32,40,track=-.04)+text('NAIROBI, KE',B,13,818,36,GREY,'end',track=.08)
    s+=text('I BUILD GREAT',K,54,32,232,maxw=380,track=-.04)+text('APPS',K,54,32,286,RED,track=-.04)
    s+=rect(432,88,388,314,INK)+rect(434,90,384,34,CREAM)
    s+=''.join(rect(450+i*18,101,11,11,c) for i,c in enumerate([RED,INK,'#777']))+text('mulwa@nairobi — zsh',C,13,514,112)
    s+=f'<g class="l" style="animation-delay:.3s">{text("$",C,15,456,162,RED)}{text("whoami",C,15,475,162,"#aaa")}</g>'
    for i,(a,b) in enumerate([('name','MULWA'),('role','Web Developer'),('location','Nairobi, Kenya'),('email',MAIL),('whatsapp','@mulwa.dev')]):
        y=196+i*29
        s+=f'<g class="l" style="animation-delay:{.9+i*.45:.2f}s">{text(a+":",C,15,456,y,"#ff6b75")}{text(b,C,15,556,y,"#f4f1ea")}</g>'
    s+=rect(556+width('@mulwa.dev',C,15)+3,299,9,17,RED,'class="c"')
    save('hero',850,430,f'MULWA. I build great apps. Web developer in Nairobi, Kenya. {MAIL}',s)

def ticker(tools):
    x,row=0,''
    for t in tools:
        t=t.upper(); row+=rect(x,24,10,10,RED)+text(t,K,17,x+20,35); x+=width(t,K,17)+66
    save('ticker',850,58,', '.join(tools),
      f'<style>.m{{animation:s 26s linear infinite}}@keyframes s{{to{{transform:translateX(-{x:.0f}px)}}}}@media(prefers-reduced-motion:reduce){{.m{{animation:none}}}}</style>'
      +rect(0,0,850,58,'#fff')+f'<g class="m"><g id="r">{row}</g><use href="#r" x="{x:.0f}"/></g>'+rect(0,0,850,2,INK)+rect(0,56,850,2,INK))

def card(i,p):
    s=rect(0,0,420,364,CREAM)
    img=p.get('image')
    if img and pathlib.Path(img).exists():
        kind='png' if img.lower().endswith('png') else 'jpeg'
        data=base64.b64encode(pathlib.Path(img).read_bytes()).decode()
        s+=f'<image x="1" y="1" width="418" height="258" preserveAspectRatio="xMidYMin slice" href="data:image/{kind};base64,{data}"/>'
    else:
        s+=rect(1,1,418,258,INK)+text(p['name'].upper(),K,44,210,146,CREAM,'middle',370,-.03)
    s+=text(p['category'].upper(),K,13,22,292,RED,track=.03)+text(p['name'].upper(),K,26,22,322,maxw=312,track=-.03)
    s+=text(p['about'],M,16,22,347,GREY,maxw=312)+rect(356,280,42,42,INK)
    s+=f'<path d="M370 308L384 294M373 294H384V305" fill="none" stroke="#fff" stroke-width="2.5"/>'+rect(1,1,418,362,'none',f'stroke="{INK}" stroke-width="2"')
    save(f'card-{i}',420,364,f"{p['name']}: {p['about']}",s)

def work(): save('work',850,130,'Selected work',rect(0,0,850,130,INK)+text('SELECTED WORK',K,54,32,88,CREAM,track=-.04)+text('PORTFOLIO →',K,15,818,86,CREAM,'end')+rect(818-width('PORTFOLIO →',K,15),94,width('PORTFOLIO →',K,15),2,CREAM))

def stack(tools):
    s=rect(0,0,850,300,CREAM)+text('PHILOSOPHY',K,38,32,70,track=-.04)+text('TOOLING',K,38,450,70,track=-.04)
    for i,l in enumerate(['I build fast, reliable web','software from Nairobi —','function over decoration,','clarity over clutter.']):
        s+=text(l,M,23,32,126+i*34,GREY,maxw=370)
    x,y=450,102
    for t in tools:
        t=t.upper(); w=width(t,B,13,.04)+28
        if x+w>820: x,y=450,y+46
        s+=rect(x,y,w,35,'none',f'stroke="{INK}" stroke-width="2"')+text(t,B,13,x+14,y+22,track=.04); x+=w+10
    save('stack',850,300,'I build fast, reliable web software from Nairobi. Tooling: '+', '.join(tools),s)

def contact(): save('contact',850,260,f'Project in mind? {MAIL}. WhatsApp: @mulwa.dev',rect(0,0,850,260,RED)+text('PROJECT IN MIND?',K,15,425,74,CREAM,'middle',track=.12)
      +text(MAIL.upper(),K,44,425,140,CREAM,'middle',780,-.03)+text('WHATSAPP: @MULWA.DEV',K,44,425,200,CREAM,'middle',780,-.03))

def view_all(): save('view-all',420,364,'View all projects',rect(0,0,420,364,INK)+text('VIEW ALL',K,48,210,178,CREAM,'middle',track=-.03)+text('PROJECTS →',K,48,210,232,RED,'middle',track=-.03))

tools=['TypeScript','JavaScript','React','Next.js','Tailwind CSS','Node.js','Express','PostgreSQL','Python','Vite','Git']
hero(); ticker(tools); work(); stack(tools); contact()
projects=json.loads(pathlib.Path('projects.json').read_text())
def link(href,name,alt,w='100%'): return f'<a href="{escape(href)}"><img src="assets/{name}.svg" width="{w}" alt="{escape(alt)}"></a>'
cards=[]
for i,p in enumerate(projects):
    card(i,p); cards.append(link(p.get('url') or SITE,f'card-{i}',f"{p['name']}: {p['about']}",'49%'))
if len(projects)%2: view_all(); cards.append(link(SITE,'view-all','View all projects','49%'))
raw='https://raw.githubusercontent.com/martinmulwa/martinmulwa/output/'
pathlib.Path('README.md').write_text('\n\n'.join([
 link(SITE,'hero','MULWA. I build great apps. Web developer in Nairobi, Kenya.'),
 link(SITE,'ticker',', '.join(tools)),
 link(SITE,'work','Selected work'),
 '<p align="center">\n'+'\n'.join(cards)+'\n</p>',
 link(SITE,'stack','Philosophy and tooling: fast, reliable web software. '+', '.join(tools)),
 f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="{raw}snake-dark.svg">\n  <img src="{raw}snake.svg" width="100%" alt="A snake eating my contribution graph">\n</picture>',
 link('mailto:'+MAIL,'contact',f'Project in mind? Email {MAIL} or WhatsApp @mulwa.dev'),
])+'\n')
