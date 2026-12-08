
import numpy as np


def resolver_jacobi(matriz, resultados, tolerancia=0.0001, max_iteraciones=100):

    A = np.array(matriz, dtype=float)
    b = np.array(resultados, dtype=float)

    n = len(b)

    if A.shape != (n, n):
        return "ERROR: La matriz debe ser cuadrada y compatible."

    if not np.all(np.isfinite(A)) or not np.all(np.isfinite(b)):
        return "ERROR: Los datos deben ser números finitos."

    if np.any(np.abs(np.diag(A)) < 1e-12):
        return "ERROR: Hay un elemento diagonal igual a cero."

    x = np.zeros(n)

    salida = "MÉTODO: JACOBI\n\n"
    salida += "ITERACIONES NUMÉRICAS\n\n"

    convergio = False

    for k in range(1, max_iteraciones + 1):

        x_nuevo = np.zeros(n)

        for i in range(n):

            suma = np.dot(A[i], x) - A[i, i] * x[i]

            x_nuevo[i] = (b[i] - suma) / A[i, i]

        error = np.linalg.norm(x_nuevo - x, ord=np.inf)

        salida += f"{k} | "

        for i, valor in enumerate(x_nuevo):
            salida += f"x{i + 1}={valor:.6f} | "

        salida += f"Error={error:.6f}\n"

        x = x_nuevo

        if error < tolerancia:
            convergio = True
            break

    salida += "\nRESULTADO FINAL\n"

    for i, valor in enumerate(x):
        salida += f"x{i + 1} = {valor:.8f}\n"

    salida += f"\nITERACIONES: {k}"
    salida += f"\nCONVERGENCIA: {'SÍ' if convergio else 'NO'}"

    return salida
