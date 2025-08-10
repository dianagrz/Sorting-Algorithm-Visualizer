import tkinter as tk
from PIL import Image, ImageTk
from complejidad import AnalisisComplejidad
import random
from counting import Counting
from bubble import Bubble
from heap import Heap
from insertion import Insertion
from merge import Merge
from quick import Quick
from radix import Radix
from selection import Selection
from shell import Shell
from tim import Tim


def lista(longitud):
  lista = random.sample(range(0, longitud), longitud)
  return lista


def graficador():
  graficador = tk.Toplevel()
  graficador.geometry("800x500")
  graficador.title("GRAFICADOR")
  graficador['bg'] = '#4dd5d0'

  labl = tk.Label(graficador,
                  text="GRAFICADOR",
                  font=('Impact', 30),
                  fg="#0b7bb2",
                  bg="#4dd5d0")
  labl.pack()

  labl2 = tk.Label(
      graficador,
      text=
      "Ingrese la longitud de la lista, la velocidad y el algoritmo de ordenamiento que desea utilizar",
      font=('Impact', 12),
      fg="#0b7bb2",
      bg="#4dd5d0")
  labl2.pack()

  labl3 = tk.Label(graficador,
                   text="Longitud:",
                   font=('Impact', 12),
                   fg="#0b7bb2",
                   bg="#4dd5d0")
  labl3.place(x=510, y=80)

  labl3 = tk.Label(graficador,
                   text="Velocidad:",
                   font=('Impact', 12),
                   fg="#0b7bb2",
                   bg="#4dd5d0")
  labl3.place(x=250, y=80)

  scala = tk.Scale(graficador,
                   activebackground="#4dd5d0",
                   from_=10,
                   to=1000,
                   bd=3,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   orient="horizontal")
  scala.place(x=490, y=100)

  scala2 = tk.Scale(graficador,
                    activebackground="#4dd5d0",
                    from_=0,
                    to=10,
                    bd=3,
                    fg="#4dd5d0",
                    bg="#0b7bb2",
                    orient="horizontal")
  scala2.place(x=235, y=100)

  btn1 = tk.Button(graficador,
                   text="BUBBLE",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(1))
  btn1.place(x=100, y=180)

  btn2 = tk.Button(graficador,
                   text="COUNTING",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(2))
  btn2.place(x=355, y=180)

  btn3 = tk.Button(graficador,
                   text="HEAP",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(3))
  btn3.place(x=600, y=180)

  btn4 = tk.Button(graficador,
                   text="INSERTION",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(4))
  btn4.place(x=100, y=260)

  btn5 = tk.Button(graficador,
                   text="MERGE",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(5))
  btn5.place(x=355, y=260)

  btn6 = tk.Button(graficador,
                   text="QUICK",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(6))
  btn6.place(x=600, y=260)

  btn7 = tk.Button(graficador,
                   text="RADIX",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(7))
  btn7.place(x=100, y=340)

  btn8 = tk.Button(graficador,
                   text="SHELL",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(8))
  btn8.place(x=355, y=340)

  btn9 = tk.Button(graficador,
                   text="TIM",
                   font=('Impact', 20),
                   width=9,
                   fg="#4dd5d0",
                   bg="#0b7bb2",
                   command=lambda: run_sort(9))
  btn9.place(x=600, y=340)

  btn10 = tk.Button(graficador,
                    text="SELECTION",
                    font=('Impact', 20),
                    width=9,
                    fg="#4dd5d0",
                    bg="#0b7bb2",
                    command=lambda: run_sort(10))
  btn10.place(x=355, y=420)

  def run_sort(opcion):
    ventanaGrafica = tk.Toplevel()
    ventanaGrafica.geometry("800x500")
    ventanaGrafica.title("CORRIENDO ALGORITMO")
    ventanaGrafica['bg'] = '#0b7bb2'

    if opcion == 1:
      algoritmo = Bubble(ventanaGrafica)
    elif opcion == 2:
      algoritmo = Counting(ventanaGrafica)
    elif opcion == 3:
      algoritmo = Heap(ventanaGrafica)
    elif opcion == 4:
      algoritmo = Insertion(ventanaGrafica)
    elif opcion == 5:
      algoritmo = Merge(ventanaGrafica)
    elif opcion == 6:
      algoritmo = Quick(ventanaGrafica)
    elif opcion == 7:
      algoritmo = Radix(ventanaGrafica)
    elif opcion == 8:
      algoritmo = Shell(ventanaGrafica)
    elif opcion == 9:
      algoritmo = Tim(ventanaGrafica)
    else:
      algoritmo = Selection(ventanaGrafica)

    algoritmo.insertar_sample(lista(scala.get()))
    algoritmo.cambiar_vel(scala2.get())
    grafica = algoritmo.widget.get_tk_widget()
    grafica.place(x=200, y=50)

    btn1 = tk.Button(ventanaGrafica,
                     text="PAUSA",
                     font=('Impact', 12),
                     width=9,
                     fg="#0b7bb2",
                     bg="#4dd5d0",
                     command=algoritmo.pausa)
    btn1.place(x=225, y=10)
    btn2 = tk.Button(ventanaGrafica,
                     text="INICIAR ORDENAMIENTO",
                     font=('Impact', 12),
                     width=20,
                     fg="#0b7bb2",
                     bg="#4dd5d0",
                     command=algoritmo.sort)
    btn2.place(x=450, y=10)

def complejidad():
  complejidad = tk.Toplevel()
  complejidad.geometry("800x500")
  complejidad.title("COMPLEJIDAD")
  complejidad['bg'] = '#0b7bb2'

  labl = tk.Label(complejidad,
                  text="COMPLEJIDAD",
                  font=('Impact', 30),
                  fg="#4dd5d0",
                  bg="#0b7bb2")
  labl.pack()

  labl2 = tk.Label(
      complejidad,
      text=
      "Seleccione el algoritmo para ver su complejidad",
      font=('Impact', 12),
      fg="#4dd5d0",
      bg="#0b7bb2")
  labl2.pack()

  btn1 = tk.Button(complejidad,
                   text="BUBBLE",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(1))
  btn1.place(x=100, y=180)

  btn2 = tk.Button(complejidad,
                   text="COUNTING",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(2))
  btn2.place(x=355, y=180)

  btn3 = tk.Button(complejidad,
                   text="HEAP",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(3))
  btn3.place(x=600, y=180)

  btn4 = tk.Button(complejidad,
                   text="INSERTION",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(4))
  btn4.place(x=100, y=260)

  btn5 = tk.Button(complejidad,
                   text="MERGE",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(5))
  btn5.place(x=355, y=260)

  btn6 = tk.Button(complejidad,
                   text="QUICK",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(6))
  btn6.place(x=600, y=260)

  btn7 = tk.Button(complejidad,
                   text="RADIX",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(7))
  btn7.place(x=100, y=340)

  btn8 = tk.Button(complejidad,
                   text="SHELL",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(8))
  btn8.place(x=355, y=340)

  btn9 = tk.Button(complejidad,
                   text="TIM",
                   font=('Impact', 20),
                   width=9,
                   fg="#0b7bb2",
                   bg="#4dd5d0",
                   command=lambda: run_sort(9))
  btn9.place(x=600, y=340)

  btn10 = tk.Button(complejidad,
                    text="SELECTION",
                    font=('Impact', 20),
                    width=9,
                    fg="#0b7bb2",
                    bg="#4dd5d0",
                    command=lambda: run_sort(10))
  btn10.place(x=355, y=420)

  def run_sort(opcion):
    ventanaComplejidad = tk.Toplevel()
    ventanaComplejidad.geometry("800x500")
    ventanaComplejidad.title("CORRIENDO ALGORITMO")
    ventanaComplejidad['bg'] = '#0b7bb2'

    analisis = AnalisisComplejidad(ventanaComplejidad)

    def aleatorios():
      steps_text.set("Steps: 0")
      time_text.set("Time: 0")
      if analisis.listas == [] or analisis.orden == False:
          analisis.aleatorio()
      analisis.complejidad(opcion)
      steps_text.set("Steps: " + str(analisis.steps))
      time_text.set("Tiempo: " + str(analisis.time))

    def invertir():
      steps_text.set("Steps: 0")
      time_text.set("Time: 0")
      if analisis.listas == [] or analisis.orden == True:
          analisis.reversa()
      analisis.complejidad(opcion)
      steps_text.set("Steps: " + str(analisis.steps))
      time_text.set("Tiempo: " + str(analisis.time))
      ventanaComplejidad.update()
    
    if opcion == 1:
      grafica = analisis.w_bubble
    elif opcion == 2:
      grafica = analisis.w_counting
    elif opcion == 3:
      grafica = analisis.w_heap
    elif opcion == 4:
      grafica = analisis.w_insertion
    elif opcion == 5:
      grafica = analisis.w_merge
    elif opcion == 6:
      grafica = analisis.w_quick
    elif opcion == 7:
      grafica = analisis.w_radix
    elif opcion == 8:
      grafica = analisis.w_selection
    elif opcion == 9:
      grafica = analisis.w_shell
    else:
      grafica = analisis.w_tim

    grafica.pack()

    btn = tk.Button(ventanaComplejidad,
                    text="ALEATORIOS",
                    font=('Impact', 15),
                    fg="#0b7bb2",
                    bg="#4dd5d0",
                    command=aleatorios)
    btn.place(x=225, y=10)

    btn = tk.Button(ventanaComplejidad,
                    text="REVERSO",
                    font=('Impact', 15),
                    fg="#0b7bb2",
                    bg="#4dd5d0",
                    command=invertir)
    btn.place(x=450, y=10)

  steps_text = tk.StringVar()
  
  time_text = tk.StringVar()
  
  labl1 = tk.Label(
      ventanaComplejidad,
      textvariable=steps_text,
      font=('Impact', 12),
      fg="#4dd5d0",
      bg="#0b7bb2")
  labl1.place(x=10, y=30)
  
  labl2 = tk.Label(
      ventanaComplejidad,
      textvariable=time_text,
      font=('Impact', 12),
      fg="#4dd5d0",
      bg="#0b7bb2")
  labl2.place(x=10, y=60)

ventana = tk.Tk()

ventana.geometry("800x500")
ventana.title("MENU PRINCIPAL")

imagen_fondo = Image.open("fondo.gif")
imagen_fondo = ImageTk.PhotoImage(imagen_fondo)

fondo_label = tk.Label(ventana, image=imagen_fondo)
fondo_label.place(x=0, y=0, relwidth=1, relheight=1)

label = tk.Label(ventana,
                 text="ALGORITMOS",
                 font=('Impact', 50),
                 fg="#0b7bb2",
                 bg="#4dd5d0")
label.pack()

label = tk.Label(ventana,
                 text="DE",
                 font=('Impact', 20),
                 fg="#0b7bb2",
                 bg="#4dd5d0")
label.pack()

label = tk.Label(ventana,
                 text="ORDENAMIENTO",
                 font=('Impact', 50),
                 fg="#0b7bb2",
                 bg="#4dd5d0")
label.pack()

label = tk.Label(ventana,
                 text="FERNANDO WEISS IBARRA y DIANA LAURA GARZA DE LA RIVA",
                 font=('Impact', 15),
                 fg="#0b7bb2",
                 bg="#4dd5d0")
label.pack()

btn = tk.Button(ventana,
                text="GRAFICADOR",
                font=('Impact', 15),
                fg="#0b7bb2",
                bg="#4dd5d0",
                command=lambda: graficador())
btn.place(x=225, y=350)

btn = tk.Button(ventana,
                text="COMPLEJIDAD",
                font=('Impact', 15),
                fg="#0b7bb2",
                bg="#4dd5d0",
                command=lambda: complejidad())
btn.place(x=450, y=350)

ventana.mainloop()