# PROBLEMA 5 
# FASE 5
# ELABORADO POR: CRISTIAN EDUARDO RODRIGUEZ ALEGRIA
# PROGRAMA: INGENIERIA DE SISTEMAS
# GRUPO: 213022_630

"""
Control de horas semanales por recurso.

Recibe una matriz con las horas trabajadas de lunes a viernes por cada
recurso, calcula el total semanal y clasifica la jornada laboral.

Formato de cada fila de la matriz:
    [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

Reglas de negocio:
    - Total semanal = suma de las horas de lunes a viernes.
    - Total > UMBRAL_HORAS  -> "Sobretiempo".
    - Total <= UMBRAL_HORAS -> "Horario estándar".

Uso:
    python control_horas.py
"""

import math

# --- Constantes de configuración -------------------------------------------
UMBRAL_HORAS = 40        # Horas semanales máximas para jornada estándar
COLUMNAS_ESPERADAS = 6   # 1 columna de nombre + 5 columnas de días


def validar_fila(fila):
    """Valida que una fila de la matriz cumpla el formato esperado.

    Verificaciones:
        1. La fila tiene exactamente COLUMNAS_ESPERADAS elementos.
        2. El nombre es un texto no vacío.
        3. Cada valor de horas es numérico (int o float), finito y no negativo.

    Args:
        fila (list): Registro con formato [Nombre, Lun, Mar, Mié, Jue, Vie].

    Raises:
        ValueError: Si alguna de las verificaciones falla. El mensaje
            describe la causa del error.
    """
    if len(fila) != COLUMNAS_ESPERADAS:
        raise ValueError(
            f"La fila debe tener {COLUMNAS_ESPERADAS} elementos, tiene {len(fila)}."
        )

    nombre = fila[0]
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre debe ser un texto no vacío.")

    for hora in fila[1:]:
        # bool es subclase de int en Python, por eso se excluye explícitamente
        if isinstance(hora, bool) or not isinstance(hora, (int, float)):
            raise ValueError(f"Valor no numérico: {hora!r}")
        # Rechaza NaN e infinito, que no son comparables de forma confiable
        if not math.isfinite(hora):
            raise ValueError(f"Valor no válido (NaN o infinito): {hora}")
        if hora < 0:
            raise ValueError(f"Las horas no pueden ser negativas: {hora}")


def calcular_total_horas(horas_diarias):
    """Calcula el total de horas trabajadas en la semana.

    Args:
        horas_diarias (list[int | float]): Horas de lunes a viernes.

    Returns:
        int | float: Suma de todas las horas recibidas.
    """
    return sum(horas_diarias)


def clasificar_jornada(total_horas):
    """Clasifica la jornada laboral según el total semanal.

    Un total exactamente igual al umbral se considera "Horario estándar",
    porque solo se clasifica como sobretiempo cuando lo excede.

    Args:
        total_horas (int | float): Total de horas semanales trabajadas.

    Returns:
        str: "Sobretiempo" si total_horas > UMBRAL_HORAS;
             "Horario estándar" en caso contrario.
    """
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    return "Horario estándar"


def procesar_recurso(fila):
    """Procesa un recurso: valida, suma sus horas y clasifica su jornada.

    Args:
        fila (list): Registro con formato [Nombre, Lun, Mar, Mié, Jue, Vie].

    Returns:
        tuple[str, int | float, str]: (nombre, total_horas, clasificación).

    Raises:
        ValueError: Si la fila no supera la validación.
    """
    validar_fila(fila)
    nombre = fila[0]
    total = calcular_total_horas(fila[1:])
    return nombre, total, clasificar_jornada(total)


def main():
    """Punto de entrada: procesa la matriz e imprime el reporte en consola.

    Las filas inválidas se reportan con un mensaje [ERROR] y no
    interrumpen el procesamiento de las filas restantes.
    """
    # Matriz de datos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana",    8, 8, 8, 8, 8],
        ["Carlos", 9, 9, 8, 9, 8],
        ["Lucía",  7, 8, 7, 8, 6],
        ["Pedro", 10, 9, 9, 8, 8],
    ]

    # Encabezado del reporte
    print(f"{'Recurso':<10}{'Total horas':<14}{'Clasificación'}")
    print("-" * 40)

    # Procesamiento fila por fila
    for fila in matriz_horas:
        try:
            nombre, total, clasificacion = procesar_recurso(fila)
            print(f"{nombre:<10}{total:<14}{clasificacion}")
        except ValueError as error:
            print(f"[ERROR] Fila {fila}: {error}")


if __name__ == "__main__":
    main()