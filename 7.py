#7. Perform 2D Feature-Based Image Alignment Using Feature Matching.A cultural heritage organization is digitizing historical photographs of a monument taken at different times and from slightly different viewpoints, resulting in misalignment due to rotation, translation, and scale changes. Given two 2D images of the same monument, design and implement a 2D feature-based alignment approach to align the second image with the first by detecting distinctive features, extracting descriptors, matching corresponding features, estimating an appropriate geometric transformation (affine or homography), and applying the transformation to obtain a properly aligned output image, while displaying the detected features, matched points, and final aligned result.
import cv2, numpy as np
# Load the two images of the monument   
img1 = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex7\\monument1.jpg")
img2 = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex7\\monument2.jpg")  
# Convert the images to grayscale for feature detection
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
# Initialize the SIFT feature detector
sift = cv2.SIFT_create()
# Detect keypoints and compute descriptors for both images  
keypoints1, descriptors1 = sift.detectAndCompute(gray1, None)
keypoints2, descriptors2 = sift.detectAndCompute(gray2, None)   
# Use FLANN-based matcher to find matches between the descriptors
FLANN_INDEX_KDTREE = 1
index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
search_params = dict(checks=50)
flann = cv2.FlannBasedMatcher(index_params, search_params)
matches = flann.knnMatch(descriptors1, descriptors2, k=2)   
# Apply Lowe's ratio test to filter good matches
good_matches = []
for m, n in matches:
    if m.distance < 0.7 * n.distance:
        good_matches.append(m)
# Extract the matched keypoints' coordinates
if len(good_matches) > 4:  # Ensure there are enough matches to compute
    src_pts = np.float32([keypoints1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    dst_pts = np.float32([keypoints2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)    
    # Estimate the homography transformation using RANSAC
    M, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
    # Apply the homography transformation to align img2 with img1
    aligned_img = cv2.warpPerspective(img2, M, (img1.shape[1], img1.shape[0]))    
    # Draw matches and display the results
    matched_img = cv2.drawMatches(img1, keypoints1, img2, keypoints2, good_matches, None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    cv2.imshow("Matched Features", matched_img)
    cv2.imshow("Aligned Image", aligned_img)
    cv2.waitKey(0)
else:
    print("Not enough matches found to compute homography.")

        