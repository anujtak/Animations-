import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20,20,1500)

fig, ax = plt.subplots(figsize=(10,5))

ax.set_xlim(-20,20)
ax.set_ylim(0,1.2)

line, = ax.plot([], [], lw=3)

barrier = np.exp(-(x/1.5)**2)*0.8
ax.plot(x, barrier, '--', color='red', alpha=0.7)


def packet(x,x0,sigma,k):
    return np.exp(-(x-x0)**2/(2*sigma**2))*np.exp(1j*k*x)


def update(frame):

    incoming = packet(x,-12+0.12*frame,1.5,2)

    reflected = 0.4*packet(x,-0.08*frame,1.7,-2)

    transmitted = 0.6*packet(x,-24+0.16*frame,1.5,2)

    psi = incoming

    if frame > 90:
        psi += reflected + transmitted

    y = np.abs(psi)**2

    line.set_data(x,y)
    return line,

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('wavepacket_splitting.mp4', dpi=300)
plt.show()
