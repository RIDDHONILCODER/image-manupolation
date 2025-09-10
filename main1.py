import cv2
import matplotlib.pyplot as plt
image=cv2.imread('car image.jpg')
#converting bgr to rgb
imagergb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
print(image.shape)
h,w=image.shape[:2]
centerpoint=(w//2,h//2)
m=cv2.getRotationMatrix2D(centerpoint,45,1)
roatedimage=cv2.warpAffine(image,m,(w,h))
roatedimagergb=cv2.cvtColor(roatedimage,cv2.COLOR_BGR2RGB)
plt.imshow(roatedimage)
plt.title(roatedimagergb)
plt.show()