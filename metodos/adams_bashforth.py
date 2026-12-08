
import sympy as sp


def resolver_adams_bashforth(funcion, x0, y0, h, xf, y1=None):
    if h <= 0:
        return "ERROR: El paso h debe ser mayor que cero."

    if xf <= x0:
        return "ERROR: xf debe ser mayor que x0."

    try:
        x, y = sp.symbols("x y")
        funcion = funcion.replace("^", "**")

        expresion = sp.sympify(funcion)
        f = sp.lambdify((x, y), expresion, "math")

        n = int(round((xf - x0) / h))

        if n < 1 or abs(x0 + n * h - xf) > 1e-9:
            return "ERROR: El intervalo debe ser divisible entre h."

        if n >= 2 and y1 is None:
            return "ERROR: Se necesita y1 para iniciar el método."

        salida = "MÉTODO: ADAMS-BASHFORTH (2 PASOS)\n\n"
        salida += "ITERACIONES NUMÉRICAS\n\n"

        if n == 1:
            return "ERROR: Se requieren al menos dos pasos."

        x_anterior = x0
        y_anterior = y0

        x_actual = x0 + h
        y_actual = y1

        salida += f"0 | x={x_anterior:.6f} | y={y_anterior:.8f}\n"
        salida += f"1 | x={x_actual:.6f} | y={y_actual:.8f}\n"

        for i in range(2, n + 1):
            f_actual = f(x_actual, y_actual)
            f_anterior = f(x_anterior, y_anterior)

            y_siguiente = y_actual + (h / 2) * (
                3 * f_actual - f_anterior
            )

            x_siguiente = x_actual + h

            salida += (
                f"{i} | x={x_siguiente:.6f} | "
                f"y={y_siguiente:.8f} | "
                f"f_actual={f_actual:.8f} | "
                f"f_anterior={f_anterior:.8f}\n"
            )

            x_anterior, y_anterior = x_actual, y_actual
            x_actual, y_actual = x_siguiente, y_siguiente

        salida += f"\nRESULTADO: y({xf}) = {y_actual:.8f}"
        salida += f"\nITERACIONES: {n}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
