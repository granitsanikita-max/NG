import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D=sys.argv[1]; OUT=sys.argv[2]
F={k:TTFont(os.path.join(D,v)) for k,v in {
 'serif':'cormorant-garamond-latin-500-normal.woff','serifi':'cormorant-garamond-latin-500-italic.woff',
 'sans':'inter-latin-500-normal.woff','sansr':'inter-latin-400-normal.woff'}.items()}
GREEN='#1F3A32'; CHALK='#F3EEE6'; CLAY='#C29A8F'; STONE='#5F6662'
def text(font,s,size,x,y,fill,track=0.0,anchor='middle'):
    f=F[font]; gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; hm=f['hmtx']
    sc=size/upm; names=[cmap[ord(c)] for c in s]
    adv=[hm[n][0]*sc for n in names]; w=sum(adv)+track*size*(len(s)-1)
    x0={'middle':x-w/2,'start':x,'end':x-w}[anchor]; out=[]; cx=x0
    for n,a in zip(names,adv):
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[n].draw(tp)
        d=pen.getCommands()
        if d: out.append(f'<path d="{d}" fill="{fill}"/>')
        cx+=a+track*size
    return ''.join(out)
def rose(cx,cy,R,petal,center,dot):
    # heraldic five-petal rose: petals, barbs, seeded centre
    p=[];r=R*0.42;d=R*0.58
    for i in range(5):
        a=math.radians(-90+72*i+36); bx=cx+math.cos(a)*R*1.02; by=cy+math.sin(a)*R*1.02
        a1=math.radians(-90+72*i+36-9); a2=math.radians(-90+72*i+36+9)
        p.append(f'<path d="M{cx+math.cos(a1)*R*0.62:.1f},{cy+math.sin(a1)*R*0.62:.1f} L{bx:.1f},{by:.1f} L{cx+math.cos(a2)*R*0.62:.1f},{cy+math.sin(a2)*R*0.62:.1f}Z" fill="{petal}"/>')
    for i in range(5):
        a=math.radians(-90+72*i); p.append(f'<circle cx="{cx+math.cos(a)*d:.1f}" cy="{cy+math.sin(a)*d:.1f}" r="{r:.1f}" fill="{petal}"/>')
    for i in range(5):  # petal notches
        a=math.radians(-90+72*i+36); p.append(f'<line x1="{cx+math.cos(a)*R*0.3:.1f}" y1="{cy+math.sin(a)*R*0.3:.1f}" x2="{cx+math.cos(a)*R*0.72:.1f}" y2="{cy+math.sin(a)*R*0.72:.1f}" stroke="{center}" stroke-width="{R*0.035:.1f}"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.26:.1f}" fill="{center}"/>')
    for i in range(6):
        a=math.radians(60*i); p.append(f'<circle cx="{cx+math.cos(a)*R*0.14:.1f}" cy="{cy+math.sin(a)*R*0.14:.1f}" r="{R*0.035:.1f}" fill="{dot}"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.045:.1f}" fill="{dot}"/>')
    return ''.join(p)
def svg(w,h,body,bg=None):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}{body}</svg>'
def save(n,s): open(os.path.join(OUT,n),'w').write(s)

# ---------- LABEL 2268 x 2665 ----------
W,H=2268,2665; FR=1127; fc=606  # front panel ends ~x1127, centre line ~x606 (estimated from editor)
b=f'<rect x="0" y="0" width="{FR}" height="{H}" fill="{GREEN}"/>'
b+=rose(fc,820,95,CLAY,GREEN,CLAY)
b+=text('serif','ROSENWYN',112,fc,1110,CHALK,0.14)
b+=f'<rect x="{fc-60}" y="1165" width="120" height="3" fill="{CLAY}"/>'
b+=text('sans','PEPTIDE AM/PM CREAM',38,fc,1260,CHALK,0.22)
b+=text('serifi','Rested, not done.',62,fc,2200,CLAY,0.01)
b+=text('sansr','50 ml  ·  1.69 fl oz',40,fc,2380,CHALK,0.08)
bx=1490
b+=text('serifi','Rested, not done.',70,bx,900,GREEN,0.01)
b+=f'<rect x="{bx-50}" y="960" width="100" height="3" fill="{CLAY}"/>'
for i,l in enumerate(['Two pumps, morning and night,','in place of your moisturiser.','Smooth over face and neck.']):
    b+=text('sansr',l,40,bx,1070+i*62,GREEN,0.01)
b+=text('sans','ROSENWYNSKIN.COM',36,bx,1420,STONE,0.2)
b+=rose(bx,1600,46,GREEN,CHALK,GREEN)
save('label-full-2268x2665.svg',svg(W,H,b))
save('label-preview-on-chalk.svg',svg(W,H,b,CHALK))

# ---------- BOX 4133 x 5909 ----------
W,H=4133,5909; X0,X1,X2=2272,3259,4133; Y0,Y1=1151,4770  # front panel C, side panel D (estimated)
b=f'<rect x="{X0}" y="0" width="{X2-X0}" height="{Y1}" fill="{GREEN}"/>'
c=(X0+X1)/2
b+=rose(c,2050,120,CLAY,GREEN,CLAY)
b+=text('serif','ROSENWYN',118,c,2420,CHALK,0.14)
b+=f'<rect x="{c-90}" y="2480" width="180" height="4" fill="{CLAY}"/>'
b+=text('sans','PEPTIDE AM/PM CREAM',40,c,2590,CHALK,0.22)
b+=text('serifi','Rested, not done.',80,c,4200,CLAY,0.01)
b+=text('sansr','50 ml  ·  1.69 fl oz',44,c,4400,CHALK,0.08)
s=(X1+X2)/2
b+=text('sans','THE COURSE',46,s,1750,CLAY,0.25)
steps=[('Tonight','Swap it in for your moisturiser'),('Week 2','First check-in'),('Week 6','Halfway photo'),('Week 12','Review photo')]
for i,(a,t) in enumerate(steps):
    y=2000+i*420
    b+=text('serif',a,92,s,y,CHALK,0.02)
    b+=text('sansr',t,38,s,y+70,CHALK,0.01)
b+=text('sans','ROSENWYNSKIN.COM',36,s,4400,CLAY,0.2)
# lid top: small mark
b+=rose(c,620,110,CLAY,GREEN,CLAY)
save('box-full-4133x5909.svg',svg(W,H,b))
save('box-preview-on-chalk.svg',svg(W,H,b,CHALK))
# logo files
save('logo-rose-clay.svg',svg(600,600,rose(300,300,250,CLAY,'#FFFFFF00',CLAY).replace('fill="#FFFFFF00"','fill="none"')))
save('logo-lockup-green.svg',svg(2000,900,rose(1000,260,150,CLAY,CHALK,CLAY)+text('serif','ROSENWYN',190,1000,700,GREEN,0.16)+f'<rect x="940" y="770" width="120" height="4" fill="{CLAY}"/>',CHALK))
print('ok')
