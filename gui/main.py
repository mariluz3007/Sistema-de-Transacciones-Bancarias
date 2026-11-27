from tkinter import *
from tkinter import messagebox, ttk
from cliente import cliente 
from factura import factura
from productos import productos
#-----------------------------------------------------------
inicio=Tk()
inicio.title("Sistema de facturacion")
inicio.geometry("700x600")
inicio.config(bg="#6F61C0")
#-----------------------------------------------------------
lblTitulo= Label(inicio, text="Menu de opciones",
                font="georgia 30",bg ="#6F61C0",
                fg="White")
lblTitulo.place(x=180, y=30, height=100)
#-----------------------------------------------------------
btnProducto=Button(inicio,text="Registro de Producto",
                font="georgia 18", bg="White",
                                    fg="#C770D8",
                                    command=lambda: productos(inicio))
btnProducto.place(x=200, y=130, width=300, height=50)
#-----------------------------------------------------------
btnCliente=Button(inicio,text="Registro de Clientes",
                font="georgia 18", bg="White",
                                    fg="#C770D8",
                                    command=lambda: cliente(inicio))
btnCliente.place(x=200, y=190, width=300, height=50)
#-----------------------------------------------------------
btnFactura=Button(inicio,text="Registro de Facturacion",
                font="georgia 18", bg="White",
                                    fg="#C770D8",
                                    command=lambda: factura(inicio))
btnFactura.place(x=200, y=250, width=300, height=50)
#-----------------------------------------------------------
btnSalir=Button(inicio,text="Registro de Salir",
                font="georgia 16", bg="White",
                                    fg="#3050AE",
                                    command=quit)
btnSalir.place(x=230, y=320, width=230, height=40)
#-----------------------------------------------------------

inicio.mainloop()