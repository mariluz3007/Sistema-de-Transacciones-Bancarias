from tkinter import *

class Productos:
    def __init__(self, inicio):
        self.vt_producto = Toplevel(inicio)
        self.vt_producto.title("Registro Producto")
        self.vt_producto.geometry("600x600")
        self.vt_producto.config(bg="pink")
#--------------------------------------------------------------------------
        self.lbTitulo = Label(self.vt_producto, text="Registrar Producto",
                              font="Georgia 30", bg="pink",
                              fg="red")
        self.lbTitulo.place(x=20, y=30)
#--------------------------------------------------------------------------
        self.lbNombre = Label(self.vt_producto, text="Nombre",
                              font="Georgia 18", bg="pink",
                              fg="white")
        self.lbNombre.place(x=20, y=100)
        self.txtNombre = Entry(self.vt_producto, font="Georgia 14")
        self.txtNombre.place(x=180, y=100)
#--------------------------------------------------------------------------
        self.lbDescripcion = Label(self.vt_producto, text="Descripcion",
                              font="Georgia 18", bg="pink",
                              fg="white")
        self.lbDescripcion.place(x=20, y=150)
        self.txtDescripcion = Entry(self.vt_producto, font="Georgia 14")
        self.txtDescripcion.place(x=180, y=150)
#--------------------------------------------------------------------------
        self.lbPrecio = Label(self.vt_producto, text="Precio",
                              font="Georgia 18", bg="pink",
                              fg="white")
        self.lbPrecio.place(x=20, y=200)
        self.txtPrecio = Entry(self.vt_producto, font="Georgia 14")
        self.txtPrecio.place(x=180, y=200)
#--------------------------------------------------------------------------
        self.lbCategoria = Label(self.vt_producto, text="Categoria",
                              font="Georgia 18", bg="pink",
                              fg="white")
        self.lbCategoria.place(x=20, y=250)
        self.txtCategoria = Entry(self.vt_producto, font="Georgia 14")
        self.txtCategoria.place(x=180, y=250)
#--------------------------------------------------------------------------
        self.lbID = Label(self.vt_producto, text="ID",
                              font="Georgia 18", bg="pink",
                              fg="white")
        self.lbID.place(x=20, y=300)
        self.txtID = Entry(self.vt_producto, font="Georgia 14")
        self.txtID.place(x=180, y=300)
#--------------------------------------------------------------------------
        self.btnGuardar=Button(self.vt_producto ,text="Guardar Producto",
                        font="georgia 14", bg="White",
                                            fg="pink",
                                            command=quit)
        self.btnGuardar.place(x=20, y=350, width=230, height=40)
#--------------------------------------------------------------------------
def productos(inicio):
    Productos(inicio)