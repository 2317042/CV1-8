#8a.) Skeleton-Based Pose Estimation for Arm Extension Analysis Using Python.A physiotherapy center develops a Python-based posture monitoring system using MediaPipe to track upper body joints during arm exercise, and you are given the 2D coordinates of Shoulder (120, 220), Elbow (150, 270), and Wrist (190, 320); write a Python program to compute the elbow joint angle using the vector dot product formula, determine whether the arm is correctly extended if the required angle range is 160°–180°, and display the result with proper interpretation.
import math

# Given joint coordinates
shoulder = (120, 220)
elbow = (150, 270)
wrist = (190, 320)

# Create vectors: ES and EW
vector_ES = (shoulder[0] - elbow[0], shoulder[1] - elbow[1])
vector_EW = (wrist[0] - elbow[0], wrist[1] - elbow[1])

# Dot product
dot_product = vector_ES[0]*vector_EW[0] + vector_ES[1]*vector_EW[1]

# Magnitudes of vectors
mag_ES = math.sqrt(vector_ES[0]**2 + vector_ES[1]**2)
mag_EW = math.sqrt(vector_EW[0]**2 + vector_EW[1]**2)

# Angle calculation (in degrees)
cos_theta = dot_product / (mag_ES * mag_EW)
angle = math.degrees(math.acos(cos_theta))

# Output results
print(f"Elbow Joint Angle: {angle:.2f} degrees")

# Arm extension validation
if 160 <= angle <= 180:
    print("Interpretation: Arm is correctly extended.")
else:
    print("Interpretation: Arm is NOT correctly extended.")