import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20, 20, 1200)

fig, ax = plt.subplots(figsize=(10,5))

ax.set_xlim(-20,20)
ax.set_ylim(0,1.2)
ax.set_xlabel('Reaction Coordinate')
ax.set_ylabel('Probability Density')

line, = ax.plot([], [], lw=3)


def gaussian(x, x0, sigma, k):
    psi = np.exp(-(x-x0)**2/(2*sigma**2)) * np.exp(1j*k*x)
    return np.abs(psi)**2


def update(frame):
    x0 = -15 + 0.15*frame
    sigma = 1 + 0.003*frame
    y = gaussian(x, x0, sigma, 2)

    line.set_data(x,y)
    return line,

ani = FuncAnimation(fig, update, frames=200, interval=40)

ani.save('wavepacket_propagation.mp4', dpi=300)
plt.show()
