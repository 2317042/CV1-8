#3a. Diffuse Reflection and Lambertian Shading Analysis Using a Python SimulationA book placed under a desk lamp appears bright when facing the light and gradually darker when tilted; describe how diffuse reflection governs this behavior using the Lambertian model, explain the role of surface normal and illumination angle, and demonstrate how a Python program can be used to plot intensity variation with respect to angle.
import numpy as np
import matplotlib.pyplot as plt
# Define the Lambertian reflection model
def lambertian_reflection(angle):
    return np.cos(np.radians(angle))
# Generate angles from 0 to 180 degrees
angles = np.linspace(0, 180, 100)   
# Calculate the intensity of reflected light using the Lambertian model
intensities = lambertian_reflection(angles)
# Plot the intensity variation with respect to angle
plt.figure(figsize=(10, 6))
plt.plot(angles, intensities, label='Lambertian Reflection', color='blue')
plt.title('Intensity Variation with Respect to Angle')
plt.xlabel('Angle (degrees)')
plt.ylabel('Intensity (normalized)')
plt.grid()
plt.legend()
plt.show()
