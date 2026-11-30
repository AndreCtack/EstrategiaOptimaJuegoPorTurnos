Algoritmo JuegoEstrategiaPD
    Definir n, tam, i, j, ops Como Entero;
    Definir tomarIzq, tomarDer Como Entero;
    Definir temp1, temp2, minimo Como Entero;
    Definir monedas, dp Como Entero;

    n <- 4;
    ops <- 0;

    Dimension monedas[4];
    Dimension dp[4, 4];

    monedas[1] <- 8;
    monedas[2] <- 15;
    monedas[3] <- 3;
    monedas[4] <- 7;

    Para tam <- 1 Hasta n Con Paso 1 Hacer
        Para i <- 1 Hasta n - tam + 1 Con Paso 1 Hacer
            j <- i + tam - 1;
            ops <- ops + 1;

            Si i = j Entonces
                dp[i, j] <- monedas[i];
            SiNo
                Si j = i + 1 Entonces
                    Si monedas[i] > monedas[j] Entonces
                        dp[i, j] <- monedas[i];
                    SiNo
                        dp[i, j] <- monedas[j];
                    FinSi
                SiNo
                    // Opcion de tomar la moneda izquierda
                    temp1 <- dp[i + 2, j];
                    temp2 <- dp[i + 1, j - 1];

                    Si temp1 < temp2 Entonces
                        minimo <- temp1;
                    SiNo
                        minimo <- temp2;
                    FinSi

                    tomarIzq <- monedas[i] + minimo;

                    // Opcion de tomar la moneda derecha
                    temp1 <- dp[i + 1, j - 1];
                    temp2 <- dp[i, j - 2];

                    Si temp1 < temp2 Entonces
                        minimo <- temp1;
                    SiNo
                        minimo <- temp2;
                    FinSi

                    tomarDer <- monedas[j] + minimo;

                    // Elegir el mayor beneficio
                    Si tomarIzq > tomarDer Entonces
                        dp[i, j] <- tomarIzq;
                    SiNo
                        dp[i, j] <- tomarDer;
                    FinSi
                FinSi
            FinSi
        FinPara
    FinPara

    Escribir "Puntaje maximo (PD): ", dp[1, n];
    Escribir "Total de operaciones: ", ops;

FinAlgoritmo