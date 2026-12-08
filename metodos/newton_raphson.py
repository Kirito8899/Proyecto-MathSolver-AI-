
import sympy as sp


def resolver_newton_raphson(
    funcion,
    x0,
    tolerancia=0.0001,
    max_iteraciones=100
):
    x = sp.Symbol("x")
    funcion = funcion.replace("^", "**")

    if "=" in funcion:
        izquierda, derecha = funcion.split("=", 1)
        expresion = sp.sympify(izquierda) - sp.sympify(derecha)
    else:
        expresion = sp.sympify(funcion)

    derivada = sp.diff(expresion, x)

    f = sp.lambdify(x, expresion, "math")
    df = sp.lambdify(x, derivada, "math")

    iteraciones = []
    anterior = None

    for i in range(1, max_iteraciones + 1):

        fx = f(x0)
        dfx = df(x0)

        if abs(dfx) < 1e-12:
            return "ERROR: La derivada es cero o demasiado cercana a cero."

        xn = x0 - (fx / dfx)

        error = abs(xn - x0)

        iteraciones.append({
            "iteracion": i,
            "x": x0,
            "fx": fx,
            "derivada": dfx,
            "xn": xn,
            "error": error
        })

        x0 = xn

        if error < tolerancia:
            break

    salida = "MÉTODO: NEWTON-RAPHSON\n\n"
    salida += "ITERACIONES NUMÉRICAS\n\n"

    for fila in iteraciones:
        salida += (
            f"{fila['iteracion']} | "
            f"x={fila['x']:.6f} | "
            f"f(x)={fila['fx']:.6f} | "
            f"f'(x)={fila['derivada']:.6f} | "
            f"xn={fila['xn']:.6f} | "
            f"Error={fila['error']:.6f}\n"
        )

    salida += f"\nRESULTADO: x = {x0:.8f}"
    salida += f"\nITERACIONES: {len(iteraciones)}"

    return salida
