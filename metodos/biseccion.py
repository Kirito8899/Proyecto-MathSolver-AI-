
import sympy as sp


def resolver_biseccion(funcion, a, b, tolerancia=0.0001, max_iteraciones=100):

    x = sp.Symbol("x")

    # Convertir la función a una expresión matemática
    funcion = funcion.replace("^", "**")

    if "=" in funcion:
        izquierda, derecha = funcion.split("=", 1)
        expresion = sp.sympify(izquierda) - sp.sympify(derecha)
    else:
        expresion = sp.sympify(funcion)

    f = sp.lambdify(x, expresion, "math")

    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        return "ERROR: El intervalo no cumple f(a) * f(b) < 0."

    iteraciones = []
    anterior = None

    for i in range(1, max_iteraciones + 1):

        c = (a + b) / 2
        fc = f(c)

        error = abs(c - anterior) if anterior is not None else None

        iteraciones.append({
            "iteracion": i,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "error": error
        })

        if abs(fc) < tolerancia or (error is not None and error < tolerancia):
            break

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

        anterior = c

    resultado = iteraciones[-1]["c"]

    salida = "MÉTODO: BISECCIÓN\n\n"
    salida += "ITERACIONES NUMÉRICAS\n\n"

    for fila in iteraciones:
        salida += (
            f"{fila['iteracion']} | "
            f"a={fila['a']:.6f} | "
            f"b={fila['b']:.6f} | "
            f"c={fila['c']:.6f} | "
            f"f(c)={fila['f(c)']:.6f}\n"
        )

    salida += f"\nRESULTADO: x = {resultado:.8f}"
    salida += f"\nITERACIONES: {len(iteraciones)}"

    return salida
