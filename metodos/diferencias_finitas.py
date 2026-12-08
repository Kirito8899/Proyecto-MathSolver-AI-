
import sympy as sp


def resolver_diferencias_finitas(funcion, x0, h, orden=1):
    if h == 0:
        return "ERROR: El paso h no puede ser cero."

    if orden not in (1, 2, 3):
        return "ERROR: El orden debe ser 1, 2 o 3."

    try:
        x = sp.Symbol("x")
        funcion = funcion.replace("^", "**")

        expresion = sp.sympify(funcion)
        f = sp.lambdify(x, expresion, "math")

        salida = "MÉTODO: DIFERENCIAS FINITAS\n\n"
        salida += f"x0 = {x0}\nh = {h}\norden = {orden}\n\n"

        if orden == 1:
            adelante = (f(x0 + h) - f(x0)) / h
            atras = (f(x0) - f(x0 - h)) / h
            centrada = (f(x0 + h) - f(x0 - h)) / (2 * h)

            salida += "DIFERENCIACIÓN DE PRIMER ORDEN\n\n"
            salida += f"f'(x0) adelante = {adelante:.8f}\n"
            salida += f"f'(x0) atrás = {atras:.8f}\n"
            salida += f"f'(x0) centrada = {centrada:.8f}\n"

        elif orden == 2:
            centrada = (
                f(x0 + h) - 2 * f(x0) + f(x0 - h)
            ) / h**2

            salida += "DIFERENCIACIÓN DE SEGUNDO ORDEN\n\n"
            salida += f"f''(x0) centrada = {centrada:.8f}\n"

        else:
            centrada = (
                f(x0 + 2*h) - 2*f(x0 + h)
                + 2*f(x0 - h) - f(x0 - 2*h)
            ) / (2 * h**3)

            salida += "DIFERENCIACIÓN DE TERCER ORDEN\n\n"
            salida += f"f'''(x0) centrada = {centrada:.8f}\n"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
