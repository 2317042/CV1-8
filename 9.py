
#Display text on an image using OpenCV.
import cv2, numpy as np; img = np.zeros((400,400,3),np.uint8); cv2.putText(img,"Hello OpenCV!",(50,200),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),2); cv2.imshow("Text", img); cv2.waitKey(0)