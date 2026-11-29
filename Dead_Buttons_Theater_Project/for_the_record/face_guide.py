from PIL import Image, ImageDraw
from pathlib import Path
im=Image.open('Vintage Office Webcam Quartet.png').convert('RGB')
boxes={'B':(335,165,500,298),'P':(1128,142,1240,262),'H':(337,618,493,753),'K':(1128,608,1250,742)}
board=Image.new('RGB',(700,540),'#eee4cd');d=ImageDraw.Draw(board)
for i,(n,(x,y,r,b)) in enumerate(boxes.items()):
 crop=im.crop((x,y,r,b)).resize(((r-x)*2,(b-y)*2))
 a=(i%2)*350;c=(i//2)*270
 board.paste(crop,(a,c));d.text((a+3,c+2),f'{n}   {x} / {y}',fill='white',stroke_width=1,stroke_fill='black')
 for xx in range(((x+9)//10)*10,r,10):
  gx=a+(xx-x)*2;d.line((gx,c+22,gx,c+25),fill='cyan');
  if xx%20==0:d.text((gx-8,c+8),str(xx),fill='white',stroke_width=1,stroke_fill='black')
 for yy in range(((y+9)//10)*10,b,10):
  gy=c+(yy-y)*2;d.line((a+1,gy,a+6,gy),fill='cyan')
  if yy%20==0:d.text((a+5,gy),str(yy),fill='white',stroke_width=1,stroke_fill='black')
board.save('face-guide.jpg')
