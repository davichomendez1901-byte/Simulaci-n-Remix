# Comprobación y solución rápida de problemas 3D en AnyLogic

1. Abre `modelo/AgenteViajero_TSP_3D.alp` con AnyLogic 8.9.x de escritorio.
2. Dentro de `Main > Presentation` ubica los objetos **camera** (tipo Camera3D) y **window3d** (tipo 3D Window).
3. Verifica que `window3d` tenga `Camera = camera`.
4. Los óvalos de las ciudades son cilindros gracias a `ZHeight = 15` y `DrawMode = SHAPE_DRAW_2D3D`.
5. El vehículo `vehiculo` es un **Rectangle** extruido en 3D con altura Z=14. No es un archivo 3D externo.
6. Inicia `Simulation`. En el dashboard, gira la vista de la ventana 3D con el ratón para que se vea el relieve.
7. Si la ventana 3D está negra o no apunta a las ciudades, entra en las propiedades de `camera`, aumenta `Z` o cambia la orientación con la vista 3D y guarda los cambios.
8. Si quieres cambiar el prisma rojo por un camión realista: paleta **3D Objects** → objeto de camión → asigna nombre `vehiculoReal` y sustituye `vehiculo.setPos(...)` por `vehiculoReal.setPos(...)` dentro de `Main > Events > avanzarVehiculo`. Se deben verificar dimensiones/orientación del recurso agregado.
9. Si el proyecto no compila, examina la pestaña `Problems` y corrige primero el error de la línea superior. No confundas las curvas de demostración en el editor con los valores de una simulación en ejecución.

La animación es tridimensional aun cuando las coordenadas de las cinco ciudades se encuentran en un plano Z=0: cada óvalo se extruye como cilindro y el vehículo como prisma, y se visualizan desde una cámara 3D.
