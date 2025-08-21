from tkinter import *
from tkinter import messagebox

# -----------------------------
# ventana principal de la app
# -----------------------------

ventana_principal = Tk()
ventana_principal.title("APP PERSONAL ARCHILA")
ventana_principal.geometry("650x650")
ventana_principal.resizable(False, False)
ventana_principal.config(bg="white")

# --------------------------------
# frame entrada datos
# --------------------------------
frame_entrada = Frame(ventana_principal)
frame_entrada.config(bg="white", width=630, height=180)
frame_entrada.place(x=10, y=10)

titulo = Label(frame_entrada, text="Samyr Alejandro Archila")
titulo.config(bg="white", fg="red", font=("Helvetica", 25))
titulo.place(x=230, y=30)

titulo2 = Label(frame_entrada, text= "MI APP PERSONAL.")
titulo2.config(bg="white", fg="black", font=("Verdana", 14))
titulo2.place(x=333, y=80)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

# Imagenes de las Opciones

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

bt_nacimiento = PhotoImage(file="img/nacimiento.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=30)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

logo = PhotoImage(file="img/samyr.png")
lb_logo = Label(frame_entrada, image=logo, bg="white")
lb_logo.place(x=50, y=10)

# --------------------------------
# frame botoncitos 1
# --------------------------------
frame_botones1 = Frame(ventana_principal)
frame_botones1.config(bg="white", width=630, height=180)
frame_botones1.place(x=10, y=200)

# --------------------------------
# frame botoncitos 2
# --------------------------------
frame_botones2 = Frame(ventana_principal)
frame_botones2.config(bg="white", width=630, height=245)
frame_botones2.place(x=10, y=390)

# --------------------------------
# funciones para abrir ventanas
# --------------------------------

def abrir_ventana1():
    v1 = Toplevel()
    v1.title("Nacimiento")
    v1.geometry("400x300")
    v1.config(bg="lightBlue")

def abrir_ventana2():
    v2 = Toplevel()
    v2.title("Datos Medicos")
    v2.geometry("400x300")
    v2.config(bg="lightBlue")

def abrir_ventana3():
    v3 = Toplevel()
    v3.title("Informacion Familiar")
    v3.geometry("400x300")
    v3.config(bg="lightBlue")

def abrir_ventana4():
    v4 = Toplevel()
    v4.title("Informacion Educativa")
    v4.geometry("400x300")
    v4.config(bg="lightBlue")

def abrir_ventana5():
    v5 = Toplevel()
    v5.title("Amigos")
    v5.geometry("400x300")
    v5.config(bg="lightBlue")

def abrir_ventana6():
    v6 = Toplevel()
    v6.title("Hobbies")
    v6.geometry("400x300")
    v6.config(bg="lightBlue")

def abrir_ventana7():
    v7 = Toplevel()
    v7.title("Horario semanal")
    v7.geometry("400x300")
    v7.config(bg="lightBlue")

def abrir_ventana8():
    v8 = Toplevel()
    v8.title("Estrategias del icfes")
    v8.geometry("400x300")
    v8.config(bg="lightBlue")

def abrir_ventana9():
    v9 = Toplevel()
    v9.title("Proyecto de vida")
    v9.geometry("400x300")
    v9.config(bg="lightBlue")

def abrir_ventana10():
    v10 = Toplevel()
    v10.title("Tema libre")
    v10.geometry("400x300")
    v10.config(bg="lightBlue")

# --------------------------------
# Botones en frame 1
# --------------------------------

btn1 = Button(frame_botones1, text="Nacimiento", command=abrir_ventana1)
btn1.place(x=20, y=90, width=100, height=30)

btn2 = Button(frame_botones1, text="Datos Medicos", command=abrir_ventana2)
btn2.place(x=140, y=90, width=100, height=30)

btn3 = Button(frame_botones1, text="Familia", command=abrir_ventana3)
btn3.place(x=260, y=90, width=100, height=30)

btn4 = Button(frame_botones1, text="Educacion", command=abrir_ventana4)
btn4.place(x=380, y=90, width=100, height=30)

btn5 = Button(frame_botones1, text="Amigos", command=abrir_ventana5)
btn5.place(x=500, y=90, width=100, height=30)

# --------------------------------
# Botones en frame 2
# --------------------------------

btn6 = Button(frame_botones2, text="Hobbies", command=abrir_ventana6)
btn6.place(x=20, y=120, width=100, height=30)

btn7 = Button(frame_botones2, text="Horario", command=abrir_ventana7)
btn7.place(x=140, y=120, width=100, height=30)

btn8 = Button(frame_botones2, text="Icfes", command=abrir_ventana8)
btn8.place(x=260, y=120, width=100, height=30)

btn9 = Button(frame_botones2, text="Proyecto", command=abrir_ventana9)
btn9.place(x=380, y=120, width=100, height=30)

btn10 = Button(frame_botones2, text="Libre", command=abrir_ventana10)
btn10.place(x=500, y=120, width=100, height=30)

ventana_principal.mainloop()











































































