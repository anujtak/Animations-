import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

x = np.linspace(-20,20,1200)

fig, ax = plt.subplots(figsize=(10,5))

ax.axvline(0,color='red',ls='--',lw=2)

ax.set_xlim(-20,20)
ax.set_ylim(0,1.2)

line, = ax.plot([],[],lw=3)

text = ax.text(5,1,'Flux = 0',fontsize=14)


def update(frame):

    x0 = -15 + 0.14*frame

    psi = np.exp(-(x-x0)**2/2)

    flux = np.sum(psi[x>0])

    text.set_text(f'Flux = {flux:.2f}')

    line.set_data(x,psi)

    return line,text

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('flux_extraction.mp4', dpi=300)
plt.show()
