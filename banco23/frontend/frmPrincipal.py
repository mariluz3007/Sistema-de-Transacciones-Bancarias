from tkinter import *
from tkinter import ttk, messagebox
from cliente import FrmCliente
from deposito import FrmDeposito
from retiro import FrmRetiro
from balance import FrmBalance

class FrmPrincipal(Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Transacciones Bancarias")
        self.geometry("800x800")
        self.config(bg="pink")
        self.resizable(False, False)
        self.controles()

    def controles(self):
        Label(self, text="Transacciones Bancarias",
              bg="pink", fg="purple",
              font=("helvetia", 25, "bold")).pack(pady=28)

        menu = LabelFrame(self, text="Menu de Opciones",
                          font="helvetia 25",
                          bg="white", fg="purple")
        menu.place(x=20, y=100, width=500, height=500)

        Button(menu, text="Clientes", font="helvetia 15",
               bg="purple", fg="white",
               command=lambda: FrmCliente(self)).place(
                   x=20, y=20, width=250, height=70)

        Button(menu, text="Deposito", font="helvetia 15",
               bg="#4A31D8", fg="white",
               command=lambda: FrmDeposito(self)).place(
                   x=20, y=110, width=250, height=70)

        Button(menu, text="Retiro", font="helvetia 15",
               bg="purple", fg="white",
               command=lambda: FrmRetiro(self)).place(
                   x=20, y=200, width=250, height=70)

        Button(menu, text="Balance", font="helvetia 15",
               bg="#4A31D8", fg="white",
               command=lambda: FrmBalance(self)).place(
                   x=20, y=290, width=250, height=70)