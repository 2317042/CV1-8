#Draw an ellipse on an image.
import cv2, numpy as np; img = np.zeros((400,400,3),np.uint8); cv2.ellipse(img,(200,200),(100,50),0,0,360,(255,255,0),5); cv2.imshow("Ellipse", img); cv2.waitKey(0)