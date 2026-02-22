#2e. Primitive-Based Object Normalization using Geometric Transformations.After detecting geometric primitives (circles or rectangles) in an image, explain how geometric transformations are applied to normalize the detected objects for recognition.
import cv2, numpy as np
# Load the image containing geometric shapes
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex2\\shapes.jpg")
# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Apply Gaussian blur to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
# Perform edge detection using Canny    
edges = cv2.Canny(blurred, 50, 150)
# Find contours in the edged image  
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Loop through the contours to normalize detected objects
for contour in contours:
    # Approximate the contour to a polygon
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    # Normalize the detected object based on its shape
    if len(approx) == 3:  # Triangle
        # Apply an affine transformation to normalize the triangle
        pts_src = np.float32(approx.reshape(-1, 2))
        pts_dst = np.float32([[0, 0], [100, 0], [50, 86]])  # Normalized triangle vertices
        M_affine = cv2.getAffineTransform(pts_src, pts_dst)
        normalized_triangle = cv2.warpAffine(img, M_affine, (100, 100))
        cv2.imshow("Normalized Triangle", normalized_triangle)
    elif len(approx) == 4:  # Rectangle or Square
        # Apply a perspective transformation to normalize the rectangle
        pts_src = np.float32(approx.reshape(-1, 2))
        pts_dst = np.float32([[0, 0], [100, 0], [100, 100], [0, 100]])  # Normalized rectangle vertices
        M_perspective = cv2.getPerspectiveTransform(pts_src, pts_dst)
        normalized_rectangle = cv2.warpPerspective(img, M_perspective, (100, 100))
        cv2.imshow("Normalized Rectangle", normalized_rectangle)
    elif len(approx) > 4:  # Circle or other shapes
        # Apply a circular normalization using Hough Circle Transform
        circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, dp=1.5, minDist=20,
                                   param1=50, param2=30, minRadius=10, maxRadius=50)
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for i in circles[0,:]:
                center = (i[0], i[1])
                radius = i[2]
                normalized_circle = img[center[1]-radius:center[1]+radius, center[0]-radius:center[0]+radius]
                cv2.imshow("Normalized Circle", normalized_circle)
cv2.waitKey(0)
