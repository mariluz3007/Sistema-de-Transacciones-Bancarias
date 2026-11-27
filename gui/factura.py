from tkinter import *

class Factura:
    def __init__(self, inicio): 
        self.vt_factura = Toplevel(inicio)
        self.vt_factura.title("Registro Factura")
        self.vt_factura.geometry("600x600")
        self.vt_factura.config(bg="#C770D8")
#--------------------------------------------------------------------------
        self.lbCliente = Label(self.vt_factura, text="Datos del Cliente",
                              font="Georgia 30", bg="#C770D8",
                              fg="white")
        self.lbCliente.place(x=20, y=30)
#--------------------------------------------------------------------------
        self.NombreCliente = Label(self.vt_factura, text="Nombre",
                              font="Georgia 18", bg="#C770D8",
                              fg="white")
        self.NombreCliente.place(x=20, y=100)
        self.txtCliente = Entry(self.vt_factura, font= "Georgia 14")
        self.txtCliente.place(x=180, y=100)
#--------------------------------------------------------------------------
        self.DireccionCliente = Label(self.vt_factura, text="Direccion",
                              font="Georgia 18", bg="#C770D8",
                                fg="white")
        self.DireccionCliente.place(x=20, y=150)
        self.txtDireccion = Entry(self.vt_factura, font= "Georgia 14")
        self.txtDireccion.place(x=180, y=150)
#--------------------------------------------------------------------------
        self.lbTitulo = Label(self.vt_factura, text="Registrar Factura",
                              font="Georgia 30", bg="#C770D8",
                              fg="white")
        self.lbTitulo.place(x=20, y=200)
#--------------------------------------------------------------------------
        self.lbProducto = Label (self.vt_factura, text="Producto",
                                 font="Georgia 18", bg="#C770D8",
                                 fg="white")
        self.lbProducto.place(x=20, y=270)
        self.txtProducto = Entry(self.vt_factura, font= "Georgia 14")
        self.txtProducto.place(x=180, y=270)
#--------------------------------------------------------------------------
        self.lbDescripcion = Label (self.vt_factura, text="Descripcion",
                                 font="Georgia 18", bg="#C770D8",
                                 fg="white")
        self.lbDescripcion.place(x=20, y=320)
        self.txtDescripcion = Entry(self.vt_factura, font= "Georgia 14")
        self.txtDescripcion.place(x=180, y=320)
#--------------------------------------------------------------------------
        self.lbCantidad = Label (self.vt_factura, text="Cantidad",
                                 font="Georgia 18", bg="#C770D8",
                                 fg="white")
        self.lbCantidad.place(x=20, y=370)
        self.txtCantidad = Entry(self.vt_factura, font= "Georgia 14")
        self.txtCantidad.place(x=180, y=370)
#--------------------------------------------------------------------------
        self.lbPrecio = Label (self.vt_factura, text="Precio",
                                 font="Georgia 18", bg="#C770D8",
                                 fg="white")
        self.lbPrecio.place(x=20, y=420)
        self.txtPrecio = Entry(self.vt_factura, font= "Georgia 14")
        self.txtPrecio.place(x=180, y=420)
#--------------------------------------------------------------------------
        self.lbTotal = Label (self.vt_factura, text="Total",
                                 font="Georgia 18", bg="#C770D8",
                                 fg="white")
        self.lbTotal.place(x=20, y=470)
        self.txtTotal = Entry(self.vt_factura, font= "Georgia 14")
        self.txtTotal.place(x=180, y=470)
#--------------------------------------------------------------------------

def factura(inicio):
    Factura(inicio)