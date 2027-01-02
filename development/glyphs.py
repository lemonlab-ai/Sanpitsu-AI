"""Segment registered columns and build occurrence-specific and Unicode outlines."""
from pathlib import Path
import json
import cv2 as cv
import numpy as np
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parents[1]
assets = root/'assets'
body = ''.join((assets/'wen/columns.txt').read_text('utf-8-sig').split()[1:20])
assert len(body)==260
title = '般若波羅蜜多心經'
# Index follows the Wen transcription for cross-edition lookup.
def layout(shi):
    if shi:
        cols = [title]+[body[i:i+12] for i in range(0,240,12)]+[body[240:242],
                ' '+body[242:246]+'  '+body[246:250],
                ' '+body[250:255]+' '+body[255:],title]
        xs = [1304,1258,1206,1156,1107,1056,1010,962,911,862,812,764,715,
              665,618,569,518,468,424,374,320,270,219,170,115]
        for i,(x,col) in enumerate(zip(xs,cols)):
            ys = np.linspace(49,472 if i<6 else 464,12)
            if 13<=i<=23: ys=[48,81,116,154,189,222,264,306,346,388,426,464]
            if i==18: ys=[49,80,114,150,185,217,262,304,345,386,424,460]
            if i==0: ys=[50,90,127,166,199,234,275,320]
            if i==24: ys=[49,85,121,156,187,224,253,281]
            yield 'shi',col,4*np.array([x]*len(ys)),4*np.array(ys)
    else:
        for j,(x,y,end) in enumerate([(340,62,543),(337,60,539),(342,64,545),(340,56,546)]):
            for k in range(7 if j<3 else 6):
                i=j*7+k
                col=' '+title if i==0 else body[10*i-10:10*i]
                yield str(141+j),col,np.linspace(x-50.5*k-(3 if j==3 else 0),x-50.5*k+(4 if j==3 else 0),10)/.16,np.linspace(y,end,10)/.16

def bounds(proj,mid,radius):
    p=int(round(mid))
    r=int(radius)
    idx=np.arange(p-r,p+r+1)
    cost=np.convolve(proj,[1,2,3,2,1],'same')[idx]
    return int(idx[np.argmin(cost+abs(idx-p)*.03)])

def clean(mask):
    count,labels,stats,_=cv.connectedComponentsWithStats(mask)
    keep=stats[:,4]>=9
    keep[0]=False
    return keep[labels].astype('uint8')*255

def contours(mask):
    out=[]
    for c in cv.findContours(mask,cv.RETR_TREE,cv.CHAIN_APPROX_SIMPLE)[0]:
        pts=cv.approxPolyDP(c,.65,True)[:,0]
        if len(pts)>=3:
            out.append(pts.tolist())
    return out

def font(folder,name,records,shapes):
    builder=FontBuilder(1024,isTTF=True)
    glyphs={'.notdef':TTGlyphPen(None).glyph()}
    cmap={}
    metrics={'.notdef':(1024,0)}
    for i,(a,shape) in enumerate(zip(records,shapes)):
        key=f'form{i:03}'
        pen=TTGlyphPen(None)
        for points in shape:
            # OpenCV external contours are counterclockwise after y inversion.
            for j,(x,y) in enumerate(reversed(points)):
                (pen.lineTo if j else pen.moveTo)((4*x,896-4*y))
            pen.closePath()
        glyphs[key]=pen.glyph()
        metrics[key]=(1024,min(x for part in shape for x,y in part)*4)
        cmap.setdefault(ord(a['c']),key)
        cmap[0xe000+i]=key
    for alias,original in [('咒','呪'),('挂','罣')]:
        cmap[ord(alias)]=cmap[ord(original)]
    builder.setupGlyphOrder(list(glyphs))
    builder.setupCharacterMap(cmap)
    builder.setupGlyf(glyphs)
    builder.setupHorizontalMetrics(metrics)
    builder.setupHorizontalHeader(ascent=896,descent=-128)
    builder.setupVerticalMetrics({k:(1024,896-getattr(g,'yMax',0)) for k,g in glyphs.items()})
    builder.setupVerticalHeader(ascent=512,descent=-512)
    builder.setupNameTable(dict(familyName=name,styleName='Regular',fullName=name+' Regular',
                                psName=name.replace(' ','')+'-Regular',version='Version 1.000'))
    builder.setupOS2(sTypoAscender=896,sTypoDescender=-128,usWinAscent=896,usWinDescent=128)
    builder.setupPost()
    builder.save(folder/'heart.ttf')
    builder.font.flavor='woff2'
    builder.save(folder/'heart.woff2')
    for ext in ['ttf','woff2']:
        with TTFont(folder/('heart.'+ext)) as f:
            assert f.getBestCmap()==cmap
            assert all(f['glyf'][k].numberOfContours>0 for k in list(glyphs)[1:])
    print(name,len(records),len(set(a['c'] for a in records)))

def build(edition):
    shi=edition=='shi'
    folder=assets/edition
    variants=['original','ink','slim']
    for v in variants: (folder/v).mkdir(parents=True,exist_ok=True)
    records,shapes,cols=[],[],[]
    last=None
    proof=np.full((14*76,20*76),255,'uint8')
    for col,(page,line,xs,ys) in enumerate(layout(shi)):
        cols.append(line)
        if page!=last:
            last=page
            image=cv.imread(str(root/'extracts'/(page+'.png')))
            gray=cv.cvtColor(image,cv.COLOR_BGR2GRAY)
            smooth=cv.GaussianBlur(gray,(0,0),.8 if shi else 1.35)
            signal=cv.subtract(cv.GaussianBlur(gray,(0,0),14),smooth)
            mask=signal>(29 if shi else 16)
        for row,ch in enumerate(line):
            if ch==' ':continue
            x,y=int(xs[row]),int(ys[row])
            dx,dy=(96,76) if shi else (156,165)
            px=mask[y-dy+15:y+dy-15].sum(0)
            l,r=[bounds(px,x+s*dx,dx*.17) for s in (-1,1)]
            py=mask[:,l:r].sum(1)
            top=(ys[row-1]+y)/2 if row else y-dy
            bot=(ys[row+1]+y)/2 if row+1<len(ys) else y+dy
            t,b=[bounds(py,p,dy*.32) for p in (top,bot)]
            a=signal[t:b,l:r]
            m=clean(mask[t:b,l:r].astype('uint8'))
            # Discard isolated paper flecks far from the ink before centering.
            count,labels,stats,_=cv.connectedComponentsWithStats(m)
            strong=stats[:,4]>(48 if shi else 65)
            strong[0]=False
            dist=cv.distanceTransform((~strong[labels]).astype('uint8'),cv.DIST_L2,5)
            for k in range(1,count):
                if not strong[k] and dist[labels==k].min()>(29 if shi else 44):
                    m[labels==k]=0
            xx,yy,w,h=cv.boundingRect(m)
            assert w*h and min(xx,yy,r-l-xx-w,b-t-yy-h)>=2, (page,col,row)

            side=max(w+12,h+12,160 if shi else 235)
            tf=np.array([[1,0,side/2-xx-w/2],[0,1,side/2-yy-h/2]])*(256/side)
            raw=cv.warpAffine(image[t:b,l:r],tf,(256,256),borderMode=cv.BORDER_REPLICATE)
            alpha=np.clip((a.astype('f')-(15 if shi else 9))*(4 if shi else 6),0,255)
            alpha[cv.dilate(m,np.ones((5,5),'uint8'))==0]=0
            ink=cv.warpAffine(alpha.astype('uint8'),tf,(256,256))
            slim=cv.erode(ink,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
            slim=cv.max(slim,(ink*.38).astype('uint8'))
            shape=contours(clean((ink>100).astype('uint8')))
            shapes.append(shape)
            i=len(records)
            pics=[]
            for v,pic in zip(variants,[raw,ink,slim]):
                if v!='original':
                    pic=cv.merge([np.zeros_like(pic)]*3+[pic])
                dest=folder/v/f'{i+1:03}.webp'
                assert cv.imwrite(str(dest),pic,[cv.IMWRITE_WEBP_QUALITY,96])
                pics.append(dest.relative_to(root).as_posix())
            records.append(dict(c=ch,col=col,row=row,source=page,box=[l,t,r,b],pics=pics,
                paths=['M'+'L'.join(f'{x} {y}' for x,y in p)+'Z' for p in shape],
                tf='translate(0 0)',method='校正圖 '+page+' · 墨跡輪廓'))
            u,v=i%20*76,i//20*76
            proof[v:v+72,u:u+72]=cv.resize(255-ink,(72,72),interpolation=cv.INTER_AREA)
    assert ''.join(a['c'] for a in records)==title+body+(title if shi else '')
    (folder/'columns.txt').write_text('\n'.join(cols),'utf8')
    (folder/'glyphs.js').write_text(f'const {edition.upper()} = '+json.dumps(records,ensure_ascii=False,separators=(',',':'))+';','utf8')
    cv.imwrite(str(root/'extracts'/(edition+'-proof.jpg')),proof,[1,96])
    font(folder,'Sanpitsu Shi Shiyu' if shi else 'Sanpitsu Hongyi',records,shapes)

if __name__=='__main__':
    for edition in ['shi','hongyi']: build(edition)
