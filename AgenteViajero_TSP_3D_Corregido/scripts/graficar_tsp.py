"""Graficas opcionales de rutas y muestreo"""
from pathlib import Path
import csv
import math
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
with (ROOT/'datos'/'ciudades.csv').open(encoding='utf-8',newline='') as f:
    d=list(csv.DictReader(f))
pts=[(float(x['x_km']),float(x['y_km'])) for x in d]
order=[0,1,2,3,4,0]
plt.figure(figsize=(7,5))
plt.plot([pts[i][0] for i in order],[pts[i][1] for i in order],'-o',linewidth=2)
for i,(x,y) in enumerate(pts):plt.annotate('ABCDE'[i],(x,y),xytext=(5,5),textcoords='offset points')
plt.grid(True,alpha=.3)
plt.title('TSP: ruta óptima (31.378 km)')
plt.xlabel('X (km)');plt.ylabel('Y (km)');plt.axis('equal')
plt.tight_layout();plt.savefig(ROOT/'documentacion'/'ruta_optima.png',dpi=170)

# Leer las distancias de las simulaciones Monte Carlo
with (ROOT / 'salidas' / 'replicas_monte_carlo.csv').open(
    encoding='utf-8', newline=''
) as f:
    sims = [float(x['distancia_km']) for x in csv.DictReader(f)]

# Distancia de la ruta óptima
distancia_optima = sum(
    math.dist(pts[order[i]], pts[order[i+1]])
    for i in range(len(order)-1)
)

# Media de las simulaciones
media_mc = sum(sims) / len(sims)

# Crear histograma
plt.figure(figsize=(7, 4))
plt.hist(sims, bins=20, edgecolor='white')

# Línea de la media Monte Carlo
plt.axvline(
    media_mc,
    color='blue',
    linestyle='--',
    linewidth=2,
    label=f'Media MC: {media_mc:.3f} km'
)

# Línea de la distancia óptima
plt.axvline(
    distancia_optima,
    color='red',
    linestyle='--',
    linewidth=2,
    label=f'Óptimo: {distancia_optima:.3f} km'
)

plt.xlabel('Distancia de una ruta aleatoria (km)')
plt.ylabel('Frecuencia')
plt.title('Monte Carlo: distribución de distancias')
plt.legend()
plt.tight_layout()

# Guardar gráfica
plt.savefig(
    ROOT / 'documentacion' / 'histograma_monte_carlo.png',
    dpi=170
)

plt.show()
print('Gráficas guardadas en documentación')
