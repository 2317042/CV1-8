#4b. Hospitals use medical imaging systems to assist doctors in identifying abnormal regions in X-ray images.Write a Python program using OpenCV to annotate a medical X-ray image by drawing an ellipse around the suspected infected area, a rectangle marking the lung region, and adding text such as “Suspected Infection”. Explain the purpose of each annotation.
import cv2
# Load the medical X-ray image
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex4\\xray.jpg")
# Define the suspected infected area (ellipse parameters)
ellipse_center = (250, 300)  # Example center of the ellipse
ellipse_axes = (100, 50)  # Example axes lengths (major and minor)
ellipse_angle = 30  # Example rotation angle of the ellipse
# Draw an ellipse around the suspected infected area
cv2.ellipse(img, ellipse_center, ellipse_axes, ellipse_angle, 0, 360, (0, 0, 255), 2)  # Red ellipse
# Define the lung region (rectangle parameters)
lung_top_left = (150, 200)  # Example top-left corner of the rectangle
lung_bottom_right = (350, 400)  # Example bottom-right corner of the rectangle
# Draw a rectangle marking the lung region
cv2.rectangle(img, lung_top_left, lung_bottom_right, (0, 255, 0), 2)  # Green rectangle
# Add text annotation for the suspected infection   
cv2.putText(img, "Suspected Infection", (ellipse_center[0] - 50, ellipse_center[1] - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)  # Red text
# Display the annotated X-ray image 
cv2.imshow("Annotated X-ray Image", img)
cv2.waitKey(0)  
cv2.destroyAllWindows()
    