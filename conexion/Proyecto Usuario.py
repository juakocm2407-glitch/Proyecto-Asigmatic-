import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

def validar():
    tipo = tipo_usuario.get()
    if tipo == "Admin":
        nombre_admin = entry_admin_nombre.get().strip()
        pass_admin = entry_admin_pass.get().strip()
        if not nombre_admin or not pass_admin:
            messagebox.showerror("Error", "Nombre de admin y contraseña son obligatorios.")
            return
        abrir_panel_admin()
        return

    nombre = entry_nombre.get().strip()
    dni = entry_dni.get().strip()
    curso = entry_curso.get().strip()

    if not nombre or not dni:
        messagebox.showerror("Error", "Nombre y DNI son obligatorios.")
        return

    if tipo == "Alumno" and not curso:
        messagebox.showerror("Error", "El curso es obligatorio para alumnos.")
        return

    # Aquí puedes guardar los datos o enviarlos a una base de datos
    print(f"Tipo: {tipo}\nNombre: {nombre}\nDNI: {dni}\nCurso: {curso if tipo == 'Alumno' else 'N/A'}")
    root.destroy()  # Cierra la app solo si los datos son correctos


def cambiar_tipo(*args):
    tipo = tipo_usuario.get()
    if tipo == "Alumno":
        entry_curso.config(state="normal")
        # Oculta campos de admin
        label_admin_nombre.pack_forget()
        entry_admin_nombre.pack_forget()
        label_admin_pass.pack_forget()
        entry_admin_pass.pack_forget()
        # Muestra campos de alumno
        label_nombre.pack(pady=(15, 5))
        entry_nombre.pack(pady=5, ipadx=10, ipady=5)
        label_dni.pack(pady=(15, 5))
        entry_dni.pack(pady=5, ipadx=10, ipady=5)
        label_curso.pack(pady=(15, 5))
        entry_curso.pack(pady=5, ipadx=10, ipady=5)
    elif tipo == "Profesor":
        entry_curso.config(state="disabled")
        entry_curso.delete(0, tk.END)
        # Oculta campos de admin
        label_admin_nombre.pack_forget()
        entry_admin_nombre.pack_forget()
        label_admin_pass.pack_forget()
        entry_admin_pass.pack_forget()
        # Muestra campos de profesor
        label_nombre.pack(pady=(15, 5))
        entry_nombre.pack(pady=5, ipadx=10, ipady=5)
        label_dni.pack(pady=(15, 5))
        entry_dni.pack(pady=5, ipadx=10, ipady=5)
        label_curso.pack_forget()
        entry_curso.pack_forget()
    elif tipo == "Admin":
        # Oculta campos y títulos de alumno/profesor
        label_nombre.pack_forget()
        entry_nombre.pack_forget()
        label_dni.pack_forget()
        entry_dni.pack_forget()
        label_curso.pack_forget()
        entry_curso.pack_forget()
        # Muestra campos de admin
        label_admin_nombre.pack(pady=(15, 5))
        entry_admin_nombre.pack(pady=5, ipadx=10, ipady=5)
        label_admin_pass.pack(pady=(15, 5))
        entry_admin_pass.pack(pady=5, ipadx=10, ipady=5)

def bloquear_cierre():
    respuesta = messagebox.askyesno("Aviso", "Ingresa datos para cerrar")
    if respuesta:
        root.destroy()

def abrir_panel_admin():
    admin_win = tk.Toplevel(root)
    admin_win.title("Panel de Administración")
    admin_win.geometry("400x300")
    tk.Label(admin_win, text="Opciones de administración", font=("Arial", 14, "bold")).pack(pady=10)
    # Aquí puedes agregar botones para editar, eliminar o ver registros
    # Por ejemplo:

root = tk.Tk()
root.title("IPET 379")
root.geometry("450x730")
root.configure(bg="#a706a4")  # Fondo celeste claro

# Agregar icono a la ventana
icon_path = os.path.abspath("maquetacion/ipet379.ico") 
root.iconbitmap(icon_path)  # Asegúrate de tener el archivo .ico en la carpeta

root.protocol("WM_DELETE_WINDOW", bloquear_cierre)

# Mostrar imagen arriba de "Tipo de usuario"
imagen_original = Image.open("maquetacion/Asigmatic-removebg-preview.png")
imagen_redimensionada = imagen_original.resize((220, 220))
imagen_ipet = ImageTk.PhotoImage(imagen_redimensionada)
label_imagen = tk.Label(root, image=imagen_ipet, bg="#a706a4")
label_imagen.pack(pady=0)

# Frame para agrupar los campos (debe ir después de root)
frame = tk.Frame(root, bg="#f5faff", bd=0, relief="flat")
frame.pack(padx=30, pady=10, fill="both", expand=True)

tipo_usuario = tk.StringVar(value="Alumno")
tipo_usuario.trace("w", cambiar_tipo)

tk.Label(frame, text="👤 Tipo de usuario:", bg="#f5faff", font=("Arial", 13, "bold")).pack(pady=(10, 5))
opciones_tipo = tk.OptionMenu(frame, tipo_usuario, "Alumno", "Profesor", "Admin")
opciones_tipo.config(font=("Arial", 12), bg="#e3f2fd", bd=0, highlightthickness=0, relief="flat")
opciones_tipo.pack(pady=5, ipadx=10, ipady=2)

label_nombre = tk.Label(frame, text="📝 Nombre completo:", bg="#f5faff", font=("Arial", 13, "bold"))
entry_nombre = tk.Entry(frame, font=("Arial", 12), bd=1, relief="solid", bg="#ffffff", fg="#333333")

label_dni = tk.Label(frame, text="🆔 DNI:", bg="#f5faff", font=("Arial", 13, "bold"))
entry_dni = tk.Entry(frame, font=("Arial", 12), bd=1, relief="solid", bg="#ffffff", fg="#333333")

label_curso = tk.Label(frame, text="🏫 Curso (solo alumnos):", bg="#f5faff", font=("Arial", 13, "bold"))
entry_curso = tk.Entry(frame, font=("Arial", 12), bd=1, relief="solid", bg="#ffffff", fg="#333333")

label_admin_nombre = tk.Label(frame, text="👤 Nombre de admin:", bg="#f5faff", font=("Arial", 13, "bold"))
entry_admin_nombre = tk.Entry(frame, font=("Arial", 12), bd=1, relief="solid", bg="#ffffff", fg="#333333")

label_admin_pass = tk.Label(frame, text="🔒 Contraseña:", bg="#f5faff", font=("Arial", 13, "bold"))
entry_admin_pass = tk.Entry(frame, font=("Arial", 12), bd=1, relief="solid", bg="#ffffff", fg="#333333", show="*")

# Inicialmente muestra campos de alumno
label_nombre.pack(pady=(15, 5))
entry_nombre.pack(pady=5, ipadx=10, ipady=5)
label_dni.pack(pady=(15, 5))
entry_dni.pack(pady=5, ipadx=10, ipady=5)
label_curso.pack(pady=(15, 5))
entry_curso.pack(pady=5, ipadx=10, ipady=5)

tk.Button(frame, text="Ingresar", command=validar, bg="#a706a4", fg="white",
          font=("Arial", 13, "bold"), bd=0, relief="ridge", activebackground="#a706a4",
          cursor="hand2").pack(pady=30, ipadx=30, ipady=10)

database="asigmatic"

root.mainloop()