
import sympy as sp


def resolver_euler(funcion, x0, y0, h, xf):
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

        salida = "MÉTODO: EULER\n\n"
        salida += "ITERACIONES NUMÉRICAS\n\n"
        salida += f"0 | x={x0:.6f} | y={y0:.6f}\n"

        for i in range(1, n + 1):
            pendiente = f(x0, y0)
            y0 = y0 + h * pendiente
            x0 = x0 + h

            salida += (
                f"{i} | x={x0:.6f} | "
                f"y={y0:.8f} | "
                f"f(x,y)={pendiente:.8f}\n"
            )

        salida += f"\nRESULTADO: y({xf}) = {y0:.8f}"
        salida += f"\nITERACIONES: {n}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
