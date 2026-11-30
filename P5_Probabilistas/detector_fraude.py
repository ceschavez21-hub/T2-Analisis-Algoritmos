# ============================================================
# PRÁCTICA 5: Algoritmos probabilistas
# Detector Probabilista de Fraudes Bancarios
# Modelo basado en probabilidades condicionales (Naive Bayes):
#   P(F|x) = P(F)·ΠP(xi|F) / [P(F)·ΠP(xi|F) + P(¬F)·ΠP(xi|¬F)]
# Versión T2: el historial se guarda en un archivo CSV y se
# muestran dos gráficos estadísticos.
# ============================================================
import csv
import os
import tkinter as tk
from datetime import datetime
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

ARCHIVO_HISTORIAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historial_fraude.csv")

# Probabilidad a priori de fraude (supuesto: 5 % de las operaciones)
P_FRAUDE = 0.05

# Tablas de verosimilitud: categoría -> (P(x|Fraude), P(x|Normal))
# Valores supuestos con fines académicos.
TABLAS = {
    "monto":      {"Bajo": (0.15, 0.60), "Medio": (0.30, 0.30), "Alto": (0.55, 0.10)},
    "hora":       {"Diurna": (0.30, 0.75), "Nocturna": (0.25, 0.20), "Madrugada": (0.45, 0.05)},
    "frecuencia": {"Normal": (0.20, 0.80), "Alta": (0.35, 0.15), "Muy alta": (0.45, 0.05)},
    "ubicacion":  {"Habitual": (0.20, 0.85), "Otra ciudad": (0.30, 0.12), "Otro país": (0.50, 0.03)},
}
COLORES = {"Bajo": "#2e7d32", "Medio": "#f9a825", "Alto": "#c62828"}
CAMPOS = ["fecha", "cliente", "monto", "hora", "mov", "ubic", "p", "nivel"]


def categorizar(monto, hora, movimientos, ubicacion):
    """Convierte los datos numéricos en categorías."""
    c_monto = "Bajo" if monto < 500 else ("Medio" if monto < 3000 else "Alto")
    if 6 <= hora < 20:
        c_hora = "Diurna"
    elif 20 <= hora < 24:
        c_hora = "Nocturna"
    else:
        c_hora = "Madrugada"                       # 0:00 a 5:59
    c_frec = "Normal" if movimientos <= 5 else ("Alta" if movimientos <= 10 else "Muy alta")
    return {"monto": c_monto, "hora": c_hora, "frecuencia": c_frec, "ubicacion": ubicacion}


def probabilidad_fraude(categorias):
    """Teorema de Bayes asumiendo independencia entre variables. O(k), k = 4 variables."""
    p_f = P_FRAUDE                                 # P(F)·ΠP(xi|F)
    p_n = 1 - P_FRAUDE                             # P(¬F)·ΠP(xi|¬F)
    for variable, valor in categorias.items():
        prob_si_fraude, prob_si_normal = TABLAS[variable][valor]
        p_f *= prob_si_fraude
        p_n *= prob_si_normal
    return p_f / (p_f + p_n)                       # normalización


def clasificar(p):
    if p < 0.30:
        return "Bajo"
    elif p < 0.70:
        return "Medio"
    return "Alto"


def cargar_historial():
    if not os.path.exists(ARCHIVO_HISTORIAL):
        return []
    with open(ARCHIVO_HISTORIAL, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for r in filas:
        r["monto"], r["p"] = float(r["monto"]), float(r["p"])
        r["hora"], r["mov"] = int(r["hora"]), int(r["mov"])
    return filas


def guardar_registro(reg):
    nuevo = not os.path.exists(ARCHIVO_HISTORIAL)
    with open(ARCHIVO_HISTORIAL, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if nuevo:
            w.writeheader()
        w.writerow(reg)


class AppFraude:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Detector Probabilista de Fraudes Bancarios")
        self.ventana.geometry("1060x600")
        self.historial = cargar_historial()        # se recupera lo guardado antes

        # ---------- Formulario de ingreso ----------
        form = ttk.LabelFrame(ventana, text="Nueva transacción")
        form.grid(row=0, column=0, sticky="nw", padx=10, pady=5)
        ttk.Label(form, text="Cliente:").grid(row=0, column=0, sticky="w", pady=3)
        self.txt_cliente = ttk.Entry(form, width=18); self.txt_cliente.grid(row=0, column=1)
        ttk.Label(form, text="Monto (S/):").grid(row=1, column=0, sticky="w", pady=3)
        self.txt_monto = ttk.Entry(form, width=18); self.txt_monto.grid(row=1, column=1)
        ttk.Label(form, text="Hora (0-23):").grid(row=2, column=0, sticky="w", pady=3)
        self.txt_hora = ttk.Entry(form, width=18); self.txt_hora.grid(row=2, column=1)
        ttk.Label(form, text="Movimientos 24 h:").grid(row=3, column=0, sticky="w", pady=3)
        self.txt_mov = ttk.Entry(form, width=18); self.txt_mov.grid(row=3, column=1)
        ttk.Label(form, text="Ubicación:").grid(row=4, column=0, sticky="w", pady=3)
        self.cmb_ubic = ttk.Combobox(form, width=16, state="readonly",
                                     values=list(TABLAS["ubicacion"].keys()))
        self.cmb_ubic.current(0); self.cmb_ubic.grid(row=4, column=1)
        ttk.Button(form, text="Analizar Riesgo", command=self.analizar).grid(
            row=5, column=0, columnspan=2, pady=6)
        ttk.Button(form, text="Reporte sospechosas", command=self.reporte).grid(
            row=6, column=0, columnspan=2)

        # ---------- Indicador visual de riesgo ----------
        self.lbl_riesgo = tk.Label(form, text="RIESGO: -", font=("DejaVu Sans", 14, "bold"),
                                   width=16, bg="gray80")
        self.lbl_riesgo.grid(row=7, column=0, columnspan=2, pady=8)
        self.barra = ttk.Progressbar(form, length=200, maximum=100)
        self.barra.grid(row=8, column=0, columnspan=2)
        self.lbl_prob = ttk.Label(form, text="P(fraude) = -")
        self.lbl_prob.grid(row=9, column=0, columnspan=2, pady=3)

        # ---------- Gráficos estadísticos ----------
        self.fig = Figure(figsize=(8.0, 3.1), dpi=90)
        self.ax1 = self.fig.add_subplot(121)
        self.ax2 = self.fig.add_subplot(122)
        self.canvas = FigureCanvasTkAgg(self.fig, master=ventana)
        self.canvas.get_tk_widget().grid(row=0, column=1, padx=5, pady=5)

        # ---------- Historial ----------
        cols = ("fec", "cli", "mon", "hor", "mov", "ubi", "prob", "ries")
        titulos = ["Fecha", "Cliente", "Monto", "Hora", "Mov.", "Ubicación", "P(fraude)", "Riesgo"]
        self.tabla = ttk.Treeview(ventana, columns=cols, show="headings", height=8)
        for c, t, w in zip(cols, titulos, [140, 130, 90, 55, 55, 110, 90, 80]):
            self.tabla.heading(c, text=t); self.tabla.column(c, width=w, anchor="center")
        self.tabla.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10)
        for reg in self.historial:
            self.insertar_fila(reg)

        self.txt_reporte = tk.Text(ventana, height=7, font=("DejaVu Sans Mono", 9))
        self.txt_reporte.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=5)
        self.dibujar_graficos()

    def insertar_fila(self, reg):
        self.tabla.insert("", "end", values=(reg["fecha"], reg["cliente"], f"{reg['monto']:.2f}",
                                             reg["hora"], reg["mov"], reg["ubic"],
                                             f"{reg['p']:.2%}", reg["nivel"]))

    def analizar(self):
        try:
            monto = float(self.txt_monto.get())
            hora = int(self.txt_hora.get())
            mov = int(self.txt_mov.get())
            if not (0 <= hora <= 23) or monto < 0 or mov < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Datos inválidos.")
            return
        cats = categorizar(monto, hora, mov, self.cmb_ubic.get())
        p = probabilidad_fraude(cats)
        nivel = clasificar(p)

        # Actualizar indicador visual
        self.lbl_riesgo.config(text=f"RIESGO: {nivel.upper()}", bg=COLORES[nivel], fg="white")
        self.barra["value"] = p * 100
        self.lbl_prob.config(text=f"P(fraude) = {p:.2%}")

        # Guardar en historial (memoria + archivo CSV)
        reg = {"fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
               "cliente": self.txt_cliente.get() or "Anónimo", "monto": monto, "hora": hora,
               "mov": mov, "ubic": cats["ubicacion"], "p": round(p, 6), "nivel": nivel}
        self.historial.append(reg)
        guardar_registro(reg)
        self.insertar_fila(reg)
        self.dibujar_graficos()

    def dibujar_graficos(self):
        """Gráfico 1: cantidad por nivel. Gráfico 2: P(fraude) de cada operación."""
        self.ax1.clear(); self.ax2.clear()
        niveles = ["Bajo", "Medio", "Alto"]
        conteo = [sum(1 for h in self.historial if h["nivel"] == n) for n in niveles]
        self.ax1.bar(niveles, conteo, color=[COLORES[n] for n in niveles])
        self.ax1.set_title("Operaciones por nivel de riesgo", fontsize=10)
        self.ax1.set_ylabel("Cantidad")
        probs = [h["p"] * 100 for h in self.historial]
        x = list(range(1, len(probs) + 1))
        self.ax2.bar(x, probs, color=[COLORES[h["nivel"]] for h in self.historial])
        self.ax2.axhline(30, ls="--", c="gray", lw=1)
        self.ax2.axhline(70, ls="--", c="gray", lw=1)
        self.ax2.set_ylim(0, 100)
        self.ax2.set_title("P(fraude) por operación (%)", fontsize=10)
        self.ax2.set_xlabel("N.° de operación")
        self.fig.tight_layout()
        self.canvas.draw()

    def reporte(self):
        sospechosas = [h for h in self.historial if h["nivel"] != "Bajo"]
        t = self.txt_reporte
        t.delete("1.0", "end")
        t.insert("end", f"REPORTE: {len(sospechosas)} de {len(self.historial)} "
                        f"operaciones sospechosas (riesgo Medio o Alto)\n")
        for h in sorted(sospechosas, key=lambda x: -x["p"]):
            t.insert("end", f"- {h['cliente']:<14} S/{h['monto']:>9.2f} {h['hora']:>2}h "
                            f"{h['ubic']:<12} P={h['p']:.2%} [{h['nivel']}]\n")


if __name__ == "__main__":
    raiz = tk.Tk()
    AppFraude(raiz)
    raiz.mainloop()
