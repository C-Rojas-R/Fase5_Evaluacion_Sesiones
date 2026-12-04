# Matriz que almacena los datos de las sesiones
# Cada fila contiene: ID del cliente, duración y cantidad de clics
sesiones = [
    [101, 250, 12],
    [102, 40, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 50, 10]
]
# Función que clasifica el nivel de interacción de cada sesió
def clasificar_sesion(duracion, clics):
    # Verifica si la interacción es alta
    if duracion > 180 and clics > 8:
        return "Alto"

    # Verifica si la interacción es baja
    elif duracion < 60 or  clics <3:
        return "Bajo"

    # Si no cumple ninguna de las condiciones anteriores, es media
    else:
        return "Medio"

# Recorrer todas las sesiones almacenadas en la matriz
for sesion in sesiones:
    # Obtener los datos de cada cliente
    id_cliente = sesion [0]
    duracion = sesion [1]
    clics = sesion [2]

    # Llamar a la función para clasificar la sesión
    clasificacion = clasificar_sesion (duracion, clics)
    # Mostrar los resultados
    print("Cliente: ", id_cliente)
    print("Clasificacion: ", clasificacion)
    print("-----------------------")
