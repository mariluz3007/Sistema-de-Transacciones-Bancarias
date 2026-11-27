import tkinter as tk
from tkinter import messagebox
import urllib.request
import urllib.error

import json

url = "http://127.0.0.1:5000"

class FrmCliente(tk.Toplevel):
    def __init__(self, padre=None):
        super().__init__(padre)
        self.title("Registro de Cliente")
        self.geometry("400x450")
        self.config(bg="pink")
        self.resizable(False, False)
        self.controles()

    def controles(self):
        tk.Label(self, text="Registrando Cliente",
                 bg="pink", fg="purple",
                 font=("helvetia", 25, "bold")).pack(pady=20)

        tk.Label(self, text="Nombre",
                 bg="pink", fg="purple",
                 font=("helvetia", 15, "bold")).pack(pady=10)

        self.txtNombre = tk.Entry(self, bg="white", fg="purple",
                          font=("helvetia", 15))
        self.txtNombre.pack(pady=10)

        tk.Label(self, text="Cédula",
                 bg="pink", fg="purple",
                 font=("helvetia", 15, "bold")).pack(pady=10)

        txtCedula = tk.Entry(self, bg="white", fg="purple",
                 font=("helvetia", 15))
        txtCedula.pack(pady=10)

        tk.Button(self, text="Guardar",
                  bg="purple", fg="white", width=14, command=self.guardar,
                  font=("helvetia", 15, "bold")).pack(pady=20)

    def guardar(self):
        nombre = self.txtNombre.get().strip()
        cedula = self.txtCedula.get().strip()

        if not nombre or not cedula:
            messagebox.showinfo("Validacion", "Ingrese Nombre o Cedula", parent=self)

            return 
        datos = {
            "nombre": nombre,
            "cedula": cedula
        }
        try:
            contenido = json.dumps(datos).encode("utf-8")

            solicitud = urllib.request.Request(
                f"{url}/api/clientes",
                data=contenido,
                headers={"Cintent-Type":"aplication/json"},
                method="POST"
            )
            with urllib.request.urlopen(
                solicitud, timeout=10
            ) as respuesta:
                resultado = json.loads(
                    respuesta.read().decode("utf-8")
                )
            messagebox.showinfo(
                "Registro", resultado["mensaje"],
                parent=self
            )
            self.txtNombre.delete(0, tk.END)
            self.txtCedula.delete(0, tk.END)
            self.txtNombre.focus_set()

        except urllib.error.HTTPError as e:
            try:
                error = json.loads(
                    e.read().decode("utf-8")
                )
                mensaje = error.get(
                    "error", "Error al guardar cliente"
                )
            except Exception:
                mensaje = "Error al guardar cliente"

                messagebox.showerror("Error", mensaje, parent=self)

            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"No se pudo conectar con el servidor.\n{e}",
                    parent=self
                )
