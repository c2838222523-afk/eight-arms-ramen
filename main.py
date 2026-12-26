"""Eight Arms, One Ticket Left - v1 simple sketch.
Warm kitchen background, one octopus chef, one steaming ramen bowl.
"""
import os, math
from PIL import Image, ImageDraw

W=H=1024
img=Image.new("RGB",(W,H),(255,214,165))
d=ImageDraw.Draw(img,"RGBA")
# wall / floor
d.rectangle([0,0,W,700],fill=(255,224,178))
d.rectangle([0,700,W,H],fill=(146,82,48))
# counter
d.rectangle([80,700,944,790],fill=(120,64,36))
d.rectangle([80,700,944,725],fill=(190,116,64))
# lamp
d.line([512,0,512,110],fill=(90,50,30),width=8)
d.polygon([(430,180),(594,180),(545,105),(479,105)],fill=(214,72,52))
d.ellipse([455,165,569,215],fill=(255,240,170))
# octopus body
d.ellipse([352,260,672,650],fill=(238,108,92),outline=(170,58,48),width=8)
# headband
d.rectangle([365,315,659,375],fill=(250,248,240))
d.ellipse([475,285,549,365],fill=(214,52,48))
d.polygon([(650,340),(730,300),(720,390)],fill=(250,248,240))
# eyes focused
for x in (445,560):
    d.ellipse([x,430,x+55,485],fill=(255,255,255))
    d.ellipse([x+16,445,x+40,475],fill=(35,25,25))
d.arc([475,500,550,555],15,165,fill=(120,40,35),width=7)
# cheeks
d.ellipse([395,500,455,540],fill=(255,150,135,180))
d.ellipse([575,500,635,540],fill=(255,150,135,180))
# tentacles simple
for pts in [[(380,600),(260,660),(180,620)],[(640,600),(760,660),(850,620)],[(430,640),(380,730),(300,740)],[(590,640),(650,730),(740,740)]]:
    d.line(pts,fill=(238,108,92),width=52,joint="curve")
    d.line(pts,fill=(255,150,130),width=14,joint="curve")
# bowl on counter
d.pieslice([392,650,632,800],0,180,fill=(38,92,120))
d.ellipse([392,645,632,705],fill=(255,226,160),outline=(38,92,120),width=8)
for i in range(5):
    x=430+i*38
    d.arc([x,655,x+55,695],0,180,fill=(232,170,70),width=6)
# steam
for x in (460,512,564):
    pts=[(x+18*math.sin(t/22),640-t) for t in range(0,130,8)]
    d.line(pts,fill=(255,255,255,190),width=10)
os.makedirs("/output",exist_ok=True)
img.save("/output/entry.png")
img.save(os.path.join(os.path.dirname(__file__),"entry.png"))
print("saved")
