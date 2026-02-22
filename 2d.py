#2d. Shape Classification using Polygonal Primitive Analysis.An image contains multiple geometric shapes such as circles, triangles, and rectangles; explain how contour extraction and polygon approximation are used to classify shapes based on primitive properties.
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
# Loop through the contours to classify shapes
for contour in contours:
    # Approximate the contour to a polygon
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    # Classify shapes based on the number of vertices in the approximated contour
    if len(approx) == 3:  # Triangle
        shape_name = "Triangle"
        color = (0, 255, 0)  # Green
    elif len(approx) == 4:  # Rectangle or Square
        shape_name = "Rectangle"
        color = (255, 0, 0)  # Blue
    elif len(approx) > 4:  # Circle or other shapes
        shape_name = "Circle"
        color = (0, 0, 255)  # Red
    else:
        shape_name = "Unknown"
        color = (255, 255, 255)  # White
    # Draw the contour and label the shape on the image
    cv2.drawContours(img, [approx], -1, color, 2)
    M = cv2.moments(contour)
    if M["m00"] != 0:
        cX = int(M["m10"] / M["m00"])
        cY = int(M["m01"] / M["m00"])
        cv2.putText(img, shape_name, (cX - 20, cY), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
# Display the original image with detected shapes
cv2.imshow("Detected Shapes", img)
cv2.waitKey(0)
