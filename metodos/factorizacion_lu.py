
import numpy as np
from scipy.linalg import lu


def resolver_factorizacion_lu(matriz, resultados):

    A = np.array(matriz, dtype=float)
    b = np.array(resultados, dtype=float)

    n = len(b)

    if A.shape != (n, n):
        return "ERROR: La matriz debe ser cuadrada y compatible."

    if not np.all(np.isfinite(A)) or not np.all(np.isfinite(b)):
        return "ERROR: Los datos deben ser números finitos."

    try:
        P, L, U = lu(A)

        if np.linalg.matrix_rank(A) < n:
            return "ERROR: La matriz es singular."

        pb = P.T @ b

        y = np.linalg.solve(L, pb)
        x = np.linalg.solve(U, y)

        salida = "MÉTODO: FACTORIZACIÓN LU\n\n"

        salida += "MATRIZ L\n"
        salida += f"{L}\n\n"

        salida += "MATRIZ U\n"
        salida += f"{U}\n\n"

        salida += "MATRIZ P\n"
        salida += f"{P}\n\n"

        salida += "SUSTITUCIÓN HACIA ADELANTE\n"
        salida += f"{y}\n\n"

        salida += "SUSTITUCIÓN HACIA ATRÁS\n"
        salida += f"{x}\n\n"

        salida += "SOLUCIÓN FINAL\n"

        for i, valor in enumerate(x):
            salida += f"x{i + 1} = {valor:.8f}\n"

        return salida

    except Exception as error:
        return f"ERROR EN LA FACTORIZACIÓN: {error}"
