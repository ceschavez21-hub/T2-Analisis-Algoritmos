# ============================================================
# PRÁCTICA 3a: Torres de Hanoi con interfaz gráfica (Tkinter)
# Estrategia recursiva: mover n-1 discos a la torre auxiliar,
# mover el disco mayor al destino y volver a mover los n-1 encima.
# Número mínimo de movimientos: 2^n - 1  ->  complejidad O(2^n).
# ============================================================
import tkinter as tk
from tkinter import ttk

COLORES = ["#e53935", "#fb8c00", "#fdd835", "#43a047", "#1e88e5",
           "#5e35b1", "#8e24aa", "#6d4c41"]


def hanoi(n, origen, destino, auxiliar, movimientos):
    """Genera la lista de movimientos (disco, desde, hacia)."""
    if n == 0:                        # caso base: no hay discos que mover
        return
    hanoi(n - 1, origen, auxiliar, destino, movimientos)
    movimientos.append((n, origen, destino))
    hanoi(n - 1, auxiliar, destino, origen, movimientos)


class AppHanoi:
    ANCHO, ALTO = 720, 330

    def __init__(self, ventana):
        self.v = ventana
        self.v.title("Práctica 3 - Torres de Hanoi")
        barra = ttk.Frame(ventana)
        barra.pack(pady=6)
        ttk.Label(barra, text="Discos:").pack(side="left")
        self.n_var = tk.IntVar(value=4)
        ttk.Spinbox(barra, from_=1, to=8, textvariable=self.n_var, width=4).pack(side="left", padx=4)
        ttk.Label(barra, text="Velocidad (ms):").pack(side="left", padx=(10, 0))
        self.vel = tk.IntVar(value=400)
        ttk.Scale(barra, from_=50, to=1000, variable=self.vel, length=140).pack(side="left", padx=4)
        ttk.Button(barra, text="Iniciar", command=self.iniciar).pack(side="left", padx=4)
        ttk.Button(barra, text="Reiniciar", command=self.reiniciar).pack(side="left", padx=4)

        self.canvas = tk.Canvas(ventana, width=self.ANCHO, height=self.ALTO, bg="white")
        self.canvas.pack(padx=10)
        self.lbl = ttk.Label(ventana, text="", font=("DejaVu Sans", 11))
        self.lbl.pack(pady=4)
        self.lista = tk.Listbox(ventana, height=6, width=60, font=("DejaVu Sans Mono", 9))
        self.lista.pack(pady=4)
        self.reiniciar()

    def reiniciar(self):
        self.animando = False
        n = int(self.n_var.get())
        self.n = n
        self.torres = {"A": list(range(n, 0, -1)), "B": [], "C": []}
        self.movs = []
        hanoi(n, "A", "C", "B", self.movs)
        self.paso = 0
        self.lista.delete(0, "end")
        self.dibujar()

    def iniciar(self):
        self.reiniciar()
        self.animando = True
        self.siguiente()

    def siguiente(self):
        if not self.animando or self.paso >= len(self.movs):
            self.animando = False
            return
        disco, de, a = self.movs[self.paso]
        self.torres[a].append(self.torres[de].pop())
        self.paso += 1
        self.lista.insert("end", f"{self.paso:>3}. Mover disco {disco} de {de} a {a}")
        self.lista.see("end")
        self.dibujar()
        self.v.after(int(self.vel.get()), self.siguiente)

    def dibujar(self):
        c = self.canvas
        c.delete("all")
        base_y = self.ALTO - 30
        c.create_rectangle(20, base_y, self.ANCHO - 20, base_y + 12, fill="#5d4037")
        for k, nombre in enumerate("ABC"):
            x = 130 + k * 230
            c.create_rectangle(x - 5, 50, x + 5, base_y, fill="#8d6e63")
            c.create_text(x, base_y + 24, text=f"Torre {nombre}", font=("DejaVu Sans", 11, "bold"))
            for nivel, disco in enumerate(self.torres[nombre]):
                ancho = 25 + disco * 11
                y = base_y - (nivel + 1) * 26
                c.create_rectangle(x - ancho, y, x + ancho, y + 24,
                                   fill=COLORES[(disco - 1) % len(COLORES)], outline="black")
                c.create_text(x, y + 12, text=str(disco), fill="black")
        total = 2 ** self.n - 1
        self.lbl.config(text=f"Discos: {self.n}   Movimiento {self.paso} de {total} "
                             f"(mínimo teórico 2^n - 1 = {total})")


if __name__ == "__main__":
    raiz = tk.Tk()
    AppHanoi(raiz)
    raiz.mainloop()
