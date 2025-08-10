import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Quick:

  def __init__(self, root):
    self.lista = []
    self.listas_complejidad = []
    self.steps = 0
    self.lista_steps = []
    self.vel = 1
    self.pausado = False
    self.t = 0
    self.root = root
    self.fig, self.ax = plt.subplots()
    self.widget = FigureCanvasTkAgg(self.fig, master = self.root)

  def insertar_sample(self, lista):
    self.steps = 0
    self.lista = []
    for i in lista:
      self.lista.append(i)
    
  def grafica(self):
    self.ax.clear()
    self.ax.bar(range(len(self.lista)), self.lista)
    self.widget.draw()
    self.root.update()
    time.sleep(self.vel)

  def cambiar_vel(self, nueva_vel):
    self.vel = 1.01 - (nueva_vel) / 10

  def pausa(self):
    self.pausado = not self.pausado

  def sort(self):
    self.paused = False
    sort_thread = threading.Thread(target=self.quick)
    sort_thread.start()
    
  def partition(self, izq, der, pivote):
    i = izq - 1
    for j in range(izq, der):
      while self.pausado:
        time.sleep(0.1)
      if self.lista[j] < pivote:
        i += 1
        self.lista[i], self.lista[j] = self.lista[j], self.lista[i]
        self.grafica()
    i += 1
    self.lista[i], self.lista[der] = self.lista[der], self.lista[i]
    self.grafica()
    return i

  def quick_sort(self, izq, der):
    if izq >= der:
      return
    else:
      pivote = self.lista[der]
      particion = self.partition(izq, der, pivote)
      self.quick_sort(izq, particion - 1)
      self.quick_sort(particion + 1, der)
      return

  def quick(self):
    self.quick_sort(0, len(self.lista) - 1)
    return self.lista

  def partition_simple(self, izq, der, pivote):
    i = izq - 1
    for j in range(izq, der):
      if self.lista[j] < pivote:
        self.steps += 1
        i += 1
        self.lista[i], self.lista[j] = self.lista[j], self.lista[i]
    i += 1
    self.lista[i], self.lista[der] = self.lista[der], self.lista[i]
    steps+= 1
    return i
  
  def quick_sort_simple(self, izq, der):
    if izq >= der:
      return
    else:
      pivote = self.lista[der]
      particion = self.partition_simple(izq, der, pivote)
      self.quick_sort_simple(izq, particion - 1)
      self.quick_sort_simple(particion + 1, der)
      return
  
  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    self.quick_sort_simple(0, len(self.lista) - 1)
    self.t = time.time() - self.t
    return
  
  def complejidad(self):
    steps = []
    for i in self.listas_complejidad:
        self.insertar_sample(i)
        self.sort_simple()
        steps.append(self.steps)
        self.ax.clear()
        self.ax.plot(range(0, len(steps)*10, 10), steps)
        self.widget.draw()
        self.root.update()