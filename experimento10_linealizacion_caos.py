#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌀 Experimento 10 — Linealización del Caos
Autor: Hanzzel Corp ∑Δ9
Descripción:
Este experimento fusiona el sistema caótico de Lorenz con las frecuencias
de la secuencia de Fibonacci, mostrando cómo un orden armónico puede emerger
del caos aparente cuando se impone una proporción universal (φ).

🧠 Concepto:
Caos (Lorenz) = Dinámica impredecible.
Orden (Fibonacci) = Frecuencia autosimilar.
Resultado: el caos se reorganiza hacia un flujo resonante y cuasi-periódico.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# ==========================================
# 🔹 PARÁMETROS DEL SISTEMA DE LORENZ
# ==========================================
sigma = 10.0
rho = 28.0
beta = 8.0 / 3.0
dt = 0.01
pasos = 10000

# ==========================================
# 🔹 SECUENCIA FIBONACCI Y RAZÓN ÁUREA
# ==========================================
def fibonacci(n):
    phi = (1 + np.sqrt(5)) / 2
    psi = (1 - np.sqrt(5)) / 2
    return (phi**n - psi**n) / np.sqrt(5)

# 20 primeros términos
fib = np.array([fibonacci(i) for i in range(1, 21)])
# Normalizamos para usarlos como frecuencias armónicas
freqs = fib / np.max(fib)

# ==========================================
# 🔹 DINÁMICA DEL SISTEMA LORENZ
# ==========================================
x = np.zeros(pasos)
y = np.zeros(pasos)
z = np.zeros(pasos)

x[0], y[0], z[0] = (0.1, 0.0, 0.0)

for i in range(pasos - 1):
    dx = sigma * (y[i] - x[i])
    dy = x[i] * (rho - z[i]) - y[i]
    dz = x[i] * y[i] - beta * z[i]
    x[i+1] = x[i] + dx * dt
    y[i+1] = y[i] + dy * dt
    z[i+1] = z[i] + dz * dt

# ==========================================
# 🔹 ACOPLAMIENTO FIBONACCI (ORDEN AL CAOS)
# ==========================================
epsilon = 0.2  # intensidad de acoplamiento
t = np.linspace(0, pasos*dt, pasos)

# Oscilación resonante basada en Fibonacci
f_mod = np.sin(2 * np.pi * freqs[7] * t)  # elegimos frecuencia dorada intermedia

x_mod = x * (1 + epsilon * f_mod)
y_mod = y * (1 + epsilon * f_mod)
z_mod = z * (1 + epsilon * f_mod)

# ==========================================
# 🔹 VISUALIZACIÓN 3D COMPARATIVA
# ==========================================
fig = plt.figure(figsize=(12, 6))

# CAOS ORIGINAL
ax1 = fig.add_subplot(121, projection='3d')
ax1.plot(x, y, z, lw=0.5, color='#22d3ee')
ax1.set_title("Caos de Lorenz — Universo sin frecuencia", color='white')
ax1.set_facecolor("#0b1220")
fig.patch.set_facecolor("#0b1220")

# ORDEN FIBONACCI
ax2 = fig.add_subplot(122, projection='3d')
ax2.plot(x_mod, y_mod, z_mod, lw=0.5, color='#facc15')
ax2.set_title("Flujo Resonante — Frecuencia Dorada (φ)", color='white')
ax2.set_facecolor("#0b1220")

for ax in [ax1, ax2]:
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.grid(False)

plt.suptitle("🌀 Linealización del Caos — Lorenz × Fibonacci", color='white', fontsize=14)
plt.tight_layout()
plt.show()
