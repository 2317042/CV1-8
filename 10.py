#Change the color of a drawn shape in an image.
import cv2, numpy as np; img = np.zeros((400,400,3),np.uint8); cv2.rectangle(img,(50,50),(350,350),(255,0,0),5); cv2.imshow("Rectangle", img); cv2.waitKey(0)
