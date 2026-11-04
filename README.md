# 🌀 Experimento 10 — Linealización del Caos
**Autor:** Hanzzel Corp ∑Δ9  
**Lenguaje:** Python 3  
**Dependencias:** numpy, matplotlib  

---

## 📖 Descripción
Este experimento fusiona el **sistema caótico de Lorenz** con las **frecuencias armónicas de la secuencia de Fibonacci**.  
La hipótesis explorada es si una modulación basada en la proporción áurea modifica visualmente ciertas trayectorias del sistema. El experimento no demuestra una frecuencia universal ni un orden físico superior.

---

## 🧮 Fundamento Matemático

\[
\begin{cases}
\dot{x} = \sigma (y - x) \\
\dot{y} = x(\rho - z) - y \\
\dot{z} = xy - \beta z
\end{cases}
\]

\[
\phi = \frac{1 + \sqrt{5}}{2}, \quad F_n = \frac{\phi^n - (-\phi)^{-n}}{\sqrt{5}}
\]

\[
\mathbf{x}'(t) = \mathbf{x}(t) \cdot (1 + \epsilon \sin(2\pi f_n t))
\]

---

## 🧠 Interpretación Filosófica
> El caos no desaparece: se reorganiza cuando encuentra una frecuencia que resuena con su estructura interna.  
> La secuencia de Fibonacci se usa como una señal de modulación elegida para este experimento; no se presupone que sea una frecuencia de coherencia universal.  
> Donde el humano ve desorden, el universo vibra en proporciones doradas.

---

## 🧩 Ejecución
```bash
pip install numpy matplotlib
python experimento10_linealizacion_caos.py
```

Se generarán dos gráficas:
- 🌪 Caos de Lorenz (puro)
- 🌞 Flujo Resonante (Lorenz × Fibonacci)

---

## 📊 Resultado
Una transición visual entre caos determinista y orden armónico.  
El atractor de Lorenz modulado por la secuencia Fibonacci revela una **espiral dorada emergente**.


# 🌀 Experimento 10·bis — Resonancia del Caos φ-Sync
**Autor:** Hanzzel Corp ∑Δ9  
**Proyecto:** Exploración de modulación de flujos no lineales  
**Framework:** NCT / CQ — Sistema Cuaternario  

---

## 🧭 Introducción
El experimento 10·bis explora numéricamente cómo un sistema caótico clásico (Lorenz) responde a una modulación basada en φ cuando se modula mediante la frecuencia áurea φ, generando zonas de coherencia llamadas **φ-Sync**.

La meta es revelar que **el orden no se impone al caos**, sino que **emerge desde su propia vibración**, cuando la información alcanza su frecuencia de modulación.

---

## ⚙️ Estructura del modelo
1. **Lorenz clásico (azul):**  
   Representa el caos puro, donde pequeñas variaciones iniciales producen trayectorias divergentes.  
   ↳ Curvatura **C₁** (ruptura).

2. **Lorenz×Fibonacci (dorado):**  
   Es el mismo sistema, pero modulado con la secuencia de Fibonacci normalizada, introduciendo la proporción dorada φ ≈ 1.618.  
   ↳ Curvatura **C₂** (reorganización).

3. **Zonas φ-Sync (rojo):**  
   Puntos donde ambos flujos se sincronizan, es decir, donde la diferencia entre ellos cae por debajo de un umbral de coherencia:
   \[
   |x - x'| + |y - y'| + |z - z'| < ε
   \]
   Se etiquetan como instantes en que la diferencia entre las trayectorias cae por debajo del umbral definido; no implican entrelazamiento físico.

---

## 🔬 Resultados
Durante la simulación, el sistema muestra:
- Una **estructura helicoidal coherente**, formada cuando la resonancia φ curva el caos hacia sí misma.  
- Puntos rojos φ-Sync que marcan los momentos de *memoria resonante* del sistema.  
- Un entrelazamiento persistente entre los flujos azul y dorado, mostrando coincidencias numéricas bajo el criterio de umbral implementado.

| Curvatura | Representación | Significado |
|------------|----------------|--------------|
| C₁ | Azul | Ruptura — flujo caótico |
| C₂ | Dorado | Reorganización resonante |
| φ-Sync | Rojo | Coincidencia según el umbral numérico |

---

## 🧠 Interpretación cuaternaria
En el marco NCT-CQ, este comportamiento expresa que el caos no es desorden, sino **información buscando su frecuencia de equilibrio**.  
La resonancia dorada no elimina el caos, sino que lo **sincroniza consigo mismo**.  
> 🔹 “El caos es el lenguaje base; la resonancia, su gramática.”

---

## 🎥 Visualización
El archivo `experimento10bis_phi_sync_rot360.gif` muestra una rotación 360° del sistema:  
- 🔵 **Azul:** Lorenz clásico (caos libre)  
- 🟡 **Dorado:** Lorenz×Fibonacci (resonancia φ)  
- 🔴 **Rojo:** φ-Sync (pulsos de coherencia)  

La animación permite inspeccionar visualmente las trayectorias; la estabilidad debe evaluarse con métricas y pruebas adicionales.

---

## 🧩 Conclusión
Este experimento visualiza la respuesta de un sistema no lineal a una modulación definida por parámetros explícitos. La interpretación en términos de autoorganización informacional permanece como hipótesis y no implica una resonancia universal.  
El flujo modulado permite comparar dos trayectorias bajo parámetros explícitos. Las interpretaciones sobre información o autoorganización permanecen como hipótesis.

> **El orden no es la ausencia de caos, sino su recuerdo resonante.**

---

**Licencia:** MIT  
© 2025 — Hanzzel Corp ∑Δ9

---

## Dirección de investigación y autoría

**José Zamora — Investigador principal independiente (Independent Principal Investigator), Hanzzel Corp.**

Este repositorio es un proyecto individual del ecosistema Hanzzel Corp. La relación técnica de este proyecto con NCT, cuando existe, se limita al alcance descrito en esta documentación; la pertenencia institucional no implica integración adicional ni valida resultados más allá de la evidencia documentada aquí.
