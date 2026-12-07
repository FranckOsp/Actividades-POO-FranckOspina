import tkinter as tk
from tkinter import messagebox
import os


# Clase 1: Representa un contacto (Modelo básico de POO)
class Contacto:
    def __init__(self, nombre, numero):
        self.nombre = nombre
        self.numero = numero


# Clase 2: Interfaz Gráfica y operaciones CRUD sobre el archivo de texto
class AplicacionContactos:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Agenda de Contactos")
        self.ventana.geometry("360x360")
        self.archivo = "friendsContact.txt"

        # Crear el archivo si no existe
        if not os.path.exists(self.archivo):
            f = open(self.archivo, "w")
            f.close()

        # Etiquetas y cajas de texto
        tk.Label(ventana, text="Nombre:").grid(row=0, column=0, padx=10, pady=12)
        self.txt_nombre = tk.Entry(ventana, width=25)
        self.txt_nombre.grid(row=0, column=1, padx=10, pady=12)

        tk.Label(ventana, text="Número:").grid(row=1, column=0, padx=10, pady=8)
        self.txt_numero = tk.Entry(ventana, width=25)
        self.txt_numero.grid(row=1, column=1, padx=10, pady=8)

        # Frame para los 4 botones CRUD
        frame_botones = tk.Frame(ventana)
        frame_botones.grid(row=2, column=0, columnspan=2, pady=15)

        tk.Button(frame_botones, text="Create", width=8, command=self.crear).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Read", width=8, command=self.leer).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Update", width=8, command=self.actualizar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Delete", width=8, command=self.eliminar).pack(side=tk.LEFT, padx=5)

        # Área para visualizar el contenido del archivo .txt
        tk.Label(ventana, text="Contactos guardados (friendsContact.txt):").grid(row=3, column=0, columnspan=2, pady=(5, 0))
        self.area_texto = tk.Text(ventana, width=38, height=7)
        self.area_texto.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

        # Cargar los contactos existentes al iniciar
        self.mostrar_todos()

    def limpiar(self):
        self.txt_nombre.delete(0, tk.END)
        self.txt_numero.delete(0, tk.END)

    # Muestra el contenido actual del archivo en la pantalla
    def mostrar_todos(self):
        self.area_texto.delete("1.0", tk.END)
        f = open(self.archivo, "r")
        contenido = f.read()
        f.close()
        self.area_texto.insert(tk.END, contenido)

    # CREATE: Agregar un nuevo contacto al archivo
    def crear(self):
        nombre = self.txt_nombre.get()
        numero = self.txt_numero.get()

        if nombre == "" or numero == "":
            messagebox.showwarning("Aviso", "Debe llenar ambos campos.")
            return

        nuevo = Contacto(nombre, numero)

        # Revisar si ya existe
        f = open(self.archivo, "r")
        lineas = f.readlines()
        f.close()

        for linea in lineas:
            datos = linea.strip().split("!")
            if datos[0] == nuevo.nombre or datos[1] == nuevo.numero:
                messagebox.showerror("Error", "El contacto o número ya existe.")
                return

        # Guardar al final del archivo con el formato nombre!numero
        f = open(self.archivo, "a")
        f.write(nuevo.nombre + "!" + nuevo.numero + "\n")
        f.close()

        messagebox.showinfo("Éxito", "Contacto guardado.")
        self.limpiar()
        self.mostrar_todos()

    # READ: Buscar un contacto por nombre y mostrar su número
    def leer(self):
        nombre = self.txt_nombre.get()
        if nombre == "":
            messagebox.showwarning("Aviso", "Escriba el nombre a buscar.")
            return

        f = open(self.archivo, "r")
        lineas = f.readlines()
        f.close()

        for linea in lineas:
            datos = linea.strip().split("!")
            if datos[0] == nombre:
                self.txt_numero.delete(0, tk.END)
                self.txt_numero.insert(0, datos[1])
                messagebox.showinfo("Encontrado", f"Contacto: {datos[0]}\nNúmero: {datos[1]}")
                return

        messagebox.showinfo("Resultado", "Contacto no encontrado.")

    # UPDATE: Modificar el número de un contacto existente
    def actualizar(self):
        nombre = self.txt_nombre.get()
        nuevo_numero = self.txt_numero.get()

        if nombre == "" or nuevo_numero == "":
            messagebox.showwarning("Aviso", "Escriba el nombre y el nuevo número.")
            return

        f = open(self.archivo, "r")
        lineas = f.readlines()
        f.close()

        encontrado = False
        f = open(self.archivo, "w")
        for linea in lineas:
            datos = linea.strip().split("!")
            if datos[0] == nombre:
                f.write(nombre + "!" + nuevo_numero + "\n")
                encontrado = True
            else:
                f.write(linea)
        f.close()

        if encontrado:
            messagebox.showinfo("Éxito", "Contacto actualizado.")
            self.limpiar()
            self.mostrar_todos()
        else:
            messagebox.showerror("Error", "Contacto no encontrado.")

    # DELETE: Borrar un contacto del archivo
    def eliminar(self):
        nombre = self.txt_nombre.get()
        if nombre == "":
            messagebox.showwarning("Aviso", "Escriba el nombre a eliminar.")
            return

        f = open(self.archivo, "r")
        lineas = f.readlines()
        f.close()

        encontrado = False
        f = open(self.archivo, "w")
        for linea in lineas:
            datos = linea.strip().split("!")
            if datos[0] == nombre:
                encontrado = True
            else:
                f.write(linea)
        f.close()

        if encontrado:
            messagebox.showinfo("Éxito", "Contacto eliminado.")
            self.limpiar()
            self.mostrar_todos()
        else:
            messagebox.showerror("Error", "Contacto no encontrado.")


# Ejecución principal
if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionContactos(root)
    root.mainloop()
