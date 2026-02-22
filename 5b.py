#5b. An automated vending machine system must detect and count coins placed on a tray by loading the coin image, cropping the region containing only the tray area to eliminate background noise, converting the cropped image to grayscale and applying Gaussian blur to reduce noise, using thresholding to segment the coins from the background, performing contour analysis to accurately detect the boundaries of each coin, and finally calculating and displaying the area of each detected coin for counting and verification purposes.
import cv2, numpy as np
# Load the coin image
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex5\\coins.jpg")
# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)            
# Apply Gaussian blur to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
# Perform edge detection using Canny    
edges = cv2.Canny(blurred, 50, 150)
# Find contours in the edged image  
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Loop through the contours to detect and count coins   
for contour in contours:
    # Approximate the contour to a polygon
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    # Check if the approximated contour has more than 8 vertices (indicating a circular shape)
    if len(approx) > 8:
        # Calculate the area of the detected coin
        area = cv2.contourArea(contour)
        # Draw the contour and label the area on the image
        cv2.drawContours(img, [approx], -1, (0, 255, 0), 2)  # Draw green contours for coins
        M = cv2.moments(contour)
        if M["m00"] != 0:
            cX = int(M["m10"] / M["m00"])
            cY = int(M["m01"] / M["m00"])
            cv2.putText(img, f"Area: {int(area)}", (cX - 20, cY), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)  # Add area label for coins            
# Display the original image with detected coins and their areas
cv2.imshow("Detected Coins", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
    