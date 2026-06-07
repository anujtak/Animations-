import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

E = np.linspace(0,1,100)
P = 1/(1+np.exp(-(E-0.5)*12))

fig, ax = plt.subplots(figsize=(8,5))

ax.set_xlim(0,1)
ax.set_ylim(0,1)

line, = ax.plot([],[],'o-',lw=2)


def update(frame):

    line.set_data(E[:frame],P[:frame])

    return line,

ani = FuncAnimation(fig, update, frames=100, interval=50)

ani.save('reaction_probability.mp4', dpi=300)
plt.show()
