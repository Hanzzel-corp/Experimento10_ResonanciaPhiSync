#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌀 Experimento 10 — Linealización del Caos en Planos Resonantes (Dual-Φ)
Autor: Hanzzel Corp ∑Δ9
Descripción:
Visualización simultánea del atractor de Lorenz clásico (caos)
y su contraparte Lorenz×Fibonacci (resonancia armónica φ),
mostrando cómo ambos trabajan en planos distintos del mismo espacio dinámico.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.animation as animation

# ==========================================
# 🔹 PARÁMETROS DEL SISTEMA DE LORENZ
# ==========================================
sigma, rho, beta = 10.0, 28.0, 8.0/3.0
dt, pasos = 0.01, 10000

# ==========================================
# 🔹 FUNCIÓN DE FIBONACCI / FRECUENCIA DORADA
# ==========================================
def fibonacci(n):
    phi = (1 + np.sqrt(5)) / 2
    psi = (1 - np.sqrt(5)) / 2
    return (phi**n - psi**n) / np.sqrt(5)

phi = (1 + np.sqrt(5)) / 2
fib = np.array([fibonacci(i) for i in range(1, 21)])
freqs = fib / np.max(fib)

# ==========================================
# 🔹 SISTEMA DE LORENZ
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
t = np.linspace(0, pasos * dt, pasos)
f_mod = np.sin(2 * np.pi * freqs[7] * t)

# Lorenz modulado por Fibonacci
epsilon = 0.25
x_mod, y_mod, z_mod = x * (1 + epsilon * f_mod), y * (1 + epsilon * f_mod), z * (1 + epsilon * f_mod) + phi * 3  # elevación del plano φ

# ==========================================
# 🔹 CURVA DE CONEXIÓN ENTRE PLANOS (φ-link)
# ==========================================
curve_len = 300
curve_x = np.linspace(0, 0, curve_len)
curve_y = np.linspace(0, 0, curve_len)
curve_z = np.linspace(z[-1], z_mod[-1], curve_len)

# ==========================================
# 🔹 ANIMACIÓN — PLANOS RESONANTES
# ==========================================
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d")
ax.set_facecolor("#0b1220")
fig.patch.set_facecolor("#0b1220")

ax.set_xlim(-25, 25)
ax.set_ylim(-35, 35)
ax.set_zlim(0, 65)

ax.set_title("🌀 Linealización del Caos — Planos Resonantes φ", color="#22d3ee", fontsize=12)
ax.set_xlabel("Eje X")
ax.set_ylabel("Eje Y")
ax.set_zlabel("Eje Z")

# Líneas de los atractores
lorenz_line, = ax.plot([], [], [], lw=0.7, color="#22d3ee", label="Lorenz clásico (Caos)")
fib_line, = ax.plot([], [], [], lw=0.7, color="#facc15", label="Lorenz×Fibonacci (Resonancia φ)")
link_line, = ax.plot([], [], [], lw=1.2, color="#ef4444", alpha=0.7, label="Conexión φ-Link")

ax.legend(facecolor="#0b1220", labelcolor="white")

def init():
    lorenz_line.set_data([], [])
    lorenz_line.set_3d_properties([])
    fib_line.set_data([], [])
    fib_line.set_3d_properties([])
    link_line.set_data([], [])
    link_line.set_3d_properties([])
    return lorenz_line, fib_line, link_line

def animate(i):
    n = i * 10
    if n >= pasos:
        n = pasos - 1

    lorenz_line.set_data(x[:n], y[:n])
    lorenz_line.set_3d_properties(z[:n])

    fib_line.set_data(x_mod[:n], y_mod[:n])
    fib_line.set_3d_properties(z_mod[:n])

    # φ-Link (curva de conexión entre planos)
    if i < curve_len:
        link_line.set_data(curve_x[:i], curve_y[:i])
        link_line.set_3d_properties(curve_z[:i])
    else:
        link_line.set_data(curve_x, curve_y)
        link_line.set_3d_properties(curve_z)

    return lorenz_line, fib_line, link_line

ani = animation.FuncAnimation(fig, animate, frames=800, interval=25, blit=True)
ani.save("linealizacion_caos_planos_resonantes.gif", writer="pillow", fps=30)

plt.show()
print("✅ GIF generado: linealizacion_caos_planos_resonantes.gif")

