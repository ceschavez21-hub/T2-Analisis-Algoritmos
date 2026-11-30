# ============================================================
# PRÁCTICA 1: Complejidad algorítmica, bucles y condicionales
# Curso: Análisis de Algoritmos y Estrategias de Programación
# 10 casos. Cada función devuelve (resultado, operaciones), donde
# "operaciones" cuenta cuántas veces se ejecuta la operación básica.
# Así se comprueba en la práctica la función de costo T(n).
# ============================================================


# ---------- Caso 1: operaciones aritméticas secuenciales -> O(1) ----------
def caso1_aritmetica(a, b):
    ops = 4                                   # suma, resta, producto, división
    res = {"suma": a + b, "resta": a - b, "producto": a * b}
    if b != 0:                                # condicional: 1 comparación
        res["division"] = a / b
    else:
        res["division"] = "No se puede dividir entre cero"
    return res, ops


# ---------- Caso 2: mayor de tres números -> O(1) ----------
def caso2_mayor_de_tres(a, b, c):
    ops = 0
    ops += 1
    if a >= b and a >= c:
        mayor = a
    else:
        ops += 1
        if b >= c:
            mayor = b
        else:
            mayor = c
    return mayor, ops                         # como máximo 2 decisiones


# ---------- Caso 3: bucle simple 1..n -> O(n) ----------
def caso3_bucle_simple(n):
    ops = 0
    valores = []
    for i in range(1, n + 1):                 # se repite n veces
        valores.append(i)
        ops += 1
    return valores, ops


# ---------- Caso 4: bucles anidados n x n -> O(n^2) ----------
def caso4_bucles_anidados(n):
    ops = 0
    pares = []
    for i in range(1, n + 1):                 # n veces
        for j in range(1, n + 1):             # n veces por cada i
            pares.append((i, j))
            ops += 1
    return pares, ops


# ---------- Caso 5: bucle que duplica la variable -> O(log n) ----------
def caso5_bucle_logaritmico(n):
    ops = 0
    valores = []
    i = 1
    while i <= n:                             # i = 1, 2, 4, 8, ... <= n
        valores.append(i)
        i = i * 2
        ops += 1
    return valores, ops


# ---------- Caso 6: búsqueda lineal -> mejor O(1), peor O(n) ----------
def caso6_busqueda_lineal(lista, buscado):
    ops = 0
    for i in range(len(lista)):
        ops += 1                              # una comparación por elemento
        if lista[i] == buscado:
            return i, ops                     # se detiene al encontrarlo
    return -1, ops


# ---------- Caso 7: suma y conteo de pares (dos recorridos) -> O(n) ----------
def caso7_suma_y_pares(lista):
    ops = 0
    suma = 0
    for x in lista:                           # 1er recorrido: n
        suma += x
        ops += 1
    pares = 0
    for x in lista:                           # 2do recorrido: n
        if x % 2 == 0:
            pares += 1
        ops += 1
    return (suma, pares), ops                 # T(n) = 2n


# ---------- Caso 8: suma de 1 hasta n -> O(n) ----------
def caso8_suma_1_a_n(n):
    ops = 0
    suma = 0
    for i in range(1, n + 1):
        suma += i
        ops += 1
    return suma, ops


# ---------- Caso 9: bucles anidados triangulares -> O(n^2) ----------
def caso9_triangular(n):
    ops = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):             # el interno depende de i
            ops += 1
    return ops, ops                           # T(n) = n(n+1)/2


# ---------- Caso 10: Fibonacci iterativo -> O(n) ----------
def caso10_fibonacci(n):
    if n == 0:
        return 0, 0
    if n == 1:
        return 1, 0
    anterior, actual = 0, 1
    ops = 0
    for _ in range(2, n + 1):                 # n - 1 iteraciones
        anterior, actual = actual, anterior + actual
        ops += 1
    return actual, ops


# ---------- Tabla empírica: cómo crece T(n) ----------
def tabla_crecimiento():
    print(f"\n{'n':>6} | {'C3 O(n)':>8} | {'C4 O(n^2)':>10} | {'C5 O(log n)':>11} | "
          f"{'C9 n(n+1)/2':>11} | {'C10 O(n)':>8}")
    print("-" * 70)
    for n in [10, 20, 40, 80, 160]:
        print(f"{n:>6} | {caso3_bucle_simple(n)[1]:>8} | {caso4_bucles_anidados(n)[1]:>10} | "
              f"{caso5_bucle_logaritmico(n)[1]:>11} | {caso9_triangular(n)[1]:>11} | "
              f"{caso10_fibonacci(n)[1]:>8}")
    print("Al duplicar n: O(n) se duplica, O(n^2) se cuadruplica y O(log n) suma 1.")


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def menu():
    lista = [10, 25, 30, 45, 50, 7, 12, 3]
    while True:
        print("\n===== PRÁCTICA 1: CASOS DE COMPLEJIDAD =====")
        print(" 1. Aritmética secuencial      O(1)")
        print(" 2. Mayor de tres números      O(1)")
        print(" 3. Bucle simple               O(n)")
        print(" 4. Bucles anidados            O(n^2)")
        print(" 5. Bucle logarítmico          O(log n)")
        print(" 6. Búsqueda lineal            O(n)")
        print(" 7. Suma y conteo de pares     O(n)")
        print(" 8. Suma de 1 hasta n          O(n)")
        print(" 9. Bucles triangulares        O(n^2)")
        print("10. Fibonacci iterativo        O(n)")
        print("11. Tabla de crecimiento empírico")
        print(" 0. Salir")
        op = leer_entero("Opción: ")
        if op == 0:
            break
        elif op == 1:
            print(caso1_aritmetica(leer_entero("a: "), leer_entero("b: ")))
        elif op == 2:
            print(caso2_mayor_de_tres(leer_entero("a: "), leer_entero("b: "), leer_entero("c: ")))
        elif op in (3, 4, 5, 8, 9, 10):
            n = leer_entero("n: ")
            f = {3: caso3_bucle_simple, 4: caso4_bucles_anidados, 5: caso5_bucle_logaritmico,
                 8: caso8_suma_1_a_n, 9: caso9_triangular, 10: caso10_fibonacci}[op]
            res, ops = f(n)
            print("Resultado:", res if len(str(res)) < 200 else str(res)[:200] + "...")
            print("Operaciones básicas T(n) =", ops)
        elif op == 6:
            print("Lista:", lista)
            print("(posición, comparaciones):", caso6_busqueda_lineal(lista, leer_entero("Buscar: ")))
        elif op == 7:
            print("Lista:", lista)
            print("((suma, pares), operaciones):", caso7_suma_y_pares(lista))
        elif op == 11:
            tabla_crecimiento()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()
