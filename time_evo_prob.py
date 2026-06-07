import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-10,10,300)
y = np.linspace(-10,10,300)

X,Y = np.meshgrid(x,y)

fig, ax = plt.subplots(figsize=(7,7))


def update(frame):

    ax.clear()

    x0 = -6 + 0.08*frame

    Z = np.exp(-((X-x0)**2 + Y**2)/4)

    ax.imshow(Z, extent=[-10,10,-10,10], origin='lower')

    ax.set_title(f'Time Step = {frame}')

ani = FuncAnimation(fig, update, frames=200, interval=40)

ani.save('probability_density.mp4', dpi=300)
plt.show()
