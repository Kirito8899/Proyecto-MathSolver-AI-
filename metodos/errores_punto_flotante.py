
import struct


def resolver_errores_punto_flotante(
    valor=None,
    valor_real=None,
    valor_aproximado=None,
    decimales=4,
    a=None,
    b=None,
    error_a=None,
    error_b=None,
    operacion=None
):
    try:
        salida = "MÉTODO: ERRORES Y PUNTO FLOTANTE\n\n"

        # REDONDEO Y TRUNCAMIENTO
        if valor is not None:
            valor = float(valor)

            redondeado = round(valor, decimales)
            factor = 10 ** decimales
            truncado = int(valor * factor) / factor

            salida += "REDONDEO Y TRUNCAMIENTO\n\n"
            salida += f"Valor original = {valor}\n"
            salida += f"Redondeado = {redondeado}\n"
            salida += f"Truncado = {truncado}\n\n"

            # IEEE 754
            bits_32 = struct.unpack(
                "!I", struct.pack("!f", valor)
            )[0]

            bits_64 = struct.unpack(
                "!Q", struct.pack("!d", valor)
            )[0]

            salida += "REPRESENTACIÓN IEEE 754\n\n"
            salida += f"Float 32 = {bits_32:032b}\n"
            salida += f"Float 64 = {bits_64:064b}\n\n"

        # ERROR ABSOLUTO Y RELATIVO
        if valor_real is not None and valor_aproximado is not None:
            real = float(valor_real)
            aproximado = float(valor_aproximado)

            error_absoluto = abs(real - aproximado)

            salida += "ERRORES NUMÉRICOS\n\n"
            salida += f"Error absoluto = {error_absoluto:.10f}\n"

            if real != 0:
                error_relativo = error_absoluto / abs(real)
                salida += f"Error relativo = {error_relativo:.10f}\n"
                salida += f"Error porcentual = {error_relativo * 100:.8f}%\n"
            else:
                salida += "Error relativo = No definido\n"

            salida += "\n"

        # PROPAGACIÓN DE ERRORES
        if operacion is not None:
            if None in (a, b, error_a, error_b):
                return "ERROR: Se necesitan a, b, error_a y error_b."

            a = float(a)
            b = float(b)
            error_a = abs(float(error_a))
            error_b = abs(float(error_b))

            salida += "PROPAGACIÓN DE ERRORES\n\n"

            if operacion in ("+", "-"):
                error = error_a + error_b

            elif operacion == "*":
                error = abs(b) * error_a + abs(a) * error_b

            elif operacion == "/":
                if b == 0:
                    return "ERROR: No se puede dividir entre cero."

                error = (
                    error_a / abs(b)
                    + abs(a) * error_b / (b ** 2)
                )

            else:
                return "ERROR: Operación no válida."

            salida += f"Operación = {operacion}\n"
            salida += f"Error propagado = {error:.10f}\n"

        if salida == "MÉTODO: ERRORES Y PUNTO FLOTANTE\n\n":
            return "ERROR: No se proporcionaron datos para calcular."

        return salida

    except Exception as error:
        return f"ERROR: No se pudo calcular. {error}"
