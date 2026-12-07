"""Find Lodestar threat pins in a P65 screenshot by diffing it with its clean twin.
Prints JSON: [{x, y, d, fit}] in screenshot pixels."""
import json, sys
from PIL import Image, ImageChops, ImageFilter
FITS = {"red": (255, 26, 26), "orange": (255, 124, 58), "yellow": (255, 208, 0),
        "green": (64, 191, 64), "grey": (124, 124, 124)}
def find(a, b, crop):
    A = Image.open(a).convert("RGB").crop(crop); B = Image.open(b).convert("RGB").crop(crop)
    m = ImageChops.difference(A, B).convert("L").point(lambda v: 255 if v > 40 else 0)
    m = m.filter(ImageFilter.MaxFilter(9))
    w, h = m.size; px = m.load(); seen = bytearray(w*h); out = []
    for y in range(h):
        for x in range(w):
            if px[x, y] and not seen[y*w+x]:
                st=[(x,y)]; seen[y*w+x]=1; xs=[]; ys=[]
                while st:
                    p=st.pop(); xs.append(p[0]); ys.append(p[1])
                    for q in ((p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)):
                        if 0<=q[0]<w and 0<=q[1]<h and px[q] and not seen[q[1]*w+q[0]]:
                            seen[q[1]*w+q[0]]=1; st.append(q)
                bw, bh = max(xs)-min(xs), max(ys)-min(ys)
                if bw < 25 or bh < 25: continue
                cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
                # colour vote over the ring band
                votes={k:0 for k in FITS}
                for yy in range(int(cy-bh/2), int(cy+bh/2)):
                    for xx in range(int(cx-bw/2), int(cx+bw/2)):
                        r,g,b=A.getpixel((xx,yy))
                        if max(r,g,b) < 90: continue
                        k=min(FITS,key=lambda k:sum((u-v)**2 for u,v in zip((r,g,b),FITS[k])))
                        if sum((u-v)**2 for u,v in zip((r,g,b),FITS[k])) < 2500: votes[k]+=1
                fit=max(votes,key=votes.get)
                out.append(dict(x=round(cx+crop[0]), y=round(cy+crop[1]), w=bw-8, h=bh-8, fit=fit, votes=votes[fit]))
    return out
if __name__ == "__main__":
    a, b = sys.argv[1], sys.argv[2]; crop = tuple(int(v) for v in sys.argv[3].split(","))
    print(json.dumps(find(a, b, crop)))
