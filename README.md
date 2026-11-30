# Estrategia Óptima en un Juego por Turnos

Proyecto académico de **Universidad Privada del Norte (UPN)** — Facultad de Ingeniería (Ingeniería de Sistemas Computacionales).

Este repositorio implementa y compara dos enfoques para resolver el problema clásico de la **Estrategia Óptima en un Juego de Monedas por Turnos**:
1. **Fuerza Bruta (Recursivo Minimax)** — Complejidad $O(2^n)$
2. **Programación Dinámica (Iterativo Bottom-Up)** — Complejidad $O(n^2)$

## Descripción del problema
Dos jugadores se turnan frente a una fila de monedas con puntajes visibles. En cada turno, un jugador solo puede elegir la moneda del extremo izquierdo o del extremo derecho. Asumiendo que el rival también juega de forma óptima, el objetivo es hallar el **puntaje máximo asegurado** para el primer jugador.

## Estructura del repositorio
```text
EstrategiaOptimaJuegoPorTurnos/
├── Pseint/
│   ├── 01_juego_fuerza_bruta.psc
│   └── 02_juego_prog_dinamica.psc
└── Python/
    ├── juego_fuerza_bruta.py
    ├── juego_prog_dinamica.py
    └── comparar.py
```

## Cómo ejecutar

### En Python (no requiere librerías externas)
Desde la carpeta `Python/`:
```bash
python comparar.py
```
También puedes ejecutar cada algoritmo por separado sobre el caso base `[8, 15, 3, 7]`:
```bash
python juego_fuerza_bruta.py
python juego_prog_dinamica.py
```

### En PSeInt
Abrir `01_juego_fuerza_bruta.psc` o `02_juego_prog_dinamica.psc` en PSeInt (compatible con **Perfil Flexible** y **Perfil Estricto**) y ejecutar directamente con el ejemplo base `[8, 15, 3, 7]`.

## Resultados de la comparativa (`comparar.py` con `random.seed(42)`)

| Escenario | Monedas (`n`) | Puntaje Óptimo | Ops. Fuerza Bruta | Ops. Prog. Dinámica | Mejora en Operaciones |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Escenario 1 (Base) | 4 | 22 | 5 | 10 | Demostrativo |
| Escenario 2 (Mediano) | 16 | 241 | 21,845 | 136 | 99.38% menos (160×) |
| Escenario 3 (Grande) | 24 | 358 | 5,592,405 | 300 | 99.99% menos (18,641×) |

## Integrantes
- Carlos Andre Alcantara Quispe
- Cesar Alonso Arredondo Pachas
- Jesus Edward Albino Chauca Vega
- Jheyson Fernando Calderon Alcantara

