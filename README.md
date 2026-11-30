# Evaluación T2 – Análisis de Algoritmos y Estrategias de Programación

Universidad Privada del Norte (UPN) · Ingeniería de Sistemas Computacionales · 2026

**Integrantes:** César Luis Chávez Paucar, Andy Yunior Castillo Giraldo, Jaen Cirilo Capristano, Víctor Andrés Gonzales Muller y José Luis Reyes Cóndor.

## Contenido

| Carpeta | Práctica | Archivos |
|---|---|---|
| `P1_Complejidad` | Complejidad algorítmica: 10 casos con bucles y condicionales | `casos_complejidad.py` |
| `P2_Ordenamiento` | Burbuja, Inserción, Selección, Quicksort y Mergesort con menú gráfico | `ordenamiento.py` |
| `P3_Backtracking` | Torres de Hanói y Salto del Caballo con interfaz gráfica | `torres_hanoi.py`, `salto_caballo.py` |
| `P4_Programacion_Dinamica` | Mochila 0/1 y algoritmo de Floyd-Warshall | `mochila.py`, `floyd.py` |
| `P5_Probabilistas` | Detector probabilista de fraudes bancarios (Naive Bayes) | `detector_fraude.py`, `historial_fraude.csv` |

## Requisitos

- Python 3.10 o superior (Tkinter ya viene incluido con Python en Windows).
- Solo la Práctica 5 necesita matplotlib:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar

```bash
cd P1_Complejidad && python casos_complejidad.py
cd P2_Ordenamiento && python ordenamiento.py          # interfaz gráfica
cd P2_Ordenamiento && python ordenamiento.py --consola  # menú en consola
cd P3_Backtracking && python torres_hanoi.py
cd P3_Backtracking && python salto_caballo.py
cd P4_Programacion_Dinamica && python mochila.py
cd P4_Programacion_Dinamica && python floyd.py
cd P5_Probabilistas && python detector_fraude.py
```
