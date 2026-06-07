import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

plt.style.use('dark_background')

fig, ax = plt.subplots(figsize=(7,7))

ax.set_xlim(-5,5)
ax.set_ylim(-5,5)



def update(frame):

    ax.clear()

    theta = frame/20

    A = np.array([-2,0])
    B = np.array([0,np.sin(theta)])
    C = np.array([0,-np.sin(theta)])

    ax.plot(A[0],A[1],'wo',ms=15)
    ax.plot(B[0],B[1],'co',ms=15)
    ax.plot(C[0],C[1],'co',ms=15)

    ax.plot([B[0],C[0]],[B[1],C[1]],'w-')
    ax.plot([A[0],0],[A[1],0],'r--',lw=2)

    ax.text(-1,0.3,'R')
    ax.text(0,0,'r')

    ax.set_xlim(-5,5)
    ax.set_ylim(-5,5)

ani = FuncAnimation(fig, update, frames=220, interval=40)

ani.save('jacobi_coordinates.mp4', dpi=300)
plt.show()
