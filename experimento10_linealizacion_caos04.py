#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌀 Experimento 10·bis — Resonancia del Caos φ-Sync (Versión Rotatoria 360°)
Autor: Hanzzel Corp ∑Δ9
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

# ===========================
# ⚙️ Parámetros de Lorenz
# ===========================
sigma, rho, beta = 10, 28, 8/3
dt, pasos = 0.01, 10000
φ = (1 + np.sqrt(5)) / 2  # número áureo

# ===========================
# 🔹 Generar el sistema Lorenz
# ===========================
def lorenz(x, y, z, s=sigma, r=rho, b=beta):
    dx = s * (y - x)
    dy = x * (r - z) - y
    dz = x * y - b * z
    return dx, dy, dz

x = np.zeros(pasos)
y = np.zeros(pasos)
z = np.zeros(pasos)
x[0], y[0], z[0] = 0., 1., 1.05

for i in range(pasos - 1):
    dx, dy, dz = lorenz(x[i], y[i], z[i])
    x[i + 1] = x[i] + dx * dt
    y[i + 1] = y[i] + dy * dt
    z[i + 1] = z[i] + dz * dt

# ===========================
# 🔸 Aplicar Resonancia Fibonacci–φ
# ===========================
fibo = np.array([((φ**n - (-1/φ)**n) / np.sqrt(5)) % 1 for n in range(pasos)])
x_mod = x * (1 + 0.15 * np.sin(2 * np.pi * fibo))
y_mod = y * (1 + 0.15 * np.sin(2 * np.pi * fibo))
z_mod = z * (1 + 0.15 * np.sin(2 * np.pi * fibo))

# ===========================
# 🔴 Puntos φ-Sync (coherencia)
# ===========================
sync_points = np.sqrt((x - x_mod)**2 + (y - y_mod)**2 + (z - z_mod)**2) < 1.0

# ===========================
# 🎥 Visualización y Animación
# ===========================
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("#0b1220")
fig.patch.set_facecolor("#0b1220")

ax.set_title("🌀 Experimento 10·bis — Resonancia del Caos φ-Sync", color="#22d3ee", fontsize=14, pad=20)
ax.set_xlabel("Eje X", color="#94a3b8")
ax.set_ylabel("Eje Y", color="#94a3b8")
ax.set_zlabel("Eje Z", color="#94a3b8")

# Centrado automático
def center_axes(ax, x, y, z, zoom=1.3):
    max_range = np.array([x.max()-x.min(), y.max()-y.min(), z.max()-z.min()]).max() / zoom
    mid_x = (x.max()+x.min()) * 0.5
    mid_y = (y.max()+y.min()) * 0.5
    mid_z = (z.max()+z.min()) * 0.5
    ax.set_xlim(mid_x - max_range, mid_x + max_range)
    ax.set_ylim(mid_y - max_range, mid_y + max_range)
    ax.set_zlim(mid_z - max_range, mid_z + max_range)

center_axes(ax, x, y, z)
ax.dist = 9

# Trazos principales
lorenz_line, = ax.plot([], [], [], lw=1.1, color="#22d3ee", label="Lorenz clásico (Caos)")
fib_line, = ax.plot([], [], [], lw=1.1, color="#facc15", label="Lorenz×Fibonacci (Resonancia φ)")
sync_scatter = ax.scatter([], [], [], color="#ef4444", s=15, alpha=0.9, label="Zonas φ-Sync (coherencia)")

ax.legend(facecolor="#0b1220", labelcolor="white", loc="upper left")

# ===========================
# 🔄 Rotación automática 360°
# ===========================
def animate(frame):
    # Trayectorias
    n = min((frame + 1) * 10, pasos)
    lorenz_line.set_data(x[:n], y[:n])
    lorenz_line.set_3d_properties(z[:n])
    fib_line.set_data(x_mod[:n], y_mod[:n])
    fib_line.set_3d_properties(z_mod[:n])

    # Puntos de coherencia
    mask_indices = np.where(sync_points[:n])[0]
    if mask_indices.size > 0:
        sync_scatter._offsets3d = (x[mask_indices], y[mask_indices], z[mask_indices])
    else:
        sync_scatter._offsets3d = ([], [], [])

    # Rotar cámara suavemente (0 → 360°)
    ax.view_init(elev=30, azim=(frame % 360))
    return lorenz_line, fib_line, sync_scatter

ani = animation.FuncAnimation(
    fig, animate, frames=360, interval=50, blit=False
)

ani.save("experimento10bis_phi_sync_rot360.gif", writer="pillow", fps=24)
plt.show()



