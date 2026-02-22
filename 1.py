#.venv\Scripts\Activate.ps1
#python -m pip install --upgrade pip
#pip install opencv-python

#Display a blank image using OpenCV.
import cv2, numpy as np; cv2.imshow("Blank", np.zeros((400,400,3),np.uint8)); cv2.waitKey(0)