# Ajustes a la visualización 3D y rutas del TSP

El programa ya terminaba su recorrido y coincidía con la distancia mínima 31.3780 km. La ventana 3D aparecía gris.

Este archivo corrige tres detalles de construcción del ALP:
- Elimina etiquetas `<ZHeight>` duplicadas en las figuras, manteniendo la altura configurada originalmente (ciudades 15, vehículo 14).
- Convierte a grados los ángulos geométricos de los cinco segmentos de ruta para que enlacen los nodos A-B-C-D-E-A en el dibujo.
- Centra la cámara sobre el mapa con una inclinación pronunciada y amplía la distancia de recorte.

**Comprobación obligatoria:** XML verificado; no tenemos ejecutable AnyLogic en este entorno. La orientación final de cámara y la renderización de OpenGL **deben probarse en AnyLogic 8.9.10**, pues el síntoma también puede depender del controlador gráfico.

**Para probar:** Abre `modelo/AgenteViajero_TSP_3D.alp`, ejecuta `Simulation` y verifica si las ciudades aparecen como columnas y el vehículo rojo como prisma. Si no aparecen: en `Main > Presentation` selecciona la cámara `camera` y utiliza la `3D Preview` para orientar la vista hacia el plano de las ciudades; luego usa `Update camera position` para conservar esa posición. Comprueba que `window3d` tenga Camera=`camera`, Ignore desactivado y navegación Full o Limited to Z above 0. Mientras tanto, confirma que OpenGL 3D esté disponible en la computadora.

Para la entrega: **no presentes la ventana gris como animación 3D terminada**. Los resultados matemáticos y de Monte Carlo sí están listos.
