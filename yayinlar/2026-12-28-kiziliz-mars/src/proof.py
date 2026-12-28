from cinema import *
M=Movie(512,288)
proof=Image.new("RGB",(4*384,6*216))
for i,t in enumerate([2,8,11,14,16,20,24,27,30,32,36,43,49,55,57,65,67,74,79.8,82,86,89,93,100]):
    im=M.r.render(*M.shot(t))
    ImageDraw.Draw(im).text((5,5),str(t),font=font(22,True))
    proof.paste(im.resize((384,216)),(i%4*384,i//4*216))
proof.save(ROOT/'kontrol'/'proof.jpg',quality=93)
