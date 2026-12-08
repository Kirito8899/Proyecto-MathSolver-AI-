
import numpy as np


def resolver_minimos_cuadrados(valores_x, valores_y, grado=1, x_evaluar=None):

    x = np.array(valores_x, dtype=float)
    y = np.array(valores_y, dtype=float)

    if len(x) != len(y):
        return "ERROR: Las listas deben tener la misma cantidad de datos."

    if len(x) < grado + 1:
        return "ERROR: No hay suficientes datos para el grado solicitado."

    if grado < 1:
        return "ERROR: El grado debe ser mayor o igual a 1."

    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        return "ERROR: Los datos deben ser números válidos."

    matriz = np.vander(x, N=grado + 1, increasing=True)

    coeficientes, residuos, rango, valores_s = np.linalg.lstsq(
        matriz, y, rcond=None
    )

    aproximados = matriz @ coeficientes
    error_cuadratico = np.sum((y - aproximados) ** 2)

    promedio = np.mean(y)
    suma_total = np.sum((y - promedio) ** 2)

    r2 = 1 - error_cuadratico / suma_total if suma_total != 0 else None

    salida = "MÉTODO: MÍNIMOS CUADRADOS\n\n"
    salida += "DATOS\n\n"

    for i in range(len(x)):
        salida += (
            f"{i + 1} | x={x[i]:.6f} | "
            f"y={y[i]:.6f} | "
            f"ŷ={aproximados[i]:.6f}\n"
        )

    salida += "\nCOEFICIENTES\n\n"

    for i, coeficiente in enumerate(coeficientes):
        salida += f"a{i} = {coeficiente:.8f}\n"

    salida += "\nPOLINOMIO\n\n"
    salida += f"P(x) = {np.poly1d(coeficientes[::-1])}\n"

    salida += f"\nERROR CUADRÁTICO = {error_cuadratico:.8f}"

    if r2 is not None:
        salida += f"\nR² = {r2:.8f}"

    if x_evaluar is not None:
        resultado = sum(
            coeficientes[i] * x_evaluar ** i
            for i in range(len(coeficientes))
        )
        salida += f"\n\nRESULTADO: P({x_evaluar}) = {resultado:.8f}"

    return salida
