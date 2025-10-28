#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌀 Experimento 10·bis — Resonancia del Caos φ-Sync
Autor: Hanzzel Corp ∑Δ9
Extensión del Experimento 10: Linealización del Caos en Planos Resonantes φ

Objetivo:
Detectar y visualizar los instantes en que el atractor de Lorenz clásico
y el Lorenz×Fibonacci se sincronizan parcialmente (Δφ ≈ 0),
mostrando la coherencia temporal entre caos y orden.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation

# ==========================================
# 🔹 PARÁMETROS DEL SISTEMA
# ==========================================
sigma, rho, beta = 10.0, 28.0, 8.0/3.0
dt, pasos = 0.01, 10000
phi = (1 + np.sqrt(5)) / 2  # frecuencia dorada
epsilon = 0.25

# ==========================================
# 🔹 FUNCIÓN DE FIBONACCI MODULANTE
# ==========================================
def fibonacci_mod(n, phi):
    return np.sin(2 * np.pi * phi * n * dt)

# ==========================================
# 🔹 SISTEMA DE LORENZ CLÁSICO
# ==========================================
def lorenz(dt, pasos):
    x, y, z = np.zeros(pasos), np.zeros(pasos), np.zeros(pasos)
    x[0], y[0], z[0] = (0.1, 0.0, 0.0)
    for i in range(pasos - 1):
        dx = sigma * (y[i] - x[i])
        dy = x[i] * (rho - z[i]) - y[i]
        dz = x[i] * y[i] - beta * z[i]
        x[i + 1] = x[i] + dx * dt
        y[i + 1] = y[i] + dy * dt
        z[i + 1] = z[i] + dz * dt
    return x, y, z

x, y, z = lorenz(dt, pasos)

# ==========================================
# 🔹 SISTEMA LORENZ×FIBONACCI (Resonante)
# ==========================================
t = np.linspace(0, pasos * dt, pasos)
mod = 1 + epsilon * fibonacci_mod(np.arange(pasos), phi)
x_mod, y_mod, z_mod = x * mod, y * mod, z * mod + phi * 3

# ==========================================
# 🔹 DETECCIÓN DE SINCRONÍA φ-SYNC
# ==========================================
dist = np.sqrt((x - x_mod)**2 + (y - y_mod)**2 + (z - z_mod)**2)
dist_norm = (dist - np.min(dist)) / (np.max(dist) - np.min(dist))
sync_threshold = 0.05  # umbral de coherencia
sync_points = dist_norm < sync_threshold

# ==========================================
# 🔹 VISUALIZACIÓN 3D CENTRADA Y ESCALADA
# ==========================================
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("#0b1220")
fig.patch.set_facecolor("#0b1220")

ax.set_title("🌀 Experimento 10·bis — Resonancia del Caos φ-Sync", color="#22d3ee", fontsize=14, pad=20)
ax.set_xlabel("Eje X", color="#94a3b8")
ax.set_ylabel("Eje Y", color="#94a3b8")
ax.set_zlabel("Eje Z", color="#94a3b8")

# --- 🔭 Enfoque automático centrado ---
def center_axes(ax, x, y, z, zoom=1.2):
    max_range = np.array([x.max()-x.min(), y.max()-y.min(), z.max()-z.min()]).max() / zoom
    mid_x = (x.max()+x.min()) * 0.5
    mid_y = (y.max()+y.min()) * 0.5
    mid_z = (z.max()+z.min()) * 0.5
    ax.set_xlim(mid_x - max_range, mid_x + max_range)
    ax.set_ylim(mid_y - max_range, mid_y + max_range)
    ax.set_zlim(mid_z - max_range, mid_z + max_range)

center_axes(ax, x, y, z)

# --- Trazo principal ---
lorenz_line, = ax.plot([], [], [], lw=1.1, color="#22d3ee", label="Lorenz clásico (Caos)")
fib_line, = ax.plot([], [], [], lw=1.1, color="#facc15", label="Lorenz×Fibonacci (Resonancia φ)")
sync_scatter = ax.scatter([], [], [], color="#ef4444", s=15, alpha=0.9, label="Zonas φ-Sync (coherencia)")

ax.legend(facecolor="#0b1220", labelcolor="white", loc="upper left")

# --- Vista con profundidad cinematográfica ---
ax.view_init(elev=30, azim=120)
ax.dist = 8  # aumenta profundidad de campo

def init():
    lorenz_line.set_data([], [])
    lorenz_line.set_3d_properties([])
    fib_line.set_data([], [])
    fib_line.set_3d_properties([])
    sync_scatter._offsets3d = ([], [], [])
    return lorenz_line, fib_line, sync_scatter

def animate(i):
    n = min((i + 1) * 10, pasos)

    lorenz_line.set_data(x[:n], y[:n])
    lorenz_line.set_3d_properties(z[:n])

    fib_line.set_data(x_mod[:n], y_mod[:n])
    fib_line.set_3d_properties(z_mod[:n])

    sync_mask = sync_points[:n]
    mask_indices = np.where(sync_mask)[0]
    if mask_indices.size > 0:
        sync_scatter._offsets3d = (x[mask_indices], y[mask_indices], z[mask_indices])
    else:
        sync_scatter._offsets3d = ([], [], [])

    return lorenz_line, fib_line, sync_scatter

ani = animation.FuncAnimation(fig, animate, init_func=init, frames=pasos // 10, interval=25, blit=False)
ani.save("experimento_10bis_resonancia_caos_phi.gif", writer="pillow", fps=30)
plt.show()


print("✅ GIF generado: experimento_10bis_resonancia_caos_phi.gif")



