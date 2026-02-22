import math

# Given 3D joint coordinates
hip = (1.5, 2.2, 3.0)
knee = (1.8, 2.7, 3.6)
ankle = (2.1, 3.1, 4.2)

# Form 3D vectors
KH = (hip[0] - knee[0], hip[1] - knee[1], hip[2] - knee[2])
KA = (ankle[0] - knee[0], ankle[1] - knee[1], ankle[2] - knee[2])

# Compute dot product and magnitudes
dot = KH[0]*KA[0] + KH[1]*KA[1] + KH[2]*KA[2]
mag_KH = math.sqrt(sum(i*i for i in KH))
mag_KA = math.sqrt(sum(i*i for i in KA))

# Angle calculation
angle = math.degrees(math.acos(dot / (mag_KH * mag_KA)))

# Output
print("3D Knee Angle:", round(angle, 2))
print("SAFE Movement" if 120 <= angle <= 150 else "UNSAFE Movement")