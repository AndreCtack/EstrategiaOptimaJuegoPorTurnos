def juego_fuerza_bruta(monedas, mostrar_intentos=False):
    """
    Calcula el puntaje máximo que puede garantizar el primer jugador
    mediante fuerza bruta y recursividad.

    Si mostrar_intentos=True, muestra cada llamada recursiva y el
    resultado obtenido para el intervalo de monedas evaluado.

    Retorna:
        (puntaje_maximo, cantidad_de_llamadas_recursivas)
    """
    operaciones = 0 # Contador total de llamadas recursivas

    def resolver(i, j):
        nonlocal operaciones # Permite actualizar el contador de la función principal
        operaciones += 1

        if mostrar_intentos:
            print(f"Intento {operaciones}: evaluar monedas desde la posición {i} hasta {j}")
        # Casos base (parada): sin monedas (0), 1 moneda o 2 monedas (la mayor)
        if i > j:
            resultado = 0
        elif i == j:
            resultado = monedas[i]
        elif j == i + 1:
            resultado = max(monedas[i], monedas[j])
        else:
            tomar_izquierda = monedas[i] + min(
                resolver(i + 2, j),
                resolver(i + 1, j - 1)
            )
            tomar_derecha = monedas[j] + min(
                resolver(i + 1, j - 1),
                resolver(i, j - 2)
            )
            resultado = max(tomar_izquierda, tomar_derecha) # Elegimos la jugada que asegura el mayor puntaje

        if mostrar_intentos:
            print(f"  Resultado del intento {operaciones}: {resultado}")

        return resultado
        
    # Arrancamos evaluando la fila completa (desde el índice 0 hasta el último)
    puntaje = resolver(0, len(monedas) - 1)
    return puntaje, operaciones

# Prueba rápida con las 4 monedas base mostrando cada llamada recursiva
if __name__ == "__main__":
    monedas = [8, 15, 3, 7]
    print("ALGORITMO DE FUERZA BRUTA")
    print("Monedas:", monedas)
    print("\nMostrando los intentos del algoritmo...\n")

    puntaje, operaciones = juego_fuerza_bruta(monedas, mostrar_intentos=True)

    print("\nRESULTADO FINAL")
    print("Puntaje máximo del primer jugador:", puntaje)
    print("Total de intentos (llamadas recursivas):", operaciones)
