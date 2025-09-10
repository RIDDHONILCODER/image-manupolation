import cv2
import matplotlib.pyplot as plt
image=cv2.imread('car image.jpg')
#converting bgr to rgb
imagergb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(imagergb)
plt.title('rgb image')
plt.show()
#converting the image to grayscale
imagegray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(imagegray)
plt.title('gray image')
plt.show()
cropedimage=image[100:300,200:400]
cropedrgb=cv2.cvtColor(cropedimage,cv2.COLOR_BGR2RGB)
plt.imshow(cropedrgb)
plt.title('croped image')
plt.show()