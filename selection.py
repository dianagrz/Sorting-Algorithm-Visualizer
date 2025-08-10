import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Selection:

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
    sort_thread = threading.Thread(target=self.selection)
    sort_thread.start()

  def selection(self):
    for i in range(len(self.lista) - 1):
      while self.pausado:
        time.sleep(0.1)
      minimo = i
      for j in range(i + 1, len(self.lista)):
        while self.pausado:
          time.sleep(0.1)
        if (self.lista[j] < self.lista[minimo]):
          minimo = j
      self.lista[minimo], self.lista[i] = self.lista[i], self.lista[minimo]
      self.grafica()
    return self.lista

  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    for i in range(len(self.lista) - 1):
      minimo = i
      for j in range(i + 1, len(self.lista)):
        if (self.lista[j] < self.lista[minimo]):
          minimo = j
          self.steps += 1
      self.lista[minimo], self.lista[i] = self.lista[i], self.lista[minimo]
      self.steps += 1
    self.t = time.time() - self.t
    return self.lista
  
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