import tkinter as tk
from tkinter import messagebox
import os

class SuperGestorTareas:
    def __init__(self, ventana):
        self.root = ventana
        self.root.title("Mis tareas pendientes")
        self.root.geometry("400x600")
        
        # --- CONFIGURACIÓN DE COLORES ---
        self.tema_oscuro = False
        self.archivo = "tareas_final.txt"
        
        self.claro_bg = "#F5F5F7"
        self.claro_fg = "#1A1A1A"
        self.oscuro_bg = "#2C2C2C"
        self.oscuro_fg = "#F5F5F7"
        self.color_acento = "#5D5FEF"

        self.root.configure(bg=self.claro_bg)
        self.crear_interfaz()
        self.cargar_tareas()

    def crear_interfaz(self):
        # Botón de Cambio de Tema (Arriba a la derecha)
        self.btn_tema = tk.Button(self.root, text="🌙 Modo Oscuro", command=self.alternar_tema,
                                  font=("Arial", 8), bg="#DDD", relief="flat")
        self.btn_tema.pack(anchor="ne", padx=10, pady=5)

        # Título
        self.label_titulo = tk.Label(self.root, text="Mis Pendientes", font=("Segoe UI", 20, "bold"),
                                     bg=self.claro_bg, fg=self.color_acento)
        self.label_titulo.pack(pady=10)

        # Entrada de texto
        frame_input = tk.Frame(self.root, bg=self.claro_bg)
        frame_input.pack(pady=10)

        self.entrada = tk.Entry(frame_input, font=("Segoe UI", 12), width=25, relief="flat")
        self.entrada.pack(side=tk.LEFT, padx=5, ipady=3)
        self.entrada.bind("<Return>", lambda e: self.agregar()) # ENTER

        self.btn_add = tk.Button(frame_input, text="+", command=self.agregar, 
                                 bg=self.color_acento, fg="white", font=("Arial", 12, "bold"), width=3, relief="flat")
        self.btn_add.pack(side=tk.LEFT)

        # Lista
        self.lista_visual = tk.Listbox(self.root, font=("Segoe UI", 11), width=40, height=15, 
                                       relief="flat", bg="white", fg=self.claro_fg)
        self.lista_visual.pack(pady=10, padx=30)

        # Botón Borrar
        self.btn_del = tk.Button(self.root, text="Eliminar Seleccionada", command=self.eliminar,
                                 bg="#FF4B4B", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", padx=20)
        self.btn_del.pack(pady=20)

    def alternar_tema(self):
        self.tema_oscuro = not self.tema_oscuro
        
        if self.tema_oscuro:
            bg, fg, lb_bg, btn_txt = self.oscuro_bg, self.oscuro_fg, "#3D3D3D", "☀️ Modo Claro"
        else:
            bg, fg, lb_bg, btn_txt = self.claro_bg, self.claro_fg, "white", "🌙 Modo Oscuro"

        self.root.configure(bg=bg)
        self.label_titulo.config(bg=bg)
        self.btn_tema.config(text=btn_txt, bg="#555" if self.tema_oscuro else "#DDD", fg=fg)
        self.lista_visual.config(bg=lb_bg, fg=fg)
        # Cambiamos todos los frames para que no queden bordes blancos
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Frame):
                widget.config(bg=bg)

    def agregar(self):
        t = self.entrada.get()
        if t:
            self.lista_visual.insert(tk.END, f"• {t}")
            self.entrada.delete(0, tk.END)
            self.guardar()
        else:
            messagebox.showwarning("Atención", "Escribe una tarea")

    def eliminar(self):
        try:
            idx = self.lista_visual.curselection()[0]
            self.lista_visual.delete(idx)
            self.guardar()
        except IndexError:
            messagebox.showinfo("Info", "Selecciona una tarea para borrar")

    def guardar(self):
        tareas = self.lista_visual.get(0, tk.END)
        with open(self.archivo, "w", encoding="utf-8") as f:
            for t in tareas:
                f.write(t.replace("• ", "") + "\n")

    def cargar_tareas(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        self.lista_visual.insert(tk.END, f"• {line.strip()}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SuperGestorTareas(root)
    root.mainloop()