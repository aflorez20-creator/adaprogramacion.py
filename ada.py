import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
#from datetime import datetime
#from PIL import Image, ImageTk # pyright: ignore[reportMissingImports]

# ================= VARIABLES =================

fila_seleccionada = None


# ================= FUNCIONES =================

def guardar():

    global fila_seleccionada

    id_libro = entrada_id.get()
    nombre = entrada_nombre.get()
    editorial = entrada_editorial.get()
    autor = entrada_autor.get()
    copias = entrada_copias.get()
    fecha = fecha_sistema

    # VALIDAR CAMPOS
    if (
        id_libro == "" or
        nombre == "" or
        editorial == "" or
        autor == "" or
        copias == ""
    ):

        messagebox.showwarning(
            "Campos vacíos",
            "Debe completar todos los campos"
        )

        return

    # EDITAR
    if fila_seleccionada:

        tabla.item(
            fila_seleccionada,
            values=(
                id_libro,
                nombre,
                editorial,
                autor,
                copias,
                fecha
            )
        )

        messagebox.showinfo(
            "Editar",
            "Registro actualizado correctamente"
        )

        fila_seleccionada = None

    # NUEVO
    else:

        tabla.insert(
            "",
            "end",
            values=(
                id_libro,
                nombre,
                editorial,
                autor,
                copias,
                fecha
            )
        )

        messagebox.showinfo(
            "Guardado",
            "Datos guardados correctamente"
        )

    limpiar()


def nuevo():

    respuesta = messagebox.askyesno(
        "Guardar cambios",
        "¿Desea guardar los cambios?"
    )

    if respuesta:
        guardar()
    else:
        limpiar()


def editar():

    global fila_seleccionada

    seleccion = tabla.selection()

    if not seleccion:

        messagebox.showwarning(
            "Editar",
            "Debe seleccionar una fila"
        )

        return

    fila_seleccionada = seleccion[0]

    datos = tabla.item(fila_seleccionada, "values")

    limpiar()

    entrada_id.insert(0, datos[0])
    entrada_nombre.insert(0, datos[1])
    entrada_editorial.insert(0, datos[2])
    entrada_autor.insert(0, datos[3])
    entrada_copias.insert(0, datos[4])

    messagebox.showinfo(
        "Editar",
        "Ahora puede modificar y guardar"
    )


def eliminar():

    seleccion = tabla.selection()

    if not seleccion:

        messagebox.showwarning(
            "Eliminar",
            "Debe seleccionar una fila"
        )

        return

    respuesta = messagebox.askyesno(
        "Eliminar",
        "¿Desea eliminar el registro?"
    )

    if respuesta:

        tabla.delete(seleccion)

        messagebox.showinfo(
            "Eliminar",
            "Registro eliminado correctamente"
        )


def cancelar():

    respuesta = messagebox.askyesno(
        "Cancelar",
        "¿Desea cancelar la transacción?"
    )

    if respuesta:
        limpiar()


def limpiar():

    entrada_id.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_editorial.delete(0, tk.END)
    entrada_autor.delete(0, tk.END)
    entrada_copias.delete(0, tk.END)


def salir():

    respuesta = messagebox.askyesno(
        "Confirmación",
        "¿Desea salir del sistema?"
    )

    if respuesta:
        ventana.destroy()


# ================= VENTANA =================

ventana = tk.Tk()
ventana.title("Biblioteca UDI")

ancho = 1000
alto = 720

pantalla_ancho = ventana.winfo_screenwidth()
pantalla_alto = ventana.winfo_screenheight()

x = int((pantalla_ancho / 2) - (ancho / 2))
y = int((pantalla_alto / 2) - (alto / 2))

ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

ventana.config(bg="#f0f0f0")


# ================= TITULO =================

titulo = tk.Label(
    ventana,
    text="SISTEMA DE GESTIÓN DE BIBLIOTECA UDI",
    font=("Arial", 16, "bold"),
    bg="#f0f0f0"
)

titulo.pack(pady=10)


# ================= FORMULARIO =================

frame_datos = tk.Frame(
    ventana,
    bg="#f0f0f0"
)

frame_datos.pack(pady=5)

# # ================= IMAGEN LIBRO =================

# # IMPORTANTE:
# # Guarda una imagen llamada "libro.png"
# # en la misma carpeta del programa
# imagen = Image.open("libro.png")
# # TAMAÑO DE LA IMAGEN
# imagen = imagen.resize((180, 180))

# #foto = ImageTk.PhotoImage(imagen)

# label_imagen = tk.Label(
#     ventana,
#     image=foto,
#     bg="#f0f0f0",
#     bd=2,
#     relief="solid"
# )

# # POSICION DE LA IMAGEN
# label_imagen.place(x=700, y=90)

# # ===== FECHA =====

# label_fecha = tk.Label(
#     frame_datos,
#     text="FECHA DE INGRESO:",
#     bg="#f0f0f0",
#     font=("Arial", 11)
# )

# label_fecha.grid(row=0, column=0, padx=10, pady=5, sticky="e")

# fecha_sistema = datetime.now().strftime("%d/%m/%Y")

# entrada_fecha = tk.Entry(
#     frame_datos,
#     width=30,
#     font=("Arial", 11)
# )

# entrada_fecha.insert(0, fecha_sistema)
# entrada_fecha.config(state="readonly")

# entrada_fecha.grid(row=0, column=1, padx=10, pady=5)


# ===== ID =====

label_id = tk.Label(
    frame_datos,
    text="ID LIBRO:",
    bg="#f0f0f0",
    font=("Arial", 11)
)

label_id.grid(row=1, column=0, padx=10, pady=5, sticky="e")

entrada_id = tk.Entry(
    frame_datos,
    width=30,
    font=("Arial", 11)
)

entrada_id.grid(row=1, column=1, padx=10, pady=5)


# ===== NOMBRE =====

label_nombre = tk.Label(
    frame_datos,
    text="NOMBRE DEL LIBRO:",
    bg="#f0f0f0",
    font=("Arial", 11)
)

label_nombre.grid(row=2, column=0, padx=10, pady=5, sticky="e")

entrada_nombre = tk.Entry(
    frame_datos,
    width=30,
    font=("Arial", 11)
)

entrada_nombre.grid(row=2, column=1, padx=10, pady=5)


# ===== EDITORIAL =====

label_editorial = tk.Label(
    frame_datos,
    text="EDITORIAL:",
    bg="#f0f0f0",
    font=("Arial", 11)
)

label_editorial.grid(row=3, column=0, padx=10, pady=5, sticky="e")

entrada_editorial = tk.Entry(
    frame_datos,
    width=30,
    font=("Arial", 11)
)

entrada_editorial.grid(row=3, column=1, padx=10, pady=5)


# ===== AUTOR =====

label_autor = tk.Label(
    frame_datos,
    text="AUTOR:",
    bg="#f0f0f0",
    font=("Arial", 11)
)

label_autor.grid(row=4, column=0, padx=10, pady=5, sticky="e")

entrada_autor = tk.Entry(
    frame_datos,
    width=30,
    font=("Arial", 11)
)

entrada_autor.grid(row=4, column=1, padx=10, pady=5)


# ===== COPIAS =====

label_copias = tk.Label(
    frame_datos,
    text="NUMERO DE COPIAS:",
    bg="#f0f0f0",
    font=("Arial", 11)
)

label_copias.grid(row=5, column=0, padx=10, pady=5, sticky="e")

entrada_copias = tk.Entry(
    frame_datos,
    width=30,
    font=("Arial", 11)
)

entrada_copias.grid(row=5, column=1, padx=10, pady=5)


# ================= BOTONES =================

frame_opciones = tk.LabelFrame(
    ventana,
    text="OPCIONES",
    bg="#f0f0f0",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=10
)

frame_opciones.pack(pady=10)


btn_nuevo = tk.Button(
    frame_opciones,
    text="Nuevo",
    width=12,
    bg="#3498db",
    fg="white",
    font=("Arial", 10, "bold"),
    command=nuevo
)

btn_nuevo.grid(row=0, column=0, padx=10)


btn_editar = tk.Button(
    frame_opciones,
    text="Editar",
    width=12,
    bg="#f39c12",
    fg="white",
    font=("Arial", 10, "bold"),
    command=editar
)

btn_editar.grid(row=0, column=1, padx=10)


btn_guardar = tk.Button(
    frame_opciones,
    text="Guardar",
    width=12,
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    command=guardar
)

btn_guardar.grid(row=0, column=2, padx=10)


btn_eliminar = tk.Button(
    frame_opciones,
    text="Eliminar",
    width=12,
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold"),
    command=eliminar
)

btn_eliminar.grid(row=0, column=3, padx=10)


# ================= TABLA =================

frame_tabla = tk.Frame(
    ventana,
    bg="#f0f0f0"
)

frame_tabla.pack(pady=10)

tabla = ttk.Treeview(
    frame_tabla,
    columns=(
        "ID",
        "NOMBRE",
        "EDITORIAL",
        "AUTOR",
        "COPIAS",
        "FECHA"
    ),
    show="headings",
    height=6
)

tabla.heading("ID", text="Id Libro")
tabla.heading("NOMBRE", text="Nombre Libro")
tabla.heading("EDITORIAL", text="Editorial")
tabla.heading("AUTOR", text="Autor")
tabla.heading("COPIAS", text="Num. Copias")
tabla.heading("FECHA", text="Fecha Ingreso")

tabla.column("ID", width=100)
tabla.column("NOMBRE", width=200)
tabla.column("EDITORIAL", width=150)
tabla.column("AUTOR", width=150)
tabla.column("COPIAS", width=120)
tabla.column("FECHA", width=120)

tabla.pack()


# ================= BOTONES INFERIORES =================

frame_mostrar = tk.LabelFrame(
    ventana,
    text="OPCIONES FINALES",
    bg="#f0f0f0",
    font=("Arial", 10, "bold"),
    padx=10,
    pady=10
)

frame_mostrar.pack(side="bottom", pady=10)


boton_cancelar = tk.Button(
    frame_mostrar,
    text="CANCELAR",
    width=15,
    bg="#e67e22",
    fg="white",
    font=("Arial", 10, "bold"),
    command=cancelar
)

boton_cancelar.grid(row=0, column=0, padx=15)


boton_mostrar = tk.Button(
    frame_mostrar,
    text="MOSTRAR DATOS",
    width=18,
    bg="#3498db",
    fg="white",
    font=("Arial", 10, "bold")
)

boton_mostrar.grid(row=0, column=1, padx=15)


boton_salir = tk.Button(
    frame_mostrar,
    text="SALIR",
    width=15,
    bg="#2c3e50",
    fg="white",
    font=("Arial", 10, "bold"),
    command=salir
)

boton_salir.grid(row=0, column=2, padx=15)


# ================= EJECUTAR =================

ventana.mainloop()
###