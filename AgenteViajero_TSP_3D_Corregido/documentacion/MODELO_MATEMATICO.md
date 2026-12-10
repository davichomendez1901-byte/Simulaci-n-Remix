# Modelo matemático: agente viajero con 5 ciudades

## 1. Problema y datos

Se tienen cinco ciudades (A, B, C, D, E), con coordenadas planas medidas en km:

| Ciudad | X | Y |
|---|---:|---:|
| A | 0 | 0 |
| B | 2 | 8 |
| C | 7 | 7 |
| D | 10 | 1 |
| E | 4 | 3 |

Distancia entre ciudades:

\[ d_{ij}=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}. \]

Se elige la ruta que inicia en A, visita cada ciudad restante una vez, y regresa a A minimizando la suma de distancias.

## 2. Formulación del TSP

Variable binaria: `x_ij=1` si la ruta utiliza el arco dirigido de i a j; `x_ij=0` en otro caso.

\[\min \sum_{i=1}^{5}\sum_{j\ne i} d_{ij} x_{ij}.\]

Restricciones de grado (entrada y salida exactamente una vez):

\[\sum_{j\ne i} x_{ij}=1,\qquad \sum_{j\ne i}x_{ji}=1\quad \forall i.\]

Restricciones de eliminación de subrutas (formulación de subconjuntos):

\[\sum_{i\in S}\sum_{j\in S,j\ne i}x_{ij}\le |S|-1,\quad\emptyset\ne S\subsetneq V,\quad 2\le |S|\le 4.\]

Por último, `x_ij` es binaria. Las restricciones de subrutas son necesarias para que el modelo no se divida en ciclos independientes.

## 3. Solución exacta por enumeración

Al fijar A como salida y llegada, solo restan **4! = 24** permutaciones. Se enumeran todas y se selecciona la de mínima distancia.

Ruta de referencia:

\[ A\to B\to C\to D\to E\to A. \]

Longitudes:

- A–B = sqrt(68) ≈ 8.2462 km.
- B–C = sqrt(26) ≈ 5.0990 km.
- C–D = sqrt(45) ≈ 6.7082 km.
- D–E = sqrt(40) ≈ 6.3246 km.
- E–A = 5.0000 km.

Por tanto:

\[\boxed{D^*=\sqrt{68}+\sqrt{26}+\sqrt{45}+\sqrt{40}+5\approx31.377990\ \text{km}}.\]

El recorrido inverso `A–E–D–C–B–A` tiene la misma distancia porque la matriz es simétrica.

## 4. Estadística exacta de las rutas

Si se selecciona una de las 24 permutaciones posibles con distribución uniforme, `L` es la distancia total de la ruta aleatoria.

La media y desviación estándar teóricas se calculan directamente:

\[\mu_L = \frac1{24}\sum_{r=1}^{24} L_r = 36.1713355976\ \text{km}.\]

\[\sigma_L=\sqrt{\frac1{24}\sum_{r=1}^{24}(L_r-\mu_L)^2}=2.6340924870\ \text{km}.\]

## 5. Monte Carlo

Se repite 2,000 veces el experimento de seleccionar una permutación aleatoria con probabilidad uniforme. Se calcula su longitud `L_r` y la media simulada:

\[\overline L_M=\frac1M\sum_{m=1}^M L_m.\]

Esta media debería acercarse a la media teórica según la ley de los grandes números. El error relativo usado para validar es:

\[\boxed{e_\% = 100\,\frac{|\overline L_M-\mu_L|}{\mu_L}}.\]

No es necesario que todos los recorridos coincidan entre Python y AnyLogic, porque los generadores aleatorios pueden producir secuencias distintas. Lo relevante es la coincidencia estadística de **media y dispersión** y la igualdad de la distancia mínima para la misma matriz.

## 6. Animación 3D y velocidad

El vehículo sigue la solución exacta a velocidad constante `v=2 km/min`. La distancia recorrida crece como `v t` hasta completar la ruta:

\[D(t)=\min(2t,D^*),\qquad T^* = D^*/2\approx 15.689\ \text{min}.\]

En el evento `avanzarVehiculo`, AnyLogic actualiza la posición aproximadamente cada 0.1 minuto. Los cinco segmentos son interpolados linealmente según el avance de distancia. La **gráfica de AnyLogic** compara `distanciaRecorrida` con `distanciaOptima`.

**Al final deben coincidir:**

\[ D_{\mathrm{AnyLogic}}(T^*)=D_{\mathrm{Python}}=31.377990\ \text{km}.\]

Este caso usa coordenadas euclidianas (distancias de línea recta); no incorpora tráfico, carreteras reales ni tiempos de servicio.
