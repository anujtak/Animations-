import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ============================================================
# TDWP DAMPING FUNCTION ANIMATION
# Minimal cinematic visualization
# ============================================================

plt.style.use("dark_background")

# ============================================================
# GRID
# ============================================================

x = np.linspace(-50, 50, 4000)

# ============================================================
# ABSORBING BOUNDARY MASK
# ============================================================

mask = np.ones_like(x)

left_abs = x < -35
right_abs = x > 35

mask[left_abs] = np.exp(-((x[left_abs] + 35)/3.5)**2)
mask[right_abs] = np.exp(-((x[right_abs] - 35)/3.5)**2)

# ============================================================
# FIGURE
# ============================================================

fig, ax = plt.subplots(figsize=(15, 5))

ax.set_xlim(-50, 50)
ax.set_ylim(-0.02, 1.2)

ax.set_xticks([])
ax.set_yticks([])

for spine in ax.spines.values():
    spine.set_visible(False)

# ============================================================
# ABSORBING REGIONS
# ============================================================

ax.axvspan(-50, -35,
           color='red',
           alpha=0.08)

ax.axvspan(35, 50,
           color='red',
           alpha=0.08)

# ============================================================
# INTERACTION BARRIER
# ============================================================

barrier = 0.22*np.exp(-(x/2.7)**2)

ax.plot(
    x,
    barrier,
    color='orange',
    lw=2,
    alpha=0.8
)

# ============================================================
# DIVIDING SURFACE
# ============================================================

ax.axvline(
    0,
    color='cyan',
    ls='--',
    lw=1.5,
    alpha=0.7
)

# ============================================================
# DAMPING PROFILE
# ============================================================

ax.plot(
    x,
    0.15*mask,
    color='magenta',
    lw=1.8,
    alpha=0.75
)

# ============================================================
# LABELS
# ============================================================

ax.text(
    -42,
    1.02,
    'ABSORBING\nREGION',
    color='red',
    fontsize=10,
    ha='center',
    alpha=0.8
)

ax.text(
    42,
    1.02,
    'ABSORBING\nREGION',
    color='red',
    fontsize=10,
    ha='center',
    alpha=0.8
)

ax.text(
    1,
    0.28,
    'Interaction\nRegion',
    color='orange',
    fontsize=10
)

# ============================================================
# ANALYSIS TEXT
# ============================================================

status_text = ax.text(
    -49,
    1.08,
    '',
    fontsize=11,
    color='white'
)

# ============================================================
# MAIN WAVE PACKET
# ============================================================

wave_main, = ax.plot(
    [],
    [],
    lw=3,
    color='deepskyblue'
)

# ============================================================
# GLOW EFFECTS
# ============================================================

wave_glow1, = ax.plot(
    [],
    [],
    lw=9,
    color='deepskyblue',
    alpha=0.06
)

wave_glow2, = ax.plot(
    [],
    [],
    lw=6,
    color='cyan',
    alpha=0.10
)

# ============================================================
# TRANSMITTED COMPONENT
# ============================================================

transmitted_line, = ax.plot(
    [],
    [],
    lw=2,
    color='lime',
    alpha=0.9
)

# ============================================================
# GAUSSIAN WAVE PACKET
# ============================================================

def gaussian_packet(x, x0, sigma, k):

    envelope = np.exp(-(x - x0)**2 / (2*sigma**2))

    oscillation = np.cos(k*x)

    return np.abs(envelope * oscillation)

# ============================================================
# UPDATE FUNCTION
# ============================================================

def update(frame):

    # --------------------------------------------------------
    # INCIDENT WAVE
    # --------------------------------------------------------

    x0 = -42 + 0.38*frame

    sigma = 1.7 + 0.0015*frame

    incident = gaussian_packet(
        x,
        x0,
        sigma,
        1.6
    )

    # --------------------------------------------------------
    # TRANSMITTED WAVE
    # --------------------------------------------------------

    transmitted = np.zeros_like(x)

    if frame > 90:

        xt = -5 + 0.50*(frame - 90)

        transmitted = 0.32*gaussian_packet(
            x,
            xt,
            2.3,
            1.6
        )

    # --------------------------------------------------------
    # TOTAL WAVEFUNCTION
    # --------------------------------------------------------

    psi = incident + transmitted

    # --------------------------------------------------------
    # APPLY ABSORBING MASK
    # --------------------------------------------------------

    damped_psi = psi * mask

    # --------------------------------------------------------
    # UPDATE MAIN WAVE
    # --------------------------------------------------------

    wave_main.set_data(x, damped_psi)

    wave_glow1.set_data(x, damped_psi)

    wave_glow2.set_data(x, damped_psi)

    # --------------------------------------------------------
    # UPDATE TRANSMITTED COMPONENT
    # --------------------------------------------------------

    transmitted_line.set_data(
        x,
        transmitted
    )

    # --------------------------------------------------------
    # ANALYSIS
    # --------------------------------------------------------

    transmission_flux = np.trapezoid(
        transmitted[x > 0],
        x[x > 0]
    )

    absorbed_density = np.trapezoid(
        psi[np.abs(x) > 35] - damped_psi[np.abs(x) > 35],
        x[np.abs(x) > 35]
    )

    # --------------------------------------------------------
    # STATUS TEXT
    # --------------------------------------------------------

    if frame < 70:

        message = 'Incoming wave packet propagation'

    elif frame < 120:

        message = 'Interaction with reaction barrier'

    elif frame < 190:

        message = 'Transmission and boundary absorption'

    else:

        message = 'Outgoing wave smoothly damped to zero'

    status_text.set_text(
        f'{message}\n'
        f'Transmission Flux : {transmission_flux:.3f}        '
        f'Absorbed Density : {absorbed_density:.3f}'
    )

    return (
        wave_main,
        wave_glow1,
        wave_glow2,
        transmitted_line,
        status_text
    )

# ============================================================
# ANIMATION
# ============================================================

ani = FuncAnimation(
    fig,
    update,
    frames=340,
    interval=35,
    blit=False
)

# ============================================================
# SAVE ANIMATION
# ============================================================

ani.save(
    'tdwp_absorbing_boundary.mp4',
    dpi=300,
    fps=30
)

plt.show()
