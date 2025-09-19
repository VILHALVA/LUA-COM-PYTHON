import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

frames = 100
radius_orbit = 5
moon_radius = 0.5

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-7, 7)
ax.set_ylim(-7, 7)
ax.set_aspect('equal')
ax.axis('off')

earth = plt.Circle((0, 0), 0.6, color='blue')
ax.add_patch(earth)

moon = plt.Circle((0, 0), moon_radius, color='gray')
ax.add_patch(moon)

face_marker, = ax.plot([], [], 'o', color='black')

def update(frame):
    angle = 2 * np.pi * frame / frames

    x = radius_orbit * np.cos(angle)
    y = radius_orbit * np.sin(angle)
    moon.center = (x, y)

    face_x = x + moon_radius * np.cos(angle + np.pi)
    face_y = y + moon_radius * np.sin(angle + np.pi)
    face_marker.set_data([face_x], [face_y])  

    return moon, face_marker

ani = animation.FuncAnimation(fig, update, frames=frames, interval=100)

plt.show()  
