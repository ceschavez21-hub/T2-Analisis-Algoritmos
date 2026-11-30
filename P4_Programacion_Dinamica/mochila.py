# ============================================================
# PRÁCTICA 4a: Problema de la Mochila 0/1 - Programación Dinámica
# dp[i][w] = mayor valor usando los primeros i objetos con capacidad w
#   si peso_i > w : dp[i][w] = dp[i-1][w]
#   si no         : dp[i][w] = max(dp[i-1][w], valor_i + dp[i-1][w - peso_i])
# Complejidad: tiempo O(n·W), espacio O(n·W)
# ============================================================


def mochila(pesos, valores, capacidad):
    n = len(pesos)
    # tabla de (n+1) x (W+1) llena de ceros (fila 0 = sin objetos)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacidad + 1):
            dp[i][w] = dp[i - 1][w]                       # no tomar el objeto i
            if pesos[i - 1] <= w:                          # sí cabe: ¿conviene tomarlo?
                con_objeto = valores[i - 1] + dp[i - 1][w - pesos[i - 1]]
                dp[i][w] = max(dp[i][w], con_objeto)
    # reconstrucción: recorrer la tabla de abajo hacia arriba
    elegidos, w = [], capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:                       # el valor cambió -> se tomó i
            elegidos.append(i - 1)
            w -= pesos[i - 1]
    elegidos.reverse()
    return dp, elegidos


def imprimir_tabla(dp, nombres):
    W = len(dp[0]) - 1
    print("Objeto\\w " + "".join(f"{w:>5}" for w in range(W + 1)))
    for i, fila in enumerate(dp):
        etiqueta = "(ninguno)" if i == 0 else nombres[i - 1]
        print(f"{etiqueta:<9}" + "".join(f"{v:>5}" for v in fila))


def caso(titulo, nombres, pesos, valores, capacidad):
    print("=" * 70)
    print(titulo)
    print("=" * 70)
    for nom, p, v in zip(nombres, pesos, valores):
        print(f"  {nom:<10} peso={p:<3} valor=S/ {v}")
    print(f"  Capacidad de la mochila: {capacidad}\n")
    dp, elegidos = mochila(pesos, valores, capacidad)
    imprimir_tabla(dp, nombres)
    print("\nObjetos elegidos:", ", ".join(nombres[i] for i in elegidos))
    print("Peso total:", sum(pesos[i] for i in elegidos), "| Valor máximo: S/", dp[-1][-1], "\n")
    return dp, elegidos


if __name__ == "__main__":
    # Caso 1: técnico que carga equipos en su mochila (capacidad 10 kg)
    caso("CASO 1: Equipos para una visita técnica",
         ["Laptop", "Router", "Switch", "Cables", "Tester"],
         [4, 3, 5, 2, 1],
         [400, 250, 450, 120, 90],
         10)
    # Caso 2: el método voraz por valor/peso NO da el óptimo, la PD sí
    caso("CASO 2: Contraejemplo del enfoque voraz",
         ["A", "B", "C"],
         [1, 2, 3],
         [6, 10, 12],
         5)
