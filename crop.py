"""python3 crop.py <banner jpg under img/banners> x1 y1 x2 y2 <name>   Saves crops/<name>.jpg; use it as "@name" in photos."""
import sys; from PIL import Image; from common import *
f,x1,y1,x2,y2,n=sys.argv[1:]; Image.open(f'{R}/img/banners/{f}').convert('RGB').crop(tuple(map(int,(x1,y1,x2,y2)))).save(f'{TOOLS}/crops/{n}.jpg',quality=94); print('crops/'+n+'.jpg')
