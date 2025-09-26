import os
import cv2
import PIL
from PIL import Image
images = ["images/image1.png", "images/image2.png", "images/image3.png", "images/image4.png", "images/image5.png"]
avg_height = 0
avg_width = 0
for file in images:
    img = Image.open(file)
    w,h = img.size
    avg_height += h
    avg_width +=w
avg_height = avg_height//5
avg_width = avg_width//5

for file in images:
    img = Image.open(file)
    new_image = img.resize((avg_width,avg_height),Image.Resampling.LANCZOS)
    print(new_image.size)
    new_image.save(file,quality = 95)
    
frame = cv2.imread(images[0])
h,w,l = frame.shape
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter("video.mov",fourcc,10,(w,h))

for file in images:
    video.write(cv2.imread(file))
    
cv2.destroyAllWindows()
video.release()