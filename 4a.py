#4a. An automated classroom attendance system captures images to identify students and faculty positions.Using OpenCV in Python, annotate a classroom image by drawing rectangles around student faces, adding text labels with roll numbers, and drawing a circle around the teacher’s position. Display the final annotated image.
import cv2
# Load the classroom image  
img = cv2.imread("C:\\Users\\ACER\\Desktop\\CV exercise\\ex4\\classroom.jpg")
# Define the positions of students and teacher (these should be determined based on the actual image)
student_positions = [(100, 150, 50, 50), (200, 150, 50, 50), (300, 150, 50, 50)]  # Example positions (x, y, width, height)
teacher_position = (400, 150, 50)  # Example position (x, y, radius)
# Annotate student faces with rectangles and text labels    
for idx, (x, y, w, h) in enumerate(student_positions):
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # Draw green rectangles around students
    cv2.putText(img, f"Roll No: {idx+1}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)  # Add roll number labels
# Annotate teacher's position with a circle
cv2.circle(img, (teacher_position[0], teacher_position[1]), teacher_position[2], (255, 0, 0), 2)  # Draw blue circle around teacher
cv2.putText(img, "Teacher", (teacher_position[0] - 30, teacher_position[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)  # Add label for teacher
# Display the final annotated image 
cv2.imshow("Annotated Classroom Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
