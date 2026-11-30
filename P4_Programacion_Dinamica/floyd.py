# ============================================================
# PRÁCTICA 4b: Algoritmo de Floyd-Warshall - Programación Dinámica
# Calcula la distancia mínima entre TODOS los pares de nodos.
# D_k[i][j] = min(D_{k-1}[i][j], D_{k-1}[i][k] + D_{k-1}[k][j])
# Complejidad: tiempo O(V^3), espacio O(V^2)
# ============================================================
INF = float("inf")


def floyd(matriz):
    n = len(matriz)
    dist = [fila[:] for fila in matriz]                 # copia de la matriz de pesos
    # sig[i][j] = siguiente nodo en el camino de i a j (para reconstruir rutas)
    sig = [[j if matriz[i][j] != INF else None for j in range(n)] for i in range(n)]
    pasos = [[fila[:] for fila in dist]]                # D0 (guardamos cada etapa)
    for k in range(n):                                  # nodo intermedio permitido
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    sig[i][j] = sig[i][k]
        pasos.append([fila[:] for fila in dist])        # D1, D2, ..., Dn
    return dist, sig, pasos


def camino(sig, nombres, i, j):
    if sig[i][j] is None:
        return "sin camino"
    ruta = [i]
    while i != j:
        i = sig[i][j]
        ruta.append(i)
    return " -> ".join(nombres[r] for r in ruta)


def imprimir(m, nombres, titulo):
    print(titulo)
    print("      " + "".join(f"{n:>6}" for n in nombres))
    for nom, fila in zip(nombres, m):
        print(f"{nom:>6}" + "".join(f"{('∞' if v == INF else v):>6}" for v in fila))
    print()


def caso(titulo, nombres, matriz, mostrar_etapas=True):
    print("=" * 60)
    print(titulo)
    print("=" * 60)
    dist, sig, pasos = floyd(matriz)
    imprimir(pasos[0], nombres, "D0 (matriz inicial de pesos):")
    if mostrar_etapas:
        for k in range(1, len(pasos)):
            imprimir(pasos[k], nombres, f"D{k} (pasando por {nombres[k-1]}):")
    else:
        imprimir(dist, nombres, "Matriz final de distancias mínimas:")
    print("Rutas más cortas desde", nombres[0])
    for j in range(1, len(nombres)):
        print(f"  {nombres[0]} a {nombres[j]}: {dist[0][j]:>3}  ({camino(sig, nombres, 0, j)})")
    print()
    return dist, sig, pasos


if __name__ == "__main__":
    # Caso 1: 4 sedes conectadas (tiempo de traslado en minutos, grafo dirigido)
    sedes = ["A", "B", "C", "D"]
    m1 = [[0,   5,   INF, 10],
          [INF, 0,   3,   INF],
          [INF, INF, 0,   1],
          [INF, INF, INF, 0]]
    caso("CASO 1: Tiempos entre 4 sedes", sedes, m1)

    # Caso 2: red de 5 nodos con un ciclo (solo matriz final)
    nodos = ["1", "2", "3", "4", "5"]
    m2 = [[0,   3,   8,   INF, -4],
          [INF, 0,   INF, 1,   7],
          [INF, 4,   0,   INF, INF],
          [2,   INF, -5,  0,   INF],
          [INF, INF, INF, 6,   0]]
    caso("CASO 2: Grafo de Cormen et al. (pesos negativos, sin ciclos negativos)", nodos, m2,
         mostrar_etapas=False)
