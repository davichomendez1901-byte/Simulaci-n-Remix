# Agente Viajero (TSP) — AnyLogic + Python

**Entrega de Simulación II:** modelo matemático, contraste estadístico y animación 3D.  
**Versión objetivo:** AnyLogic Personal Learning Edition 8.9.x (probable compatibilidad con 8.9.10).

## ¿Por dónde empiezo?

1. **Descomprime el ZIP completamente.** No abras el modelo dentro del ZIP.
2. Abre **AnyLogic de escritorio** y ve a `File > Open > Model` (o `File > Open`, según tu versión). Selecciona:
   `modelo/AgenteViajero_TSP_3D.alp`.
3. En `Projects`, busca `AgenteViajero_TSP_3D > Simulation` y ejecuta **Run**. En la pantalla deberían aparecer un mapa plano a la izquierda, indicadores de distancias, y la ventana **3D** a la derecha inferior.
4. En el recorrido, el prisma rojo representa el vehículo, las columnas azul/naranja las ciudades y las franjas verdes la ruta. Gira la cámara en la ventana 3D usando el mouse para demostrar que se trata de una escena tridimensional. Ajusta el zoom si fuera necesario.
5. En paralelo, abre una terminal dentro de esta misma carpeta y ejecuta:
   `python scripts/resolver_tsp.py`
   Este comando usa únicamente la biblioteca estándar de Python (NO hay que instalar PyMC).
6. Compara el resultado de Python con el panel `RESULTADOS Y VALIDACION` en AnyLogic y la consola del experimento.
7. La duración de un recorrido es aproximadamente **15.689 minutos** y la simulación termina en **20 minutos** del modelo; puedes aumentar la velocidad de animación del experimento para demostrarlo más rápido.

## Resultados de referencia que debes obtener

| Métrica | Resultado matemático |
|---|---:|
| Ciudades | 5 |
| Recorridos que comienzan y terminan en A | 4! = 24 |
| Ruta de mínima distancia | A → B → C → D → E → A (o recorrido inverso) |
| Distancia mínima | 31.377990 km |
| Media teórica de distancia de una ruta aleatoria | 36.171336 km |
| Desviación estándar poblacional de las 24 rutas | 2.634092 km |
| Velocidad asignada | 2 km/min |
| Duración de la ruta óptima | 15.688995 min |
| Réplicas Monte Carlo en AnyLogic | 2,000 |

Al ejecutar Python con la semilla indicada se obtiene, como referencia:
**media Monte Carlo 36.186375 km**, **desviación 2.587025 km** y **error relativo 0.0416%**.

**Nota sobre las diferencias:** Python y AnyLogic utilizan generadores de números aleatorios diferentes; no se exige que sus 2,000 muestras individuales coincidan. Se busca que ambas medias Monte Carlo se aproximen al valor teórico **36.171336 km** y que la distancia de la ruta óptima sea idéntica hasta redondeo.

## ¿En qué consiste la escena tridimensional?

En `Main > Presentation` se incluyeron una **Camera3D** y un objeto **3D Window** (`window3d`). Las ciudades son cilindros (óvalos con altura Z), las calles son prismas rectangulares y el vehículo es un bloque rojo 3D que cambia de posición con `vehiculo.setPos(x,y,z)` cada 0.1 minutos.

**Importante:** este vehículo es un prisma simple, no un automóvil de catálogo; basta para visualizar desplazamiento espacial tridimensional. Si tu profesor exige específicamente un auto realista, puedes sustituir `vehiculo` por un objeto de la paleta *3D Objects* conservando la lógica del evento `avanzarVehiculo`.

## Contenido del ZIP

- `modelo/AgenteViajero_TSP_3D.alp`: proyecto AnyLogic editable, con animación 3D, variables, evento y gráfica.
- `scripts/resolver_tsp.py`: enumeración exacta de 24 recorridos y Monte Carlo de 2,000 réplicas.
- `scripts/graficar_tsp.py`: gráficos PNG; requiere `matplotlib` solo si deseas regenerarlos.
- `datos/ciudades.csv`: coordenadas de las 5 ciudades.
- `datos/rutas_posibles.csv`: 24 recorridos enumerados con sus distancias.
- `datos/ruta_optima.csv`: recorrido mínimo.
- `datos/resultados_exactos.csv`: valores teóricos de referencia.
- `salidas/replicas_monte_carlo.csv`: las 2,000 distancias simuladas en Python.
- `salidas/comparacion.csv`: resumen de resultados matemáticos y Monte Carlo.
- `documentacion/MODELO_MATEMATICO.md`: fórmulas y validación de la rúbrica.
- `documentacion/GUIA_EXPOSICION.md`: guion de exposición y preguntas frecuentes.
- `documentacion/ruta_optima.png` y `histograma_monte_carlo.png`: gráficas de apoyo.

## Si aparece un error en AnyLogic

No se ha podido compilar el archivo directamente en una instalación de AnyLogic desde este entorno. El archivo `.alp` está **generado y su XML validado**, y está basado en una estructura de AnyLogic 8.9 que ya había funcionado en tu equipo, pero **la compilación final sigue pendiente**.

Si te aparece la pestaña `Problems`, guarda una captura del **primer error**. No reemplaces el modelo anterior ni borres código: este proyecto es independiente. En particular, comprueba si tu versión acepta la escena `Camera3D`/`window3d` y las propiedades de los prismas.

Si la vista 3D queda vacía pero el panel 2D funciona, comprueba que el objeto `window3d` existe dentro de `Main > Presentation`, selecciona su cámara (`camera`) y centra la vista sobre el conjunto de las ciudades. Consulta `documentacion/COMPROBACION_3D.md`.

## Sobre el libro de Hamdy A. Taha

Este es un **caso didáctico propio** de cinco ciudades inspirado en el clásico problema del agente viajero; **las coordenadas no se han extraído literalmente de un ejercicio identificado de la novena edición**. Para presentar una referencia bibliográfica exacta del libro, identifica primero el problema o sección y consérvala como marco teórico, distinguiendo la instancia construida en este proyecto.
