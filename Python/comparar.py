import random
from time import perf_counter
from juego_fuerza_bruta import juego_fuerza_bruta
from juego_prog_dinamica import juego_programacion_dinamica


def comparar_algoritmos():
    random.seed(42) # Semilla fija -> resultados reproducibles

    escenarios = [
        ("Escenario 1 (Base)", [8, 15, 3, 7]),
        ("Escenario 2 (Mediano)", [random.randint(1, 50) for _ in range(16)]),
        ("Escenario 3 (Grande)", [random.randint(1, 50) for _ in range(24)]),
    ]

    for nombre, monedas in escenarios:  # Probamos cada escenario con ambos algoritmos
        print(f"\n{nombre}")
        print("Cantidad de monedas:", len(monedas))
        print("Monedas:", monedas)

        inicio = perf_counter() # Cronometramos Fuerza Bruta
        resultado_fb, operaciones_fb = juego_fuerza_bruta(monedas)
        tiempo_fb = perf_counter() - inicio

        inicio = perf_counter() # Cronometramos Programación Dinámica
        resultado_dp, operaciones_dp = juego_programacion_dinamica(monedas) 
        tiempo_dp = perf_counter() - inicio

        print("\nFUERZA BRUTA") # Resultados con fuerza bruta
        print("Puntaje máximo:", resultado_fb)
        print("Llamadas recursivas:", operaciones_fb)
        print(f"Tiempo: {tiempo_fb:.6f} segundos")

        print("\nPROGRAMACIÓN DINÁMICA") # Resultados con programación dinámica
        print("Puntaje máximo:", resultado_dp)
        print("Celdas calculadas:", operaciones_dp)
        print(f"Tiempo: {tiempo_dp:.6f} segundos") 

        # Comprobamos que ambos algoritmos den el mismo puntaje
        print("\n¿Ambos resultados coinciden?:", resultado_fb == resultado_dp) 


if __name__ == "__main__":
    comparar_algoritmos()


