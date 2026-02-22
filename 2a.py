#2a. Road Sign Alignment using Translation, Rotation, and Scaling.A traffic surveillance camera captures a road sign that appears rotated, scaled, and shifted due to camera tilt and vehicle motion; correct the orientation and size using translation, rotation, and scaling, derive the combined homogeneous transformation matrix, and show intermediate and final outputs.
import cv2, numpy as np
# Load the image of the road sign
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex2\\road_sign.jpg")
# Define the center of the image for rotation and scaling
center = (img.shape[1]//2, img.shape[0]//2)
# Define the rotation angle (in degrees) and scaling factor
angle = -30  # Rotate 30 degrees counterclockwise
scale = 1.5  # Scale up by a factor of 1.5
# Create the rotation matrix
M_rotation = cv2.getRotationMatrix2D(center, angle, scale)
# Define the translation values (shift in x and y directions)
tx, ty = 50, 30  # Shift right by 50 pixels and down
# Create the translation matrix
M_translation = np.array([[1, 0, tx], [0, 1, ty]], dtype=np.float32)
# Combine the rotation and translation matrices into a single homogeneous transformation matrix
M_combined = np.dot(M_translation, np.vstack([M_rotation, [0, 0, 1]]))
# Apply the combined transformation to the image
transformed_img = cv2.warpAffine(img, M_combined[:2], (img.shape[1], img.shape[0]))
# Display the original and transformed images
cv2.imshow("Original Image", img)
