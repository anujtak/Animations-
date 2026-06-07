import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20,20,1000)
barrier = np.exp(-(x/1.5)**2)*0.9

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(x, barrier, color='red')

ax.set_xlim(-20,20)
ax.set_ylim(0,1.2)

classical_dot, = ax.plot([], [], 'wo', ms=10)
quantum_line, = ax.plot([], [], lw=3)


def update(frame):

    x_class = -15 + 0.12*frame

    if x_class > -1:
        x_class = -1

    classical_dot.set_data([x_class],[0.1])

    x0 = -15 + 0.12*frame

    psi = np.exp(-(x-x0)**2/2)

    if frame > 120:
        psi += 0.3*np.exp(-(x-(0.06*frame))**2/2)

    quantum_line.set_data(x, psi)

    return classical_dot, quantum_line

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('classical_vs_quantum.mp4', dpi=300)
plt.show()
