"""Map measured paper edges to a rectangle in a single resampling pass."""
from pathlib import Path
import cv2 as cv
import numpy as np
import rawpy
from scipy.interpolate import PchipInterpolator

root = Path(__file__).resolve().parents[1]
# Coordinates measured on 1000 px wide previews, left to right and top to bottom.
# Separate curves account for book curl and the hanging scroll's uneven mounting.
pages = [
    ('3856.RW2','shi',5640,2100,[33,34,35,35,35],[970,969,969,970,970],
     [167,169,170,170,169,168,167,167,166],[526,521,518,516,515,515,515,515,515]),
    ('3860.JPG','141',2370,3690,[175,174,174,175,177],[573,571,570,569,568],
     [16,17,17,18,20],[633,634,634,634,633]),
    ('3864.JPG','142',2394,3750,[434,434,434,435,435],[831,832,833,834,835],
     [27,22,21,22,22],[646,650,650,649,649]),
    ('3862.JPG','143',2388,3750,[143,145,148,152,156],[539,542,544,548,551],
     [16,13,10,7,9],[638,638,637,637,632]),
    ('3866.JPG','144',2376,3768,[429,430,431,433,434],[824,826,828,829,831],
     [20,15,14,15,16],[642,644,644,643,643])
]

def curve(values,t):
    return PchipInterpolator(np.linspace(0,1,len(values)),values)(t).astype('f')

def rectify(file,name,w,h,left,right,top,bottom):
    src = root/'originals'/('P100'+file)
    if file.endswith('RW2'):
        with rawpy.imread(str(src)) as raw:
            a = raw.postprocess(use_camera_wb=True)[:,:,::-1].copy()
    else:
        a = cv.imread(str(src))
    u,v = np.linspace(0,1,w,dtype='f')[None,:], np.linspace(0,1,h,dtype='f')[:,None]
    x = (1-u)*curve(left,v)+u*curve(right,v)
    y = (1-v)*curve(top,u)+v*curve(bottom,u)
    scale = a.shape[1]/1000
    out = cv.remap(a,x*scale,y*scale,cv.INTER_LANCZOS4)
    path = root/'extracts'
    path.mkdir(exist_ok=True)
    assert cv.imwrite(str(path/(name+'.png')),out)
    assert cv.imwrite(str(path/(name+'.jpg')),cv.resize(out,(w//2,h//2),interpolation=cv.INTER_AREA),[1,94])

if __name__ == '__main__':
    for page in pages:
        rectify(*page)

    # Leave a visible gutter between the four separate book plates.
    plates = [cv.resize(cv.imread(str(root/'extracts'/f'{n}.png')), (1188,1860),
                        interpolation=cv.INTER_AREA) for n in range(144,140,-1)]
    gap = np.full((1860,20,3),240,'uint8')
    spread = np.hstack([plates[0],gap,plates[1],gap,plates[2],gap,plates[3]])
    assert cv.imwrite(str(root/'extracts'/'hongyi.jpg'),spread,[1,96])
