
import numpy as np
import sympy as sp


def resolver_algoritmos_geneticos(
    funcion,
    limites,
    poblacion=50,
    generaciones=100,
    tasa_mutacion=0.1
):
    try:
        if poblacion < 2 or generaciones < 1:
            return "ERROR: Población o generaciones no válidas."

        if not 0 <= tasa_mutacion <= 1:
            return "ERROR: La tasa de mutación debe estar entre 0 y 1."

        x = sp.Symbol("x")
        expresion = sp.sympify(funcion.replace("^", "**"))
        f = sp.lambdify(x, expresion, "numpy")

        minimo, maximo = limites

        if minimo >= maximo:
            return "ERROR: Los límites no son válidos."

        individuos = np.random.uniform(minimo, maximo, poblacion)

        salida = "MÉTODO: ALGORITMO GENÉTICO\n\n"
        salida += "GENERACIONES NUMÉRICAS\n\n"

        for generacion in range(1, generaciones + 1):

            aptitudes = np.array([float(f(i)) for i in individuos])

            if not np.all(np.isfinite(aptitudes)):
                return "ERROR: La función produjo valores no válidos."

            mejor_indice = np.argmin(aptitudes)
            mejor = individuos[mejor_indice]
            mejor_valor = aptitudes[mejor_indice]

            salida += (
                f"{generacion} | x={mejor:.8f} | "
                f"f(x)={mejor_valor:.8f}\n"
            )

            seleccionados = []

            for _ in range(poblacion):
                candidatos = np.random.choice(
                    poblacion, size=3, replace=True
                )
                ganador = candidatos[
                    np.argmin(aptitudes[candidatos])
                ]
                seleccionados.append(individuos[ganador])

            nueva_poblacion = [mejor]

            while len(nueva_poblacion) < poblacion:
                padre1, padre2 = np.random.choice(
                    seleccionados, size=2, replace=True
                )

                hijo = (padre1 + padre2) / 2

                if np.random.random() < tasa_mutacion:
                    hijo += np.random.normal(
                        0, (maximo - minimo) * 0.1
                    )

                hijo = np.clip(hijo, minimo, maximo)
                nueva_poblacion.append(hijo)

            individuos = np.array(nueva_poblacion)

        aptitudes = np.array([float(f(i)) for i in individuos])
        mejor_indice = np.argmin(aptitudes)

        resultado = individuos[mejor_indice]
        valor = aptitudes[mejor_indice]

        salida += f"\nRESULTADO: x = {resultado:.8f}"
        salida += f"\nf(x) = {valor:.8f}"
        salida += f"\nGENERACIONES: {generaciones}"

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
