
import json
import math
import gradio as gr
from dotenv import load_dotenv
from google import genai

from metodos.biseccion import resolver_biseccion
from metodos.newton_raphson import resolver_newton_raphson
from metodos.eliminacion_gaussiana import resolver_eliminacion_gaussiana
from metodos.factorizacion_lu import resolver_factorizacion_lu
from metodos.jacobi import resolver_jacobi
from metodos.gauss_seidel import resolver_gauss_seidel
from metodos.lagrange import resolver_lagrange
from metodos.newton_diferencias import resolver_newton_diferencias
from metodos.minimos_cuadrados import resolver_minimos_cuadrados
from metodos.trapecio import resolver_trapecio
from metodos.simpson import resolver_simpson
from metodos.diferencias_finitas import resolver_diferencias_finitas
from metodos.euler import resolver_euler
from metodos.rk4 import resolver_rk4
from metodos.adams_bashforth import resolver_adams_bashforth
from metodos.gradiente_descendente import resolver_gradiente_descendente
from metodos.algoritmos_geneticos import resolver_algoritmos_geneticos
from metodos.errores_punto_flotante import resolver_errores_punto_flotante


load_dotenv()
client = genai.Client()

MODELO = "gemini-3.5-flash-lite"


METODOS = [
    "errores-y-punto-flotante",
    "biseccion",
    "newton-raphson",
    "eliminacion-gaussiana",
    "factorizacion-lu",
    "jacobi",
    "gauss-seidel",
    "lagrange",
    "newton-diferencias-divididas",
    "minimos-cuadrados",
    "trapecio",
    "simpson",
    "diferencias-finitas",
    "euler",
    "rk4",
    "adams-bashforth",
    "gradiente-descendente",
    "algoritmos-geneticos"
]


CAMPOS_REQUERIDOS = {
    "biseccion": ["funcion", "intervalo"],
    "newton-raphson": ["funcion", "x0"],
    "eliminacion-gaussiana": ["matriz", "resultados"],
    "factorizacion-lu": ["matriz", "resultados"],
    "jacobi": ["matriz", "resultados"],
    "gauss-seidel": ["matriz", "resultados"],
    "lagrange": ["x_valores", "y_valores"],
    "newton-diferencias-divididas": ["x_valores", "y_valores"],
    "minimos-cuadrados": ["valores_x", "valores_y"],
    "trapecio": ["funcion", "a", "b"],
    "simpson": ["funcion", "a", "b"],
    "diferencias-finitas": ["funcion", "x0", "h"],
    "euler": ["funcion", "x0", "y0", "h", "xf"],
    "rk4": ["funcion", "x0", "y0", "h", "xf"],
    "adams-bashforth": ["funcion", "x0", "y0", "h", "xf", "y1"],
    "gradiente-descendente": ["funcion", "valores_iniciales"],
    "algoritmos-geneticos": ["funcion", "limites"]
}


def es_numero(valor):
    return (
        isinstance(valor, (int, float))
        and not isinstance(valor, bool)
        and math.isfinite(valor)
    )


def validar_lista_numerica(valor, nombre):
    if not isinstance(valor, list) or not valor:
        raise ValueError(
            f"El campo '{nombre}' debe ser una lista de números."
        )

    if not all(es_numero(elemento) for elemento in valor):
        raise ValueError(
            f"El campo '{nombre}' contiene valores no numéricos."
        )

    return valor


def validar_matriz(matriz, resultados):
    if not isinstance(matriz, list) or not matriz:
        raise ValueError("La matriz debe ser una lista de filas.")

    if not isinstance(resultados, list) or not resultados:
        raise ValueError("'resultados' debe ser una lista de números.")

    n = len(resultados)

    if len(matriz) != n or any(
        not isinstance(fila, list) or len(fila) != n
        for fila in matriz
    ):
        raise ValueError(
            "La matriz debe ser cuadrada y compatible con el vector."
        )

    if (
        not all(es_numero(v) for fila in matriz for v in fila)
        or not all(es_numero(v) for v in resultados)
    ):
        raise ValueError(
            "La matriz y el vector deben contener números finitos."
        )


def ejecutar_metodo(metodo, datos):

    tolerancia = datos.get("tolerancia", 0.0001)
    max_iteraciones = datos.get("max_iteraciones", 100)

    if metodo == "biseccion":
        a, b = datos["intervalo"]

        return resolver_biseccion(
            datos["funcion"],
            float(a),
            float(b),
            float(tolerancia),
            int(max_iteraciones)
        )

    if metodo == "newton-raphson":
        return resolver_newton_raphson(
            datos["funcion"],
            float(datos["x0"]),
            float(tolerancia),
            int(max_iteraciones)
        )

    if metodo == "eliminacion-gaussiana":
        validar_matriz(datos["matriz"], datos["resultados"])

        return resolver_eliminacion_gaussiana(
            datos["matriz"],
            datos["resultados"]
        )

    if metodo == "factorizacion-lu":
        validar_matriz(datos["matriz"], datos["resultados"])

        return resolver_factorizacion_lu(
            datos["matriz"],
            datos["resultados"]
        )

    if metodo == "jacobi":
        validar_matriz(datos["matriz"], datos["resultados"])

        return resolver_jacobi(
            datos["matriz"],
            datos["resultados"],
            float(tolerancia),
            int(max_iteraciones)
        )

    if metodo == "gauss-seidel":
        validar_matriz(datos["matriz"], datos["resultados"])

        return resolver_gauss_seidel(
            datos["matriz"],
            datos["resultados"],
            float(tolerancia),
            int(max_iteraciones)
        )

    if metodo == "lagrange":
        xs = validar_lista_numerica(
            datos["x_valores"], "x_valores"
        )
        ys = validar_lista_numerica(
            datos["y_valores"], "y_valores"
        )

        return resolver_lagrange(
            xs, ys, datos.get("x_evaluar")
        )

    if metodo == "newton-diferencias-divididas":
        xs = validar_lista_numerica(
            datos["x_valores"], "x_valores"
        )
        ys = validar_lista_numerica(
            datos["y_valores"], "y_valores"
        )

        return resolver_newton_diferencias(
            xs, ys, datos.get("x_evaluar")
        )

    if metodo == "minimos-cuadrados":
        xs = validar_lista_numerica(
            datos["valores_x"], "valores_x"
        )
        ys = validar_lista_numerica(
            datos["valores_y"], "valores_y"
        )

        return resolver_minimos_cuadrados(
            xs,
            ys,
            int(datos.get("grado", 1)),
            datos.get("x_evaluar")
        )

    if metodo == "trapecio":
        return resolver_trapecio(
            datos["funcion"],
            float(datos["a"]),
            float(datos["b"]),
            int(datos.get("n", 1))
        )

    if metodo == "simpson":
        return resolver_simpson(
            datos["funcion"],
            float(datos["a"]),
            float(datos["b"]),
            int(datos.get("n", 2))
        )

    if metodo == "diferencias-finitas":
        return resolver_diferencias_finitas(
            datos["funcion"],
            float(datos["x0"]),
            float(datos["h"]),
            int(datos.get("orden", 1))
        )

    if metodo == "euler":
        return resolver_euler(
            datos["funcion"],
            float(datos["x0"]),
            float(datos["y0"]),
            float(datos["h"]),
            float(datos["xf"])
        )

    if metodo == "rk4":
        return resolver_rk4(
            datos["funcion"],
            float(datos["x0"]),
            float(datos["y0"]),
            float(datos["h"]),
            float(datos["xf"])
        )

    if metodo == "adams-bashforth":
        return resolver_adams_bashforth(
            datos["funcion"],
            float(datos["x0"]),
            float(datos["y0"]),
            float(datos["h"]),
            float(datos["xf"]),
            float(datos["y1"])
        )

    if metodo == "gradiente-descendente":
        iniciales = validar_lista_numerica(
            datos["valores_iniciales"],
            "valores_iniciales"
        )

        return resolver_gradiente_descendente(
            datos["funcion"],
            iniciales,
            float(datos.get("tasa_aprendizaje", 0.01)),
            float(tolerancia),
            int(datos.get("max_iteraciones", 1000))
        )

    if metodo == "algoritmos-geneticos":
        limites = validar_lista_numerica(
            datos["limites"], "limites"
        )

        if len(limites) != 2:
            raise ValueError(
                "'limites' debe contener dos valores."
            )

        return resolver_algoritmos_geneticos(
            datos["funcion"],
            limites,
            int(datos.get("poblacion", 50)),
            int(datos.get("generaciones", 100)),
            float(datos.get("tasa_mutacion", 0.1))
        )

    if metodo == "errores-y-punto-flotante":
        permitidos = {
            "valor",
            "valor_real",
            "valor_aproximado",
            "decimales",
            "a",
            "b",
            "error_a",
            "error_b",
            "operacion"
        }

        parametros = {
            k: v for k, v in datos.items()
            if k in permitidos
        }

        if not parametros:
            raise ValueError(
                "Indica los datos del cálculo de errores."
            )

        return resolver_errores_punto_flotante(**parametros)

    raise ValueError(
        "El método identificado no está disponible."
    )

def resolver_problema(problema):

    if not problema or not problema.strip():
        return "Escribe un problema matemático."

    instrucciones = f"""
Eres un identificador de métodos numéricos.
Analiza el problema y devuelve exclusivamente JSON válido.

Métodos permitidos:
{METODOS}

Usa exactamente estos identificadores.

Extrae los datos sin resolver el ejercicio.
No inventes valores.
No cambies los datos proporcionados.

Estructura:
{{
    "metodo": "identificador",
    "categoria": "categoria",
    "datos": {{}},
    "datos_faltantes": [],
    "estado": "identificado"
}}

CAMPOS POR MÉTODO:

biseccion:
funcion, intervalo [a,b]

newton-raphson:
funcion, x0

eliminacion-gaussiana:
matriz, resultados

factorizacion-lu:
matriz, resultados

jacobi:
matriz, resultados

gauss-seidel:
matriz, resultados

lagrange:
x_valores, y_valores, x_evaluar opcional

newton-diferencias-divididas:
x_valores, y_valores, x_evaluar opcional

minimos-cuadrados:
valores_x, valores_y, grado opcional, x_evaluar opcional

trapecio:
funcion, a, b, n opcional

simpson:
funcion, a, b, n opcional

diferencias-finitas:
funcion, x0, h, orden opcional

euler:
funcion, x0, y0, h, xf

rk4:
funcion, x0, y0, h, xf

adams-bashforth:
funcion, x0, y0, h, xf, y1

gradiente-descendente:
funcion, valores_iniciales

algoritmos-geneticos:
funcion, limites [minimo,maximo]

errores-y-punto-flotante:
Extrae los campos que correspondan:
valor, valor_real, valor_aproximado, decimales,
a, b, error_a, error_b, operacion.

La tolerancia es opcional y su valor predeterminado es 0.0001.
max_iteraciones es opcional y su valor predeterminado es 100.
No los incluyas en datos_faltantes.

En datos_faltantes indica todos los parámetros indispensables
que realmente no aparezcan en el problema.

Si no puedes identificar un método permitido,
usa estado "no_identificado".

Problema:
{problema}
"""

    try:
        respuesta = client.models.generate_content(
            model=MODELO,
            contents=instrucciones,
            config={
                "response_mime_type": "application/json",
                "temperature": 0
            }
        )

        datos = json.loads(respuesta.text)

        metodo = datos.get("metodo")
        parametros = datos.get("datos", {})

        if metodo not in METODOS:
            return "No se pudo identificar un método numérico válido."

        if not isinstance(parametros, dict):
            return "ERROR: Los parámetros recibidos no tienen un formato válido."

        if datos.get("estado") == "no_identificado":
            return "No se pudo identificar el método numérico."

        # Comprobar campos obligatorios
        requeridos = CAMPOS_REQUERIDOS.get(metodo, [])

        faltantes = [
            campo for campo in requeridos
            if campo not in parametros or parametros[campo] is None
        ]

        # Comprobar datos de errores y punto flotante
        if metodo == "errores-y-punto-flotante":
            tiene_redondeo = "valor" in parametros
            tiene_error = (
                "valor_real" in parametros
                and "valor_aproximado" in parametros
            )
            tiene_propagacion = (
                parametros.get("operacion") in ["+", "-", "*", "/"]
                and all(
                    campo in parametros
                    for campo in ["a", "b", "error_a", "error_b"]
                )
            )

            if not (tiene_redondeo or tiene_error or tiene_propagacion):
                return (
                    "DATOS FALTANTES:\n"
                    "Indica el valor, los valores real y aproximado, "
                    "o los datos de propagación de errores."
                )

        if faltantes:
            return (
                "MÉTODO IDENTIFICADO: "
                + metodo.upper()
                + "\n\nDATOS FALTANTES:\n"
                + "\n".join(faltantes)
            )

        # Ejecutar método matemático
        try:
            resultado = ejecutar_metodo(metodo, parametros)

            return (
                "MÉTODO IDENTIFICADO: "
                + metodo.upper()
                + "\n\n"
                + str(resultado)
            )

        except Exception as error:
            return (
                "ERROR EN EL CÁLCULO:\n"
                + str(error)
            )

    except json.JSONDecodeError:
        return "ERROR: Gemini no devolvió un JSON válido."

    except Exception as error:
        return f"ERROR:\n{error}"


# INTERFAZ GRADIO

with gr.Blocks(
    title="MathSolver AI",
    theme=gr.themes.Soft()
) as app:

    gr.Markdown(
        """
        # MathSolver AI

        ### Sistema inteligente de resolución de métodos numéricos

        Escribe tu problema matemático y obtén su solución
        mediante el método numérico correspondiente.
        """
    )

    problema = gr.Textbox(
        label="Problema matemático",
        placeholder=(
            "Ejemplo: Resolver x^2 - 4 = 0 "
            "mediante bisección, intervalo [0, 3]."
        ),
        lines=4
    )

    boton = gr.Button(
        "Resolver problema",
        variant="primary"
    )

    resultado = gr.Textbox(
        label="Procedimiento y resultado",
        lines=22,
        interactive=False
    )

    boton.click(
        fn=resolver_problema,
        inputs=problema,
        outputs=resultado
    )

    gr.ClearButton(
        [problema, resultado],
        value="Limpiar"
    )


if __name__ == "__main__":
    app.launch()

