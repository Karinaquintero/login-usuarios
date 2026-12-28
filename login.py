import tkinter as tk
import sqlite3
from tkinter import messagebox, simpledialog
from tkinter import ttk
ventana = tk.Tk()
ventana.title("Iniciar sesion")
ventana.geometry("360x420")
ventana.configure(bg="#1e1e2e")

tk.Label(ventana, text="Bienvenida", font=("Arial", 22, "bold"), fg="white", bg="#1e1e2e").pack(pady=30)

tk.Label(ventana, text="Email", fg="white", bg="#1e1e2e").pack()
email_entry = tk.Entry(ventana, width=30)
email_entry.pack(pady=5)

tk.Label(ventana, text="Contrasena", fg="white", bg="#1e1e2e").pack(pady=(15, 0))
pass_entry = tk.Entry(ventana, width=30, show="*")
pass_entry.pack(pady=5)

def ingresar():
    email = email_entry.get()
    password = pass_entry.get()
    con = sqlite3.connect("example.db")
    cur = con.cursor()
    
    
    cur.execute("SELECT * FROM users WHERE email = ? AND password = ?", (email, password))
    usuario = cur.fetchone()
    con.close()
    if usuario:
        messagebox.showinfo("Hola", f"Bienvenida {usuario[1]}")
    else:
        messagebox.showerror("Error", "Email o contrasena incorrectos")

def ver_datos():
    clave = simpledialog.askstring("Clave", "Escribe la clave:", show="*")
    if clave != "Admi123":
       messagebox.showerror("Error", "Clave incorrecta")
       return
    con = sqlite3.connect("example.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM users")
    datos = cur.fetchall()
    con.close()
    pantalla = tk.Toplevel(ventana)
    pantalla.title("Datos ingresados")
    tabla = ttk.Treeview(pantalla, columns=("id", "nombre", "edad", "email"), show="headings")
    tabla.heading("id", text="ID")
    tabla.heading("nombre", text="Nombre")
    tabla.heading("edad", text="Edad")
    tabla.heading("email", text="Email")
    tabla.column("id", width=40)
    tabla.column("nombre", width=140)
    tabla.column("edad", width=60)
    tabla.column("email", width=220)
    tabla.pack(padx=10, pady=10)
    for fila in datos:
       tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3])) 
def agregar_usuario():
    nombre_nuevo = simpledialog.askstring("Nuevo usuario", "Nombre:")
    edad_nueva = simpledialog.askinteger("Nuevo usuario", "Edad:")
    email_nuevo = simpledialog.askstring("Nuevo usuario", "Email:")
    clave_nueva = simpledialog.askstring("Nuevo usuario", "Contrasena:", show="*")
    con = sqlite3.connect("example.db")
    cur = con.cursor()
    cur.execute("INSERT INTO users VALUES (NULL, ?, ?, ?, ?)", (nombre_nuevo, edad_nueva, email_nuevo, clave_nueva))
    con.commit()
    con.close()
    messagebox.showinfo("Listo", "Usuario agregado")
tk.Button(ventana, text="Ingresar", bg="#7c3aed", fg="white", width=25, command=ingresar).pack(pady=25)
tk.Button(ventana, text="Ver datos", command=ver_datos).pack(pady=5)
tk.Button(ventana, text="Agregar usuario", command=agregar_usuario).pack(pady=5)
ventana.mainloop()