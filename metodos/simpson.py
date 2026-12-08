
import sympy as sp


def resolver_simpson(funcion, a, b, n=2):
    if n < 2 or n % 2 != 0:
        return "ERROR: El número de subintervalos debe ser par y mayor o igual a 2."

    try:
        x = sp.Symbol("x")
        funcion = funcion.replace("^", "**")

        if "=" in funcion:
            izquierda, derecha = funcion.split("=", 1)
            expresion = sp.sympify(izquierda) - sp.sympify(derecha)
        else:
            expresion = sp.sympify(funcion)

        f = sp.lambdify(x, expresion, "math")

        h = (b - a) / n
        suma = f(a) + f(b)

        salida = "MÉTODO: SIMPSON 1/3\n\n"
        salida += f"a = {a}\nb = {b}\nn = {n}\nh = {h:.8f}\n\n"
        salida += "EVALUACIONES\n\n"

        for i in range(n + 1):
            xi = a + i * h
            fxi = f(xi)

            if i == 0 or i == n:
                peso = 1
            elif i % 2 == 1:
                peso = 4
                suma += 4 * fxi
            else:
                peso = 2
                suma += 2 * fxi

            salida += (
                f"{i} | x={xi:.6f} | "
                f"f(x)={fxi:.6f} | peso={peso}\n"
            )

        resultado = (h / 3) * suma

        salida += f"\nRESULTADO: I = {resultado:.8f}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular la integral. {error}"
