#2b. Image Registration using Affine Transformation Two satellite images of the same region captured at different times are misaligned; explain how affine transformation using control points can be applied to align the images and validate the registration accuracy.
import cv2, numpy as np
# Load the two satellite images
img1 = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex2\\satellite1.jpg")
img2 = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex2\\satellite2.jpg")
# Define control points in the first image (img1) and their corresponding points in the second image (img2)
# These points should be manually selected based on identifiable features in both images        
pts_img1 = np.array([[100, 150], [200, 150], [150, 200]], dtype=np.float32)  # Example control points in img1
pts_img2 = np.array([[120, 170], [220, 170], [170, 220]], dtype=np.float32)  # Corresponding points in img2
# Compute the affine transformation matrix using the control points
M_affine = cv2.getAffineTransform(pts_img1, pts_img2)
# Apply the affine transformation to align img1 with img2
aligned_img = cv2.warpAffine(img1, M_affine, (img2.shape[1], img2.shape[0]))
# Display the original and aligned images
cv2.imshow("Original Image 1", img1)
cv2.imshow("Original Image 2", img2)
cv2.imshow("Aligned Image", aligned_img)
cv2.waitKey(0)
# Validate the registration accuracy by calculating the mean squared error (MSE) between the aligned image and the second image
mse = np.mean((aligned_img.astype("float") - img2.astype("float")) ** 2)
print(f"Mean Squared Error (MSE) between aligned image and img2: {mse:.2f}")

