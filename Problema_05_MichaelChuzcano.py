# ==========================================================================#
# Nombre del estudiante: Michael Sebastián Chuzcano García                  #
# Grupo: 213022_898                                                         #
# Programa: Ingeniería de Sistemas                                          #   
# Código Fuente: autoría propia                                             #
# ==========================================================================#

# Constante para el límite de horas de la jornada estándar
UMBRAL_HORAS = 40

# Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
registro_horas = [
    ["Carlos Méndez", 8, 8, 9, 8, 9],     # Total: 42 -> Sobretiempo
    ["Laura Gómez", 8, 7, 8, 8, 8],       # Total: 39 -> Horario estándar
    ["Andrés Silva", 9, 9, 8, 8, 8],      # Total: 42 -> Sobretiempo
    ["Sofía Torres", 8, 8, 8, 8, 8]       # Total: 40 -> Horario estándar
]


def evaluar_jornada(recurso):
    """
    Calcula la suma total de horas semanales de un recurso
    y clasifica su jornada laboral según el umbral de 40 horas.
    """
    total_horas = 0
    # Ciclo repetitivo para sumar las horas de lunes a viernes (índices 1 al 5)
    for horas_dia in recurso[1:]:
        total_horas += horas_dia

    # Estructura de control para clasificar la jornada
    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_informe(matriz_horas):
    """Recorre la matriz y muestra el reporte final de cada recurso."""
    print("=" * 65)
    print("INFORME SEMANAL DE HORAS TRABAJADAS")
    print("=" * 65)

    for recurso in matriz_horas:
        nombre = recurso[0]
        total, clasificacion = evaluar_jornada(recurso)
        print(f"Recurso: {nombre:<15} | Total horas: {total:>2} | Jornada: {clasificacion}")

    print("=" * 65)


if __name__ == "__main__":
    mostrar_informe(registro_horas)
