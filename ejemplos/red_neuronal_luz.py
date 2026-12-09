"""Reproduce los números de las diapositivas 10, 12 y 13 (la neurona que aprende).
Redes neuronales reales entrenadas con Python puro (sin librerías):
    python3 ejemplos/red_neuronal_luz.py
"""
import math, random

sig = lambda z: 1 / (1 + math.exp(-z))   # «qué tan prendida» queda la neurona (0 a 1)

# --- Diapositivas 10 y 13: brillo y voltaje → estado del bombillo ----------
# x1 = brillo de la imagen (0 a 1) · x2 = voltaje medido (0 a 5 V) dividido por 5
casos = [(0, 0), (1, 0), (0, 1), (1, 1)]
nombres = ["apagado", "hay luz sin voltaje", "hay voltaje y no alumbra", "encendido"]
metas = {"N1 ¿encendido?": [0, 0, 0, 1], "N2 ¿qué no cuadra?": [0.5, 0, 1, 0.5]}
for nombre, meta in metas.items():
    w1, w2, b, paso = -0.6, 0.3, 0.4, 0.5
    print(f"Diapositivas 10 y 13: {nombre}")
    for ronda in range(1001):
        if ronda in (0, 50, 200, 1000):
            salidas = [f"{sig(w1 * x1 + w2 * x2 + b):.2f}" for x1, x2 in casos]
            print(f"  ronda {ronda:4}: w1 {w1:+.1f}  w2 {w2:+.1f}  b {b:+.1f}  →", salidas)
        g1 = g2 = gb = 0
        for (x1, x2), y in zip(casos, meta):
            d = sig(w1 * x1 + w2 * x2 + b) - y
            g1 += d * x1; g2 += d * x2; gb += d
        w1 -= paso * g1; w2 -= paso * g2; b -= paso * gb

# En la diapositiva 10 los pesos van redondeados: N1 = (8, 8, -12), N2 = (-6, 6, 0).
print("\nCon los pesos redondeados (N1, N2):")
for (x1, x2), nombre in zip(casos, nombres):
    print(f"  brillo {x1}, voltaje {5 * x2} V: {sig(8*x1 + 8*x2 - 12):.2f}  {sig(-6*x1 + 6*x2):.2f}  {nombre}")

# --- Diapositiva 12: el pulsador (XOR) no cabe en una neurona -------------
XOR = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]  # (luz ahora, pulsación) → luz después
random.seed(1)
w1, w2, b = [random.uniform(-1, 1) for _ in range(3)]
for _ in range(20000):
    g = [0, 0, 0]
    for (a, c), y in XOR:
        d = sig(w1 * a + w2 * c + b) - y
        g[0] += d * a; g[1] += d * c; g[2] += d
    w1 -= 0.5 * g[0]; w2 -= 0.5 * g[1]; b -= 0.5 * g[2]
print("\nDiapositiva 12: una sola neurona, 20.000 rondas, los 4 casos (debería dar 0, 1, 1, 0)")
print("  ", [f"{sig(w1 * a + w2 * c + b):.0%}" for (a, c), _ in XOR])

# --- Diapositiva 12: dos neuronas en el medio lo resuelven ----------------
random.seed(6)
W = [[random.uniform(-1, 1) for _ in range(3)] for _ in range(2)]   # por neurona: peso a, peso b, empujón
V = [random.uniform(-1, 1) for _ in range(3)]                       # salida: peso h1, peso h2, empujón
for _ in range(20000):
    gW = [[0] * 3 for _ in range(2)]; gV = [0] * 3
    for (a, c), y in XOR:
        h = [sig(W[j][0] * a + W[j][1] * c + W[j][2]) for j in range(2)]
        d = sig(V[0] * h[0] + V[1] * h[1] + V[2]) - y
        gV[0] += d * h[0]; gV[1] += d * h[1]; gV[2] += d
        for j in range(2):
            dh = d * V[j] * h[j] * (1 - h[j])
            gW[j][0] += dh * a; gW[j][1] += dh * c; gW[j][2] += dh
    for j in range(2):
        for k in range(3): W[j][k] -= 0.8 * gW[j][k]
    for k in range(3): V[k] -= 0.8 * gV[k]
print("\nDiapositiva 12: dos neuronas en el medio (pesos: a, b, empujón)")
for j in range(2):
    print(f"  neurona {j + 1}:", [round(v) for v in W[j]])
print("  salida:  ", [round(v) for v in V])
print("  resultado en los 4 casos:", [
    f"{sig(V[0]*sig(W[0][0]*a+W[0][1]*c+W[0][2]) + V[1]*sig(W[1][0]*a+W[1][1]*c+W[1][2]) + V[2]):.0%}"
    for (a, c), _ in XOR])
