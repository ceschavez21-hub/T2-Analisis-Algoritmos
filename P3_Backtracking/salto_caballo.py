# ============================================================
# PRÁCTICA 3b: Salto del Caballo (Knight's Tour) con backtracking
# El caballo debe visitar TODAS las casillas del tablero una sola vez.
# Backtracking: se prueba un salto; si lleva a un callejón sin salida,
# se deshace (retroceso) y se prueba el siguiente.
# Opcional: heurística de Warnsdorff (probar primero la casilla con
# menos salidas), que reduce muchísimo los retrocesos.
# ============================================================
import time
import tkinter as tk
from tkinter import ttk, messagebox

# Los 8 saltos posibles en forma de "L"
SALTOS = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]


def es_valido(tablero, n, f, c):
    return 0 <= f < n and 0 <= c < n and tablero[f][c] == 0


def contar_salidas(tablero, n, f, c):
    return sum(1 for df, dc in SALTOS if es_valido(tablero, n, f + df, c + dc))


def recorrido_caballo(n, fila, col, warnsdorff=True, limite_seg=20):
    """Devuelve (tablero, retrocesos, pasos_intentados) o (None, ...) si no hay solución."""
    tablero = [[0] * n for _ in range(n)]
    tablero[fila][col] = 1
    estad = {"retrocesos": 0, "intentos": 0}
    inicio = time.time()

    def resolver(f, c, paso):
        if paso > n * n:                        # visitó todas las casillas
            return True
        if time.time() - inicio > limite_seg:   # protección ante búsquedas muy largas
            return False
        candidatos = [(f + df, c + dc) for df, dc in SALTOS if es_valido(tablero, n, f + df, c + dc)]
        if warnsdorff:                          # poda: primero las de menos salidas
            candidatos.sort(key=lambda p: contar_salidas(tablero, n, p[0], p[1]))
        for nf, nc in candidatos:
            estad["intentos"] += 1
            tablero[nf][nc] = paso              # 1) elegir
            if resolver(nf, nc, paso + 1):      # 2) explorar
                return True
            tablero[nf][nc] = 0                 # 3) deshacer (retroceso)
            estad["retrocesos"] += 1
        return False

    ok = resolver(fila, col, 2)
    return (tablero if ok else None), estad["retrocesos"], estad["intentos"]


class AppCaballo:
    LADO = 440

    def __init__(self, ventana):
        self.v = ventana
        self.v.title("Práctica 3 - Salto del Caballo (Backtracking)")
        barra = ttk.Frame(ventana)
        barra.pack(pady=6)
        ttk.Label(barra, text="Tamaño n:").pack(side="left")
        self.n_var = tk.IntVar(value=6)
        ttk.Spinbox(barra, from_=5, to=8, textvariable=self.n_var, width=4).pack(side="left", padx=4)
        ttk.Label(barra, text="Fila:").pack(side="left")
        self.f_var = tk.IntVar(value=0)
        ttk.Spinbox(barra, from_=0, to=7, textvariable=self.f_var, width=3).pack(side="left", padx=2)
        ttk.Label(barra, text="Col:").pack(side="left")
        self.c_var = tk.IntVar(value=0)
        ttk.Spinbox(barra, from_=0, to=7, textvariable=self.c_var, width=3).pack(side="left", padx=2)
        self.w_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(barra, text="Heurística Warnsdorff", variable=self.w_var).pack(side="left", padx=6)
        ttk.Button(barra, text="Resolver", command=self.resolver).pack(side="left", padx=4)

        self.canvas = tk.Canvas(ventana, width=self.LADO, height=self.LADO, bg="white")
        self.canvas.pack(padx=10, pady=4)
        self.lbl = ttk.Label(ventana, text="Configure y presione Resolver.", font=("DejaVu Sans", 10))
        self.lbl.pack(pady=4)
        self.tablero = None
        self.dibujar_tablero(int(self.n_var.get()))

    def dibujar_tablero(self, n):
        self.canvas.delete("all")
        t = self.LADO / n
        for f in range(n):
            for c in range(n):
                color = "#f0d9b5" if (f + c) % 2 == 0 else "#b58863"
                self.canvas.create_rectangle(c * t, f * t, (c + 1) * t, (f + 1) * t, fill=color, outline="")

    def resolver(self):
        n, f, c = int(self.n_var.get()), int(self.f_var.get()), int(self.c_var.get())
        if not (0 <= f < n and 0 <= c < n):
            messagebox.showerror("Error", "La casilla inicial está fuera del tablero.")
            return
        self.lbl.config(text="Buscando solución...")
        self.v.update()
        inicio = time.perf_counter()
        tablero, retro, intentos = recorrido_caballo(n, f, c, self.w_var.get())
        seg = time.perf_counter() - inicio
        self.dibujar_tablero(n)
        if tablero is None:
            self.lbl.config(text=f"Sin solución (o tiempo agotado). Retrocesos: {retro}")
            return
        self.n, self.tablero = n, tablero
        # posiciones ordenadas por número de paso para animar el recorrido
        self.orden = sorted(((tablero[i][j], i, j) for i in range(n) for j in range(n)))
        self.k = 0
        self.info = (f"Recorrido completo de {n*n} casillas | Intentos: {intentos} | "
                     f"Retrocesos: {retro} | Tiempo: {seg*1000:.1f} ms")
        self.animar()

    def animar(self):
        if self.k >= len(self.orden):
            self.lbl.config(text=self.info)
            return
        t = self.LADO / self.n
        paso, f, c = self.orden[self.k]
        x, y = c * t + t / 2, f * t + t / 2
        if self.k > 0:
            _, pf, pc = self.orden[self.k - 1]
            self.canvas.create_line(pc * t + t / 2, pf * t + t / 2, x, y, fill="#0d47a1",
                                    width=2, tags="linea")
        color = "#2e7d32" if paso == 1 else ("#c62828" if paso == self.n ** 2 else "#1565c0")
        self.canvas.create_oval(x - t * .3, y - t * .3, x + t * .3, y + t * .3, fill=color,
                                outline="white", tags="nodo")
        self.canvas.create_text(x, y, text=str(paso), fill="white",
                                font=("DejaVu Sans", 11, "bold"), tags="nodo")
        self.canvas.tag_raise("nodo")             # los números quedan encima de las líneas
        self.k += 1
        self.lbl.config(text=f"Paso {self.k} de {self.n ** 2}")
        self.v.after(60, self.animar)


if __name__ == "__main__":
    raiz = tk.Tk()
    AppCaballo(raiz)
    raiz.mainloop()
