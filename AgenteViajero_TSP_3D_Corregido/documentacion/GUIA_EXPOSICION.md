# Guion breve para la exposición de AnyLogic Final (3–4 minutos)

## Inicio — contexto (30 s)

«Elegimos el problema del agente viajero, un problema clásico de optimización combinatoria. Tenemos cinco ciudades, un vehículo y queremos visitar cada ciudad una sola vez y volver al origen recorriendo la menor distancia posible».

## Modelo matemático (45 s)

«Ubicamos las ciudades mediante coordenadas conocidas y calculamos cada distancia con la fórmula euclidiana. Fijando la ciudad A como origen, hay 4 factorial, es decir, 24 rutas posibles. En Python enumeramos las 24 y encontramos una solución mínima de 31.378 kilómetros: A, B, C, D, E, A».

Mostrar `datos/rutas_posibles.csv` y `documentacion/ruta_optima.png`.

## Simulación estocástica y coincidencia estadística (60 s)

«Después hacemos un experimento Monte Carlo: seleccionamos rutas aleatorias y calculamos su distancia. La media teórica de las 24 rutas es 36.171 km y su desviación estándar es 2.634 km. Con 2,000 réplicas en Python obtuvimos una media cercana a 36.186 km, con un error relativo de aproximadamente 0.042%. AnyLogic realiza su propio experimento aleatorio, por lo que debe entregar una media cercana a 36.171 km, aunque no idéntica muestra por muestra».

Mostrar los números del panel `RESULTADOS Y VALIDACION` de AnyLogic.

## Animación 3D (45 s)

«En AnyLogic representamos las ciudades como columnas tridimensionales y el vehículo como un prisma rojo. Su recorrido es la ruta óptima calculada. La animación avanza según la distancia y la velocidad asignadas. En la ventana 3D podemos girar la cámara para comprobar que la escena tiene profundidad».

Mostrar la ventana `3D Window` y girar la cámara. La distancia recorrida final debe igualar a la óptima.

## Cierre (30 s)

«Así cumplimos los tres criterios: modelo matemático, contraste estadístico entre teoría y resultados de simulación, y animación tridimensional. Nuestra limitación es que usamos distancias euclidianas y una instancia didáctica de cinco ciudades. Una extensión futura sería añadir tráfico o rutas de carretera».

## Preguntas que puede hacer el profesor

**¿Por qué hay 24 rutas?** Porque fijamos A como origen y permutamos las otras 4 ciudades: `4!`.

**¿Por qué no todas las rutas Monte Carlo tienen 31.378 km?** Porque Monte Carlo toma rutas aleatorias, no siempre la solución óptima.

**¿Qué significa la media 36.171 km?** Es la distancia esperada si elegimos uniformemente una de las 24 rutas.

**¿Por qué las medias de Python y AnyLogic no son idénticas?** Son experimentos aleatorios diferentes; deben aproximarse al mismo valor teórico.

**¿Qué está animado en 3D?** Un prisma que representa el vehículo recorre aristas entre cilindros que representan las ciudades; la cámara permite rotación de perspectiva.

**¿Taha da exactamente estas coordenadas?** No. El problema es una instancia didáctica construida para aplicar el planteamiento clásico del TSP, no un ejemplo textual del libro.
