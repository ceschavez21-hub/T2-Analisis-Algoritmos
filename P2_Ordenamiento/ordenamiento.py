# ============================================================
# PRÁCTICA 2: Implementación de algoritmos de ordenamiento
# Burbuja, Inserción, Selección, Quicksort y Mergesort
# Interfaz gráfica (Tkinter) con menú para elegir el método.
# Todos los métodos trabajan sobre el MISMO conjunto de datos.
# Cada función devuelve (lista_ordenada, comparaciones, movimientos).
# ============================================================
import random
import time
import tkinter as tk
from tkinter import ttk, messagebox


# ---------------- ALGORITMOS ----------------
def burbuja(datos):
    """Compara pares vecinos y los intercambia si están desordenados.
    Si en una pasada no hay intercambios, la lista ya está ordenada."""
    a = datos[:]                       # copia: no se altera el original
    comp = mov = 0
    n = len(a)
    for i in range(n - 1):
        hubo_cambio = False
        for j in range(n - 1 - i):     # los últimos i ya están en su lugar
            comp += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                mov += 1
                hubo_cambio = True
        if not hubo_cambio:
            break
    return a, comp, mov


def insercion(datos):
    """Toma cada elemento y lo inserta en su lugar dentro de la parte ya ordenada."""
    a = datos[:]
    comp = mov = 0
    for i in range(1, len(a)):
        clave = a[i]
        j = i - 1
        while j >= 0:
            comp += 1
            if a[j] > clave:
                a[j + 1] = a[j]        # desplaza a la derecha
                mov += 1
                j -= 1
            else:
                break
        a[j + 1] = clave
    return a, comp, mov


def seleccion(datos):
    """Busca el mínimo del tramo no ordenado y lo coloca al inicio."""
    a = datos[:]
    comp = mov = 0
    n = len(a)
    for i in range(n - 1):
        pos_min = i
        for j in range(i + 1, n):
            comp += 1
            if a[j] < a[pos_min]:
                pos_min = j
        if pos_min != i:
            a[i], a[pos_min] = a[pos_min], a[i]
            mov += 1
    return a, comp, mov


def quicksort(datos):
    """Divide y vencerás: elige un pivote, deja los menores a la izquierda
    y los mayores a la derecha (partición de Lomuto) y repite en cada lado."""
    a = datos[:]
    cont = {"comp": 0, "mov": 0}

    def particion(ini, fin):
        medio = (ini + fin) // 2           # pivote central: evita el peor caso
        a[medio], a[fin] = a[fin], a[medio]  # con listas ya ordenadas
        pivote = a[fin]
        i = ini - 1
        for j in range(ini, fin):
            cont["comp"] += 1
            if a[j] <= pivote:
                i += 1
                a[i], a[j] = a[j], a[i]
                cont["mov"] += 1
        a[i + 1], a[fin] = a[fin], a[i + 1]
        cont["mov"] += 1
        return i + 1

    def ordenar(ini, fin):
        if ini < fin:
            p = particion(ini, fin)
            ordenar(ini, p - 1)
            ordenar(p + 1, fin)

    ordenar(0, len(a) - 1)
    return a, cont["comp"], cont["mov"]


def mergesort(datos):
    """Divide y vencerás: parte la lista en mitades, ordena cada mitad
    y las mezcla (merge) en una lista ordenada."""
    cont = {"comp": 0, "mov": 0}

    def ordenar(a):
        if len(a) <= 1:
            return a
        medio = len(a) // 2
        izq = ordenar(a[:medio])
        der = ordenar(a[medio:])
        res = []
        i = j = 0
        while i < len(izq) and j < len(der):   # mezcla de dos listas ordenadas
            cont["comp"] += 1
            if izq[i] <= der[j]:
                res.append(izq[i]); i += 1
            else:
                res.append(der[j]); j += 1
            cont["mov"] += 1
        res.extend(izq[i:]); res.extend(der[j:])
        cont["mov"] += (len(izq) - i) + (len(der) - j)
        return res

    return ordenar(datos[:]), cont["comp"], cont["mov"]


METODOS = {
    "Burbuja (Bubble Sort)": (burbuja, "O(n)", "O(n²)", "O(n²)", "O(1)"),
    "Inserción (Insertion Sort)": (insercion, "O(n)", "O(n²)", "O(n²)", "O(1)"),
    "Selección (Selection Sort)": (seleccion, "O(n²)", "O(n²)", "O(n²)", "O(1)"),
    "Quicksort": (quicksort, "O(n log n)", "O(n log n)", "O(n²)", "O(log n)"),
    "Mergesort": (mergesort, "O(n log n)", "O(n log n)", "O(n log n)", "O(n)"),
}


def generar_datos(n, semilla=2026):
    """Mismo conjunto para todos los métodos (semilla fija = reproducible)."""
    random.seed(semilla)
    return [random.randint(1, 999) for _ in range(n)]


def medir(funcion, datos):
    inicio = time.perf_counter()
    ordenada, comp, mov = funcion(datos)
    ms = (time.perf_counter() - inicio) * 1000
    return ordenada, comp, mov, ms


# ---------------- INTERFAZ GRÁFICA ----------------
class AppOrdenamiento:
    def __init__(self, ventana):
        self.v = ventana
        self.v.title("Práctica 2 - Algoritmos de Ordenamiento")
        self.v.geometry("900x620")
        self.datos = generar_datos(15)

        # Panel de datos
        marco_d = ttk.LabelFrame(ventana, text="Conjunto de datos (común para todos)")
        marco_d.pack(fill="x", padx=10, pady=6)
        ttk.Label(marco_d, text="Cantidad n:").pack(side="left", padx=5)
        self.n_var = tk.IntVar(value=15)
        ttk.Spinbox(marco_d, from_=5, to=5000, textvariable=self.n_var, width=7).pack(side="left")
        ttk.Button(marco_d, text="Generar datos", command=self.nuevos_datos).pack(side="left", padx=5)
        self.lbl_datos = ttk.Label(marco_d, text="", wraplength=600)
        self.lbl_datos.pack(side="left", padx=5)

        # Menú de opciones: selección del método
        marco_m = ttk.LabelFrame(ventana, text="Seleccione el método de ordenación")
        marco_m.pack(fill="x", padx=10, pady=6)
        self.metodo = tk.StringVar(value=list(METODOS)[0])
        for nombre in METODOS:
            ttk.Radiobutton(marco_m, text=nombre, value=nombre,
                            variable=self.metodo).pack(side="left", padx=6)
        botones = ttk.Frame(ventana)
        botones.pack(pady=4)
        ttk.Button(botones, text="Ordenar", command=self.ordenar).pack(side="left", padx=6)
        ttk.Button(botones, text="Comparar los 5 métodos", command=self.comparar).pack(side="left", padx=6)

        # Resultado del método elegido
        self.txt = tk.Text(ventana, height=8, font=("DejaVu Sans Mono", 10))
        self.txt.pack(fill="x", padx=10, pady=4)

        # Tabla comparativa
        cols = ("met", "comp", "mov", "ms", "mejor", "prom", "peor", "esp")
        titulos = ["Método", "Comparaciones", "Movimientos", "Tiempo (ms)",
                   "Mejor", "Promedio", "Peor", "Espacio"]
        self.tabla = ttk.Treeview(ventana, columns=cols, show="headings", height=6)
        for c, t, w in zip(cols, titulos, [190, 105, 95, 90, 85, 85, 85, 75]):
            self.tabla.heading(c, text=t)
            self.tabla.column(c, width=w, anchor="center")
        self.tabla.pack(fill="x", padx=10, pady=4)
        self.mostrar_datos()

    def mostrar_datos(self):
        vista = self.datos if len(self.datos) <= 30 else self.datos[:30] + ["..."]
        self.lbl_datos.config(text=str(vista))

    def nuevos_datos(self):
        try:
            n = int(self.n_var.get())
            if n < 2:
                raise ValueError
        except (ValueError, tk.TclError):
            messagebox.showerror("Error", "Ingrese un n válido (>= 2).")
            return
        self.datos = generar_datos(n)
        self.mostrar_datos()
        self.txt.delete("1.0", "end")

    def ordenar(self):
        nombre = self.metodo.get()
        funcion = METODOS[nombre][0]
        ordenada, comp, mov, ms = medir(funcion, self.datos)
        vista = ordenada if len(ordenada) <= 30 else ordenada[:30] + ["..."]
        self.txt.delete("1.0", "end")
        self.txt.insert("end", f"Método: {nombre}\n")
        self.txt.insert("end", f"Original: {self.datos if len(self.datos) <= 30 else '...'}\n")
        self.txt.insert("end", f"Ordenada: {vista}\n")
        self.txt.insert("end", f"Comparaciones: {comp}   Movimientos: {mov}   Tiempo: {ms:.3f} ms\n")
        self.txt.insert("end", f"Correcto: {ordenada == sorted(self.datos)}\n")

    def comparar(self):
        self.tabla.delete(*self.tabla.get_children())
        for nombre, (funcion, mejor, prom, peor, esp) in METODOS.items():
            ordenada, comp, mov, ms = medir(funcion, self.datos)
            self.tabla.insert("", "end", values=(nombre, comp, mov, f"{ms:.3f}",
                                                 mejor, prom, peor, esp))


def menu_consola():
    """Alternativa sin interfaz gráfica: menú en consola."""
    datos = generar_datos(15)
    nombres = list(METODOS)
    while True:
        print("\nDatos:", datos)
        for i, nom in enumerate(nombres, 1):
            print(f"{i}. {nom}")
        print("6. Comparar todos   0. Salir")
        op = input("Opción: ").strip()
        if op == "0":
            break
        if op == "6":
            for nom in nombres:
                _, c, m, ms = medir(METODOS[nom][0], datos)
                print(f"{nom:<28} comp={c:<6} mov={m:<6} {ms:.3f} ms")
        elif op in "12345" and op:
            nom = nombres[int(op) - 1]
            ordenada, c, m, ms = medir(METODOS[nom][0], datos)
            print(nom, "->", ordenada, f"| comp={c} mov={m}")


if __name__ == "__main__":
    import sys
    if "--consola" in sys.argv:
        menu_consola()
    else:
        raiz = tk.Tk()
        AppOrdenamiento(raiz)
        raiz.mainloop()
