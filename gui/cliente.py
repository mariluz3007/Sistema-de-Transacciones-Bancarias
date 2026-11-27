from tkinter import *

class Cliente:
    def __init__(self, inicio):
        self.vt_cliente = Toplevel(inicio)
        self.vt_cliente.title("Registro Cliente")
        self.vt_cliente.geometry("900x600")
        self.vt_cliente.config(bg="#94ADD7")
#--------------------------------------------------------------------------
        self.lbTitulo = Label(self.vt_cliente, text="Registrar Cliente",
                              font=("Georgia 30"), bg="#94ADD7",
                              fg="black")
        self.lbTitulo.place(x=20, y=30)
#--------------------------------------------------------------------------
        self.lbNombre= Label(self.vt_cliente, 
                             text="Nombre",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbNombre.place(x=20, y=100)
        self.txtNombre = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtNombre.place(x=130, y=100)
#--------------------------------------------------------------------------
        self.lbApellido= Label(self.vt_cliente, 
                             text="Apellido",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbApellido.place(x=20, y=150)
        self.txtApellido = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtApellido.place(x=130, y=150)
#--------------------------------------------------------------------------
        self.lbNumeroTelefonico= Label(self.vt_cliente, 
                             text="Número",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbNumeroTelefonico.place(x=20, y=200)
        self.txtNumeroTelefonico = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtNumeroTelefonico.place(x=130, y=200)
#--------------------------------------------------------------------------
        self.lbCedula= Label(self.vt_cliente, 
                             text="Cédula",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbCedula.place(x=20, y=250)
        self.txtCedula = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtCedula.place(x=130, y=250)
#--------------------------------------------------------------------------
        self.lbDireccion= Label(self.vt_cliente, 
                             text="Dirección",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbDireccion.place(x=450, y=100)
        self.txtDireccion = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtDireccion.place(x=580, y=100)
#--------------------------------------------------------------------------
        self.lbCuidad= Label(self.vt_cliente, 
                             text="Ciudad",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbCuidad.place(x=450, y=150)
        self.txtCuidad = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtCuidad.place(x=580, y=150)
#--------------------------------------------------------------------------
        self.lbProvincia= Label(self.vt_cliente, 
                             text="Provincia",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbProvincia.place(x=450, y=200)
        self.txtProvincia = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtProvincia.place(x=580, y=200)
#--------------------------------------------------------------------------
        self.lbCalle= Label(self.vt_cliente, 
                             text="Calle",
                                      font=("Georgia 18"), bg="#94ADD7",
                                      fg="white")
        self.lbCalle.place(x=450, y=250)
        self.txtCalle = Entry(self.vt_cliente, font= "Georgia 14")
        self.txtCalle.place(x=580, y=250)
#--------------------------------------------------------------------------
        self.btnGuardar=Button(self.vt_cliente ,text="Guardar Cliente",
                        font="georgia 14", bg="White",
                                            fg="#94ADD7",
                                            command=quit)
        self.btnGuardar.place(x=300, y=320, width=230, height=40)
#--------------------------------------------------------------------------
def cliente(inicio):
    Cliente(inicio)