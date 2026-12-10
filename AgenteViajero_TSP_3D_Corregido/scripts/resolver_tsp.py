"""Agente viajero: enumeracion exacta + simulacion Monte Carlo.
Solo usa la biblioteca estandar de Python. Ejecutar:
    python scripts/resolver_tsp.py
"""
from pathlib import Path
from itertools import permutations
from math import dist
from random import Random
from statistics import mean, pstdev
import csv

BASE = Path(__file__).resolve().parents[1]
DATOS = BASE / 'datos'
SALIDAS = BASE / 'salidas'
SALIDAS.mkdir(exist_ok=True)

with (DATOS/'ciudades.csv').open(encoding='utf-8',newline='') as f:
    rows = list(csv.DictReader(f))
coords = [(float(r['x_km']),float(r['y_km'])) for r in rows]
letras='ABCDE'


def longitud(ruta):
    return sum(dist(coords[i],coords[j]) for i,j in zip(ruta,ruta[1:]))


def enumerate_routes():
    rutas = [(longitud((0,)+p+(0,)),(0,)+p+(0,)) for p in permutations(range(1,len(coords)))]
    return sorted(rutas,key=lambda item:(round(item[0],10),item[1]))

rutas=enumerate_routes()
minimo,mejor=rutas[0]
valores=[r[0] for r in rutas]
media_teorica=mean(valores)
sd_teorica=pstdev(valores)

# Probabilidad teorica: seleccionar uniformemente una de las 24 rutas.
# Una simulacion MC por replicas independientes genera una distribucion
# cuya media converge a la media de esas 24 distancias.
R=2000
rng=Random(20261209)
muestras=[]
for _ in range(R):
    visita = list(range(1,len(coords)))
    rng.shuffle(visita)
    muestras.append(longitud((0,)+tuple(visita)+(0,)))
media_mc=mean(muestras)
sd_mc=pstdev(muestras)
error_mc=100*abs(media_mc-media_teorica)/media_teorica

with (SALIDAS/'replicas_monte_carlo.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['replica','distancia_km'])
    w.writerows((i+1,f'{v:.12f}') for i,v in enumerate(muestras))
with (SALIDAS/'comparacion.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['metrica','valor'])
    w.writerows([
      ('rutas_enumeradas',len(rutas)),('ruta_optima','-'.join(letras[i] for i in mejor)),
      ('distancia_optima_km',f'{minimo:.12f}'),
      ('media_teorica_km',f'{media_teorica:.12f}'),
      ('desviacion_teorica_km',f'{sd_teorica:.12f}'),
      ('media_mc_km',f'{media_mc:.12f}'),
      ('desviacion_mc_km',f'{sd_mc:.12f}'),
      ('error_relativo_media_mc_pct',f'{error_mc:.8f}'),
      ('simulaciones_mc',R)
    ])

print('AGENTE VIAJERO | 5 ciudades')
print(f'Rutas posibles: {len(rutas)} (4!)')
print('Ruta optima:', ' → '.join(letras[i] for i in mejor))
print(f'Distancia optima: {minimo:.6f} km')
print(f'Duracion optima a 2 km/min: {minimo/2:.4f} min')
print(f'Media teorica (24 rutas): {media_teorica:.6f} km')
print(f'Desviacion teorica: {sd_teorica:.6f} km')
print(f'Media Monte Carlo ({R} replicas): {media_mc:.6f} km')
print(f'Desviacion Monte Carlo: {sd_mc:.6f} km')
print(f'Error relativo de la media MC: {error_mc:.4f}%')
print('CSV generados en salidas/')
assert len(rutas)==24
assert abs(minimo-31.377990017664235)<1e-8
assert error_mc < 2.0, 'Resultado inusual: revisar semilla y muestreo'
