def juego_programacion_dinamica(monedas):
    n = len(monedas)
    if n == 0: # Validación: si la lista está vacía, retornamos 0
        return 0, 0

    dp = [[0] * n for _ in range(n)] # Matriz dp[i][j]: guarda el puntaje máximo del tramo desde i hasta j
    operaciones = 0

    for i in range(n): # Caso base: con 1 sola moneda (diagonal principal), el puntaje es esa moneda
        dp[i][i] = monedas[i]
        operaciones += 1

    # Llenamos la tabla de menor a mayor según el tamaño del tramo (de 2 hasta n)
    for longitud in range(2, n + 1):
        for i in range(n - longitud + 1):
            j = i + longitud - 1

            x = dp[i + 2][j] if i + 2 <= j else 0
            y = dp[i + 1][j - 1] if i + 1 <= j - 1 else 0
            z = dp[i][j - 2] if i <= j - 2 else 0

            # Evaluamos elegir izquierda o derecha asumiendo que el rival deja el mínimo
            tomar_izquierda = monedas[i] + min(x, y)
            tomar_derecha = monedas[j] + min(y, z)

            dp[i][j] = max(tomar_izquierda, tomar_derecha)
            operaciones += 1

    # La respuesta del tablero completo queda en la esquina dp[0][n - 1]
    return dp[0][n - 1], operaciones

    # Prueba rápida del algoritmo con el ejemplo base de 4 monedas
if __name__ == "__main__":
    monedas = [8, 15, 3, 7]
    puntaje, operaciones = juego_programacion_dinamica(monedas)
    print("ALGORITMO DE PROGRAMACIÓN DINÁMICA")
    print("Monedas:", monedas)
    print("Puntaje máximo del primer jugador:", puntaje)
    print("Celdas calculadas:", operaciones)
