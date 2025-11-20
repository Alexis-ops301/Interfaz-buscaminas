import tkinter as tk
from tkinter import messagebox
from Buscaminas import Buscaminas

class GuiBuscaminas:
    def __init__(self):
        self.juego = Buscaminas()
        self.filas = self.juego.filas
        self.columnas = self.juego.columnas
        self.modo = "R"  # R = Revelar, M = Marcar

        # ---- Ventana principal ----
        self.ventana = tk.Tk()
        self.ventana.title("Buscaminas - Interfaz Gráfica")
        self.ventana.configure(bg="#1e1e1e")

        # Crear botones del tablero
        self.botones = []
        for f in range(self.filas):
            fila_botones = []
            for c in range(self.columnas):
                b = tk.Button(
                    self.ventana,
                    text="",
                    width=4,
                    height=2,
                    font=("Segoe UI", 11, "bold"),
                    bg="#2e2e2e",
                    fg="white",
                    command=lambda x=f, y=c: self.click(x, y)
                )
                b.grid(row=f, column=c, padx=1, pady=1)
                fila_botones.append(b)
            self.botones.append(fila_botones)

        # ---- Panel inferior ----
        panel = tk.Frame(self.ventana, bg="#1e1e1e")
        panel.grid(row=self.filas, column=0, columnspan=self.columnas, pady=10)

        self.boton_revelar = tk.Button(panel, text="Revelar (R)", width=12,
                                       command=self.set_revelar,
                                       bg="#3a3a3a", fg="white")
        self.boton_revelar.grid(row=0, column=0, padx=5)

        self.boton_marcar = tk.Button(panel, text="Marcar (M)", width=12,
                                      command=self.set_marcar,
                                      bg="#3a3a3a", fg="white")
        self.boton_marcar.grid(row=0, column=1, padx=5)

        self.boton_deshacer = tk.Button(panel, text="Deshacer (U)", width=12,
                                        command=self.deshacer,
                                        bg="#3a3a3a", fg="white")
        self.boton_deshacer.grid(row=0, column=2, padx=5)

        self.boton_reintentar = tk.Button(panel, text="Reintentar", width=12,
                                          command=self.reiniciar,
                                          bg="#3a3a3a", fg="white")
        self.boton_reintentar.grid(row=0, column=3, padx=5)

        self.boton_salir = tk.Button(panel, text="Salir (Q)", width=12,
                                     command=self.ventana.quit,
                                     bg="#3a3a3a", fg="white")
        self.boton_salir.grid(row=0, column=4, padx=5)

        self.actualizar_tablero()
        self.ventana.mainloop()

    # ---------------------------------------------------------
    #                MODOS
    # ---------------------------------------------------------
    def set_revelar(self):
        self.modo = "R"

    def set_marcar(self):
        self.modo = "M"

    # ---------------------------------------------------------
    #                CLICK EN CELDA
    # ---------------------------------------------------------
    def click(self, fila, col):
        if self.modo == "R":
            resultado = self.juego.revelar_celda(fila, col)
            if resultado is False:
                messagebox.showerror("Perdiste", "¡BOOM! Pisaste una mina.")
                self.revelar_todo()
        else:
            self.juego.marcar_celda(fila, col)

        if self.juego.victoria:
            messagebox.showinfo("Ganaste", "¡Felicidades, crack! 🎉")
            self.revelar_todo()

        self.actualizar_tablero()

    # ---------------------------------------------------------
    #                DESHACER
    # ---------------------------------------------------------
    def deshacer(self):
        self.juego.deshacer_movimiento()
        self.actualizar_tablero()

    # ---------------------------------------------------------
    #                REINICIAR
    # ---------------------------------------------------------
    def reiniciar(self):
        self.juego = Buscaminas()
        self.actualizar_tablero()

    # ---------------------------------------------------------
    #                ACTUALIZAR TABLERO
    # ---------------------------------------------------------
    def actualizar_tablero(self):
        colores_nums = {
            1: "#7aa2f8",
            2: "#9ece6a",
            3: "#f7768e",
            4: "#7dcfff",
            5: "#e0af68",
            6: "#73daca",
            7: "#bb9af7",
            8: "#c0caf5",
        }

        for f in range(self.filas):
            for c in range(self.columnas):
                celda = self.juego.matriz[f][c]
                btn = self.botones[f][c]

                if celda.marcada:
                    btn.config(text="🚩", bg="#5c2d2d", fg="white")
                elif not celda.revelada:
                    btn.config(text="", bg="#2e2e2e")
                else:
                    # Revelada
                    if celda.tiene_mina:
                        btn.config(text="💣", bg="#8b0000")
                    else:
                        n = celda.minas_adyacentes
                        if n == 0:
                            btn.config(text="", bg="#4a4a4a")
                        else:
                            btn.config(text=str(n),
                                       fg=colores_nums[n],
                                       bg="#3a3a3a")

    # ---------------------------------------------------------
    #                REVELAR TODO (fin del juego)
    # ---------------------------------------------------------
    def revelar_todo(self):
        for f in range(self.filas):
            for c in range(self.columnas):
                celda = self.juego.matriz[f][c]
                celda.revelada = True
        self.actualizar_tablero()


