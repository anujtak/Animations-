import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-10,10,300)
y = np.linspace(-10,10,300)

X,Y = np.meshgrid(x,y)

PES = 0.05*(X**4 + Y**4) - 0.5*(X**2 + Y**2)

fig, ax = plt.subplots(figsize=(7,7))


def update(frame):

    ax.clear()

    ax.contourf(X,Y,PES,levels=40)

    x0 = -6 + 0.06*frame
    y0 = 2*np.sin(frame/30)

    ax.plot(x0,y0,'wo',ms=10)

    ax.set_xlim(-10,10)
    ax.set_ylim(-10,10)

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('reactive_scattering_pes.mp4', dpi=300)
plt.show()
