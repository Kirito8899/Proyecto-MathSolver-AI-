
import numpy as np


def resolver_eliminacion_gaussiana(matriz, resultados):

    A = np.array(matriz, dtype=float)
    b = np.array(resultados, dtype=float)

    n = len(b)

    if A.shape != (n, n):
        return "ERROR: La matriz debe ser cuadrada y compatible."

    if not np.all(np.isfinite(A)) or not np.all(np.isfinite(b)):
        return "ERROR: Los datos deben ser números finitos."

    salida = "MÉTODO: ELIMINACIÓN GAUSSIANA\n"
    salida += "PIVOTEO PARCIAL\n\n"

    for i in range(n):

        # Pivoteo parcial
        pivote = i + np.argmax(np.abs(A[i:, i]))

        if abs(A[pivote, i]) < 1e-12:
            return "ERROR: La matriz es singular o no tiene solución única."

        if pivote != i:
            A[[i, pivote]] = A[[pivote, i]]
            b[[i, pivote]] = b[[pivote, i]]

        salida += f"ETAPA {i + 1}\n"
        salida += f"{np.column_stack((A, b))}\n\n"

        # Eliminación hacia adelante
        for j in range(i + 1, n):

            factor = A[j, i] / A[i, i]

            A[j, i:] -= factor * A[i, i:]
            b[j] -= factor * b[i]

    # Sustitución hacia atrás
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        x[i] = (
            b[i] - np.dot(A[i, i + 1:], x[i + 1:])
        ) / A[i, i]

    salida += "MATRIZ TRIANGULAR SUPERIOR\n"
    salida += f"{np.column_stack((A, b))}\n\n"

    salida += "SOLUCIÓN\n"

    for i, valor in enumerate(x):
        salida += f"x{i + 1} = {valor:.8f}\n"

    return salida
