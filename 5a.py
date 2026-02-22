#5a. Counting Bacterial Colonies in Petri Dish Images: In this case study, microbiologists analyze Petri dish images to automatically count bacterial colonies by first loading the Petri dish image and cropping the circular dish region to remove unnecessary background, then resizing the cropped image for uniform processing and improved efficiency, applying binary thresholding to clearly isolate bacterial colonies from the background, performing blob detection to identify individual colonies, and finally counting and labeling each detected colony on the image to obtain an accurate and visual representation of bacterial growth.
import cv2, numpy as np
# Load the Petri dish image
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex5\\petri_dish.jpg")
# Convert the image to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Apply Gaussian blur to reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
# Perform edge detection using Canny
edges = cv2.Canny(blurred, 50, 150)
# Find contours in the edged image  
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# Loop through the contours to find the circular dish region
for contour in contours:
    # Approximate the contour to a polygon
    epsilon = 0.02 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    # Check if the approximated contour has more than 8 vertices (indicating a circular shape)
    if len(approx) > 8:
        # Crop the circular dish region from the original image
        x, y, w, h = cv2.boundingRect(approx)
        cropped_img = img[y:y+h, x:x+w]
        break
# Resize the cropped image for uniform processing
resized_img = cv2.resize(cropped_img, (500, 500))
# Convert the resized image to grayscale
resized_gray = cv2.cvtColor(resized_img, cv2.COLOR_BGR2GRAY)
# Apply binary thresholding to isolate bacterial colonies
_, binary_img = cv2.threshold(resized_gray, 127, 255, cv2.THRESH_BINARY_INV)
# Perform blob detection to identify individual colonies    
params = cv2.SimpleBlobDetector_Params()
params.filterByArea = True  
params.minArea = 50  # Minimum area of a colony
params.maxArea = 5000  # Maximum area of a colony
detector = cv2.SimpleBlobDetector_create(params)
keypoints = detector.detect(binary_img) 
# Count and label each detected colony on the image
colony_count = len(keypoints)
for idx, keypoint in enumerate(keypoints):
    x, y = int(keypoint.pt[0]), int(keypoint.pt[1])
    cv2.circle(resized_img, (x, y), int(keypoint.size / 2), (0, 255, 0), 2)  # Draw green circles around colonies
    cv2.putText(resized_img, f"Colony {idx+1}", (x - 20, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)  # Add labels for colonies
# Display the final annotated image with colony count
cv2.putText(resized_img, f"Total Colonies: {colony_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)  # Add total colony count label
cv2.imshow("Annotated Petri Dish Image", resized_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
