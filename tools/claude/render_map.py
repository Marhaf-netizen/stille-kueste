# usage: render_map.py ROOT LAYOUT_ID OUT.png [--grid]
import sys,json,struct
from PIL import Image
root,lid,out=sys.argv[1:4]; grid='--grid' in sys.argv
L=[l for l in json.load(open(root+'/data/layouts/layouts.json'))['layouts'] if l.get('id')==lid][0]
hdr=open(root+'/src/data/tilesets/headers.h').read()
def tsdir(sym):
    import re
    name=sym.replace('gTileset_','')
    # find path from graphics.h
    g=open(root+'/src/data/tilesets/graphics.h').read()
    import os
    for base in ('primary','secondary'):
        cand=root+'/data/tilesets/%s/'%base+re.sub(r'(?<!^)([A-Z])',r'_\1',name).lower()
        if os.path.isdir(cand): return cand
    m=re.search(r'gTilesetTiles_%s\[\]\s*=\s*INCGFX_U32\("([^"]+)/tiles'%name,g) or re.search(r'gTilesetTiles_%s\[\]\s*=\s*INCBIN_U32\("([^"]+)/tiles'%name,g)
    return root+'/'+m.group(1)
def load(sym):
    d=tsdir(sym); im=Image.open(d+'/tiles.png'); 
    pals=[]
    for i in range(16):
        try:
            lines=open(d+'/palettes/%02d.pal'%i).read().split('\n')[3:19]
            pals.append([tuple(map(int,l.split())) for l in lines if l.strip()])
        except: pals.append([(0,0,0)]*16)
    mt=open(d+'/metatiles.bin','rb').read()
    return im,pals,[struct.unpack_from('<8H',mt,i*16) for i in range(len(mt)//16)]
P=load(L['primary_tileset']); S=load(L['secondary_tileset'])
FR=L['primary_tileset'].endswith('_Frlg')
NP=640 if FR else 512; NPAL=7 if FR else 6
pals=P[1][:NPAL]+S[1][NPAL:13]+P[1][13:]
def tile(idx):
    im=P[0] if idx<NP else S[0]; i=idx if idx<NP else idx-NP
    w=im.width//8
    return im.crop(((i%w)*8,(i//w)*8,(i%w)*8+8,(i//w)*8+8)) if i < w*(im.height//8) else None
cache={}
def meta(mid):
    if mid in cache: return cache[mid]
    m=(P[2] if mid<NP else S[2]); i=mid if mid<NP else mid-NP
    img=Image.new('RGBA',(16,16),(0,0,0,255))
    if i<len(m):
        for layer in range(2):
            for k in range(4):
                v=m[i][layer*4+k]; t=tile(v&0x3ff)
                if t is None: continue
                pal=pals[(v>>12)&15]; px=t.load(); ti=Image.new('RGBA',(8,8))
                for y in range(8):
                    for x in range(8):
                        c=px[x,y]
                        ti.putpixel((x,y),(0,0,0,0) if (c==0 and layer) else pal[c]+(255,))
                if v&0x400: ti=ti.transpose(Image.FLIP_LEFT_RIGHT)
                if v&0x800: ti=ti.transpose(Image.FLIP_TOP_BOTTOM)
                img.alpha_composite(ti,((k%2)*8,(k//2)*8))
    cache[mid]=img; return img
W,H=L['width'],L['height']; b=open(root+'/'+L['blockdata_filepath'],'rb').read()
out_im=Image.new('RGBA',(W*16,H*16))
from PIL import ImageDraw
d=ImageDraw.Draw(out_im)
for y in range(H):
    for x in range(W):
        v=struct.unpack_from('<H',b,(y*W+x)*2)[0]
        out_im.paste(meta(v&0x3ff),(x*16,y*16))
        if grid and (v>>10)&3: d.rectangle([x*16+6,y*16+6,x*16+9,y*16+9],fill=(255,0,0))
if grid:
    for x in range(0,W,5): d.line([x*16,0,x*16,H*16],fill=(0,0,255))
    for y in range(0,H,5): d.line([0,y*16,W*16,y*16],fill=(0,0,255))
out_im.save(out)
