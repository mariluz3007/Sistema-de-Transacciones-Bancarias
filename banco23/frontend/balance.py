import tkinter as tk
from tkinter import ttk, messagebox

class FrmBalance(tk.Toplevel):
    def __init__(self, padre=None):
        super().__init__(padre)
        self.title("Consulta de Balance")
        self.geometry("400x400")
        self.config(bg="pink")
        self.resizable(False, False)
        self.controles()

    def controles(self):
        tk.Label(self, text="Consulta de Balance",
                 bg="pink", fg="purple",
                 font=("helvetia", 25, "bold")).pack(pady=20)

        tk.Label(self, text="Nombre del Cliente",
                 bg="pink", fg="purple",
                 font=("helvetia", 15, "bold")).pack(pady=10)

        ttk.Combobox(self, font=("helvetia", 15)).pack(pady=10)

        tk.Label(self, text="Balance Disponible",
                 bg="pink", fg="purple",
                 font=("helvetia", 15, "bold")).pack(pady=20)

        tk.Entry(self, bg="white", fg="purple",
                 font=("helvetia", 15)).pack(pady=10)

        tk.Button(self, text="Consultar",
                  bg="purple", fg="white",
                  font=("helvetia", 15, "bold")).pack(pady=20)