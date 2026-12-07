from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
f=TTFont('/tmp/cor/package/files/cormorant-latin-600-italic.woff')
gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; hmtx=f['hmtx']
size=67.02; s=size/upm
# (text, x, letter-spacing em) from the original SVG tspans
spans=[("i",0,0),("P",16.55,-.02),("en",50,0),("n",105.22,0),("e",137.26,0),("dIt Publishi",160.45,0),("n",445.09,0),("g",476.32,0)]
ox,oy=119.27,357.68
paths=[]; ends=[]
for text,x,ls in spans:
    cx=x
    for ch in text:
        g=cmap[ord(ch)]
        pen=SVGPathPen(gs)
        tp=TransformPen(pen,(s,0,0,-s,ox+cx,oy))
        gs[g].draw(tp)
        d=pen.getCommands()
        if d: paths.append(d)
        cx+=hmtx[g][0]*s+ls*size
    ends.append((text,x,cx))
for e in ends: print(e)
open('text_d.txt','w').write(" ".join(paths))
