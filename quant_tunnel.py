import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20,20,1200)

V = np.exp(-(x/2)**2)*0.9

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(x,V,'r--',lw=2)

ax.set_xlim(-20,20)
ax.set_ylim(0,1.5)

line, = ax.plot([],[],lw=3)


def update(frame):

    x0 = -15 + 0.11*frame

    psi = np.exp(-(x-x0)**2/2)

    if frame > 110:
        transmitted = 0.25*np.exp(-(x-(0.08*frame))**2/2)
        psi += transmitted

    line.set_data(x,psi)

    return line,

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('quantum_tunneling.mp4', dpi=300)
plt.show()
