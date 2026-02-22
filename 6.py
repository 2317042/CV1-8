#6. An intelligent image enhancement system must improve the quality of low-contrast noisy images by loading the input RGB image, converting it into an appropriate color space (HSV/YCbCr) to separate luminance and chrominance information, extracting the luminance channel for brightness-based processing, applying histogram equalization to enhance contrast, performing convolution using suitable kernels for feature enhancement, applying Gaussian and median smoothing filters to reduce noise, computing image gradients using Sobel and Prewitt operators to identify intensity variations, and finally applying edge detection techniques such as Canny and Sobel to extract clear object boundaries for accurate visual interpretation and further computer vision analysis.
import cv2, numpy as np
# Load the input RGB image
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex6\\low_contrast_noisy_image.jpg")
# Convert the image to YCbCr color space to separate luminance and chrominance information  
ycbcr = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
# Extract the luminance channel for brightness-based processing
luminance_channel = ycbcr[:, :, 0]
# Apply histogram equalization to enhance contrast
equalized_luminance = cv2.equalizeHist(luminance_channel)
# Perform convolution using a suitable kernel for feature enhancement (e.g., sharpening kernel)
sharpening_kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
sharpened_luminance = cv2.filter2D(equalized_luminance, -1, sharpening_kernel)
# Apply Gaussian smoothing filter to reduce noise
gaussian_smoothed = cv2.GaussianBlur(sharpened_luminance, (5, 5), 0)
# Apply median smoothing filter to further reduce noise
median_smoothed = cv2.medianBlur(gaussian_smoothed, 5)
# Compute image gradients using Sobel operator to identify intensity variations 
sobel_x = cv2.Sobel(median_smoothed, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(median_smoothed, cv2.CV_64F, 0, 1, ksize=3)
# Compute image gradients using Prewitt operator to identify intensity variations   
prewitt_x = cv2.filter2D(median_smoothed, -1, np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]]))
prewitt_y = cv2.filter2D(median_smoothed, -1, np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]]))
# Apply Canny edge detection to extract clear object boundaries     
edges_canny = cv2.Canny(median_smoothed, 100, 200)
# Apply Sobel edge detection to extract clear object boundaries 
edges_sobel = cv2.Sobel(median_smoothed, cv2.CV_64F, 1, 1, ksize=3)
# Display the original image and the processed images
cv2.imshow("Original Image", img)
cv2.imshow("Equalized Luminance", equalized_luminance)
cv2.imshow("Sharpened Luminance", sharpened_luminance)
cv2.imshow("Gaussian Smoothed", gaussian_smoothed)
cv2.imshow("Median Smoothed", median_smoothed)
cv2.imshow("Sobel Edges", edges_sobel)
cv2.imshow("Canny Edges", edges_canny)
cv2.waitKey(0)  
cv2.destroyAllWindows()
    