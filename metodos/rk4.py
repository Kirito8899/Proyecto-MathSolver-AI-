
import sympy as sp


def resolver_rk4(funcion, x0, y0, h, xf):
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

        salida = "MÉTODO: RUNGE-KUTTA 4\n\n"
        salida += "ITERACIONES NUMÉRICAS\n\n"
        salida += (
            "i | x | y | k1 | k2 | k3 | k4\n"
        )

        for i in range(1, n + 1):
            k1 = h * f(x0, y0)
            k2 = h * f(x0 + h/2, y0 + k1/2)
            k3 = h * f(x0 + h/2, y0 + k2/2)
            k4 = h * f(x0 + h, y0 + k3)

            y0 = y0 + (k1 + 2*k2 + 2*k3 + k4) / 6
            x0 = x0 + h

            salida += (
                f"{i} | {x0:.6f} | {y0:.8f} | "
                f"{k1:.8f} | {k2:.8f} | "
                f"{k3:.8f} | {k4:.8f}\n"
            )

        salida += f"\nRESULTADO: y({xf}) = {y0:.8f}"
        salida += f"\nITERACIONES: {n}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
