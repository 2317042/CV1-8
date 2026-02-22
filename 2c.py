#2c. Detection of Circular and Rectangular Objects using Geometric Primitives.An industrial conveyor belt image contains bolts and washers; describe how geometric primitives such as rectangles and circles are detected using edge detection, contour analysis, and Hough Transform to classify and count objects.
import cv2, numpy as np
# Load the image of the conveyor belt
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex2\\conveyor_belt.jpg")
# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Apply Gaussian blur to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
# Perform edge detection using Canny
edges = cv2.Canny(blurred, 50, 150)
# Find contours in the edged image
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Initialize counters for bolts and washers
bolt_count = 0
washer_count = 0
# Loop through the contours to classify and count objects
for contour in contours:
    # Approximate the contour to a polygon
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    # Classify objects based on the number of vertices in the approximated contour
    if len(approx) >= 4:  # Assuming bolts are rectangular
        bolt_count += 1
        cv2.drawContours(img, [approx], -1, (0, 255, 0), 2)  # Draw green contours for bolts
    elif len(approx) < 4:  # Assuming washers are circular
        washer_count += 1
        cv2.drawContours(img, [approx], -1, (255, 0, 0), 2)  # Draw blue contours for washers
# Display the original image with detected contours
cv2.imshow("Detected Objects", img) 
cv2.waitKey(0)
# Print the counts of bolts and washers
print(f"Number of bolts detected: {bolt_count}")
print(f"Number of washers detected: {washer_count}")
        