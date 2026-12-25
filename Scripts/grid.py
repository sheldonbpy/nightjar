from PIL import Image
import sys
fs=sys.argv[1:]; n=len(fs); c=3 if n>4 else 2; w=1920//c; h=w*9//16; o=Image.new('RGB',(1920,h*((n+c-1)//c)))
for i,f in enumerate(fs):
  try: o.paste(Image.open('shots/%s.png'%f).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
  except Exception as e: print(f,'missing')
o.save('shots/grid.jpg',quality=88)
