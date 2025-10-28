#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌀 Experimento 10 (versión GIF) — Linealización del Caos
Autor: Hanzzel Corp ∑Δ9
Descripción:
Superposición dinámica entre el atractor de Lorenz (caos puro)
y el atractor Lorenz×Fibonacci (flujo resonante).
El resultado se exporta como un GIF animado.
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
# 🔹 FUNCIÓN DE FIBONACCI
# ==========================================
def fibonacci(n):
    phi = (1 + np.sqrt(5)) / 2
    psi = (1 - np.sqrt(5)) / 2
    return (phi**n - psi**n) / np.sqrt(5)

fib = np.array([fibonacci(i) for i in range(1, 21)])
freqs = fib / np.max(fib)

# ==========================================
# 🔹 GENERACIÓN DE LOS DOS SISTEMAS
# ==========================================
def lorenz(dt, pasos):
    x, y, z = np.zeros(pasos), np.zeros(pasos), np.zeros(pasos)
    x[0], y[0], z[0] = (0.1, 0.0, 0.0)
    for i in range(pasos-1):
        dx = sigma*(y[i]-x[i])
        dy = x[i]*(rho-z[i]) - y[i]
        dz = x[i]*y[i] - beta*z[i]
        x[i+1] = x[i] + dx*dt
        y[i+1] = y[i] + dy*dt
        z[i+1] = z[i] + dz*dt
    return x, y, z

x, y, z = lorenz(dt, pasos)
epsilon = 0.2
t = np.linspace(0, pasos*dt, pasos)
f_mod = np.sin(2*np.pi*freqs[7]*t)
x_mod, y_mod, z_mod = x*(1+epsilon*f_mod), y*(1+epsilon*f_mod), z*(1+epsilon*f_mod)

# ==========================================
# 🔹 ANIMACIÓN — SUPERPOSICIÓN
# ==========================================
fig = plt.figure(figsize=(7, 6))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor("#0b1220")
fig.patch.set_facecolor("#0b1220")
ax.grid(False)
ax.set_title("🌀 Linealización del Caos — Superposición Dinámica", color='white')

line1, = ax.plot([], [], [], lw=0.8, color="#22d3ee", label="Lorenz (caos)")
line2, = ax.plot([], [], [], lw=0.8, color="#facc15", alpha=0.0, label="Lorenz × Fibonacci")

ax.legend(facecolor="#0b1220", labelcolor='white')
ax.set_xlim(-25, 25)
ax.set_ylim(-35, 35)
ax.set_zlim(0, 60)

def init():
    line1.set_data([], [])
    line1.set_3d_properties([])
    line2.set_data([], [])
    line2.set_3d_properties([])
    return line1, line2

def animate(i):
    # superposición progresiva
    alpha = (np.sin(i/50) + 1) / 2
    line1.set_data(x[:i], y[:i])
    line1.set_3d_properties(z[:i])
    line2.set_data(x_mod[:i], y_mod[:i])
    line2.set_3d_properties(z_mod[:i])
    line2.set_alpha(alpha)
    return line1, line2

ani = animation.FuncAnimation(fig, animate, frames=1000, interval=20, blit=True)
ani.save("linealizacion_caos_superposicion.gif", writer="pillow", fps=30)

plt.show()
print("✅ GIF generado: linealizacion_caos_superposicion.gif")

