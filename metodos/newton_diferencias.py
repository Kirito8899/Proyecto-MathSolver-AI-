
import sympy as sp


def resolver_newton_diferencias(x_valores, y_valores, x_evaluar=None):

    if len(x_valores) != len(y_valores):
        return "ERROR: Las listas deben tener la misma cantidad de datos."

    if len(x_valores) < 2:
        return "ERROR: Se necesitan al menos dos puntos."

    if len(set(x_valores)) != len(x_valores):
        return "ERROR: Los valores de x no pueden repetirse."

    if not all(
        isinstance(v, (int, float)) and sp.sympify(v).is_finite
        for v in x_valores + y_valores
    ):
        return "ERROR: Todos los datos deben ser numéricos y finitos."

    n = len(x_valores)

    tabla = [[0.0] * n for _ in range(n)]

    for i in range(n):
        tabla[i][0] = float(y_valores[i])

    salida = "MÉTODO: NEWTON POR DIFERENCIAS DIVIDIDAS\n\n"
    salida += "TABLA DE DIFERENCIAS\n\n"

    for j in range(1, n):
        for i in range(n - j):
            denominador = x_valores[i + j] - x_valores[i]

            tabla[i][j] = (
                tabla[i + 1][j - 1] - tabla[i][j - 1]
            ) / denominador

    for i in range(n):
        salida += f"{x_valores[i]} | "

        for j in range(n - i):
            salida += f"{tabla[i][j]:.6f} | "

        salida += "\n"

    x = sp.Symbol("x")

    polinomio = sp.Float(tabla[0][0])
    producto = 1

    for i in range(1, n):
        producto *= (x - x_valores[i - 1])
        polinomio += sp.Float(tabla[0][i]) * producto

    polinomio = sp.expand(polinomio)

    salida += "\nPOLINOMIO RESULTANTE\n\n"
    salida += f"P(x) = {polinomio}\n"

    if x_evaluar is not None:
        resultado = polinomio.subs(x, x_evaluar)

        salida += "\nEVALUACIÓN NUMÉRICA\n\n"
        salida += f"P({x_evaluar}) = {float(resultado):.8f}"

    return salida
