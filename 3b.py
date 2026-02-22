#3b. Comparative Study of Diffuse and Specular Reflection on Matte and Polished Surfaces Using Python.A laboratory experiment captures images of matte and polished objects under identical lighting; explain how diffuse reflection dominates matte surfaces while specular reflection dominates polished surfaces, and describe how Python can be used to plot and compare their intensity responses as a function of surface orientation.
import numpy as np
import matplotlib.pyplot as plt
# Define the diffuse reflection model (Lambertian)
def diffuse_reflection(angle):
    return np.cos(np.radians(angle))    
# Define the specular reflection model (Phong)
def specular_reflection(angle, shininess=10):
    return np.power(np.cos(np.radians(angle)), shininess)
# Generate angles from 0 to 180 degrees
angles = np.linspace(0, 180, 100)
# Calculate the intensity of reflected light for both models
diffuse_intensities = diffuse_reflection(angles)
specular_intensities = specular_reflection(angles)
# Plot the intensity variation for both diffuse and specular reflection
plt.figure(figsize=(10, 6))
plt.plot(angles, diffuse_intensities, label='Diffuse Reflection (Lambertian)', color='blue')
plt.plot(angles, specular_intensities, label='Specular Reflection (Phong)', color='red')
plt.title('Intensity Variation with Respect to Angle for Diffuse and Specular Reflection')      
plt.xlabel('Angle (degrees)')
plt.ylabel('Intensity (normalized)')
plt.grid()
plt.legend()
plt.show()
    
