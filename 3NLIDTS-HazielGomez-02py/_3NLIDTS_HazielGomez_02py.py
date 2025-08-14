
from tkinter import *
import tkinter as ttk

raiz = Tk()
raiz.title("Primera ventana")
raiz.geometry("420x200")

boton = ttk.Button(text = "Hola mundo")
boton.place(x=120, y=140)

Etiqueta1 = ttk.Label(raiz, text = "Ingrese Nombre: ")
Etiqueta1.place(x=120, y=100)

entrada = ttk.Entry()
entrada.place(x=120, y=160, width=200)

raiz.mainloop()