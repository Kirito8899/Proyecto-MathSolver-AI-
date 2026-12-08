
import sympy as sp


def resolver_gradiente_descendente(
    funcion,
    valores_iniciales,
    tasa_aprendizaje=0.01,
    tolerancia=0.0001,
    max_iteraciones=1000
):
    try:
        if tasa_aprendizaje <= 0:
            return "ERROR: La tasa de aprendizaje debe ser mayor que cero."

        if tolerancia <= 0 or max_iteraciones < 1:
            return "ERROR: Tolerancia o iteraciones no válidas."

        variables = sp.symbols(
            " ".join([f"x{i}" for i in range(len(valores_iniciales))])
        )

        if len(valores_iniciales) == 1:
            variables = (variables,)

        expresion = sp.sympify(funcion.replace("^", "**"))

        gradiente = [
            sp.diff(expresion, variable)
            for variable in variables
        ]

        funcion_eval = sp.lambdify(variables, expresion, "numpy")
        gradiente_eval = sp.lambdify(variables, gradiente, "numpy")

        punto = [float(v) for v in valores_iniciales]

        salida = "MÉTODO: GRADIENTE DESCENDENTE\n\n"
        salida += "ITERACIONES NUMÉRICAS\n\n"

        for i in range(1, max_iteraciones + 1):
            valor = float(funcion_eval(*punto))
            grad = gradiente_eval(*punto)

            grad = [
                float(g) for g in grad
            ]

            norma = sum(g**2 for g in grad) ** 0.5

            salida += (
                f"{i} | x={punto} | "
                f"f(x)={valor:.8f} | "
                f"||grad||={norma:.8f}\n"
            )

            if norma < tolerancia:
                break

            punto = [
                punto[j] - tasa_aprendizaje * grad[j]
                for j in range(len(punto))
            ]

        salida += "\nRESULTADO\n\n"

        for i, valor in enumerate(punto):
            salida += f"x{i} = {valor:.8f}\n"

        salida += f"f(x) = {float(funcion_eval(*punto)):.8f}"
        salida += f"\nITERACIONES: {i}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
