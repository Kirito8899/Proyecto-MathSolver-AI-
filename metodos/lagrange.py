
import sympy as sp


def resolver_lagrange(x_valores, y_valores, x_evaluar=None):

    if len(x_valores) != len(y_valores):
        return "ERROR: Las listas deben tener la misma cantidad de datos."

    if len(x_valores) < 2:
        return "ERROR: Se necesitan al menos dos puntos."

    if len(set(x_valores)) != len(x_valores):
        return "ERROR: Los valores de x no pueden repetirse."

    if any(not isinstance(v, (int, float)) for v in x_valores + y_valores):
        return "ERROR: Todos los datos deben ser numéricos."

    x = sp.Symbol("x")

    n = len(x_valores)
    polinomio = 0

    salida = "MÉTODO: INTERPOLACIÓN DE LAGRANGE\n\n"
    salida += "TABLA DE DATOS\n\n"

    for i in range(n):
        salida += f"{x_valores[i]} | {y_valores[i]}\n"

    salida += "\nPOLINOMIO DE LAGRANGE\n\n"

    for i in range(n):

        termino = sp.Integer(1)

        for j in range(n):

            if i != j:
                termino *= (
                    (x - x_valores[j]) /
                    (x_valores[i] - x_valores[j])
                )

        salida += f"L{i}(x) = {sp.expand(termino)}\n"

        polinomio += y_valores[i] * termino

    polinomio = sp.expand(polinomio)

    salida += "\nPOLINOMIO RESULTANTE\n\n"
    salida += f"P(x) = {polinomio}\n"

    if x_evaluar is not None:

        resultado = polinomio.subs(x, x_evaluar)

        salida += "\nEVALUACIÓN NUMÉRICA\n\n"
        salida += f"P({x_evaluar}) = {float(resultado):.8f}"

    return salida
