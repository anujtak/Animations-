import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20,20,1200)

mask = np.ones_like(x)
mask[np.abs(x)>15] = np.exp(-(np.abs(x[np.abs(x)>15])-15))

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(x,mask,'r--')

ax.set_xlim(-20,20)
ax.set_ylim(0,1.2)

line, = ax.plot([],[],lw=3)


def update(frame):

    x0 = -15 + 0.18*frame

    psi = np.exp(-(x-x0)**2/2)

    psi *= mask

    line.set_data(x,psi)

    return line,

ani = FuncAnimation(fig, update, frames=200, interval=40)

ani.save('absorbing_boundary.mp4', dpi=300)
plt.show()
