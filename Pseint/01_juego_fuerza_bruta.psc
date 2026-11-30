Funcion res <- ResolverFB(monedas, i, j, ops Por Referencia)
    Definir res, tomarIzq, tomarDer Como Entero;
    Definir op1, op2, op3, op4, minimo Como Entero;

    ops <- ops + 1;

    Si i = j Entonces
        res <- monedas[i];
    SiNo
        Si j = i + 1 Entonces
            Si monedas[i] > monedas[j] Entonces
                res <- monedas[i];
            SiNo
                res <- monedas[j];
            FinSi
        SiNo
            // Opcion de tomar la moneda izquierda
            op1 <- ResolverFB(monedas, i + 2, j, ops);
            op2 <- ResolverFB(monedas, i + 1, j - 1, ops);

            Si op1 < op2 Entonces
                minimo <- op1;
            SiNo
                minimo <- op2;
            FinSi

            tomarIzq <- monedas[i] + minimo;

            // Opcion de tomar la moneda derecha
            op3 <- ResolverFB(monedas, i + 1, j - 1, ops);
            op4 <- ResolverFB(monedas, i, j - 2, ops);

            Si op3 < op4 Entonces
                minimo <- op3;
            SiNo
                minimo <- op4;
            FinSi

            tomarDer <- monedas[j] + minimo;

            // Elegir el mayor resultado
            Si tomarIzq > tomarDer Entonces
                res <- tomarIzq;
            SiNo
                res <- tomarDer;
            FinSi
        FinSi
    FinSi
FinFuncion


Algoritmo JuegoEstrategiaFuerzaBruta
    Definir n, puntaje, ops, monedas Como Entero;

    n <- 4;
    Dimension monedas[4];

    monedas[1] <- 8;
    monedas[2] <- 15;
    monedas[3] <- 3;
    monedas[4] <- 7;

    ops <- 0;

    puntaje <- ResolverFB(monedas, 1, n, ops);

    Escribir "Puntaje maximo (Fuerza Bruta): ", puntaje;
    Escribir "Total de operaciones: ", ops;

FinAlgoritmo