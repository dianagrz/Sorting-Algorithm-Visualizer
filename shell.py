import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Shell:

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
    sort_thread = threading.Thread(target=self.shell)
    sort_thread.start()

  def shell(self):
    h = 1
    while h < len(self.lista) / 3:
      h = h * 3 + 1
    while h > 0:
      while self.pausado:
        time.sleep(0.1)
      for i in range(h, len(self.lista)):
        while self.pausado:
          time.sleep(0.1)
        tempo = self.lista[i]
        j = i
        while j >= h and self.lista[j - h] > tempo:
          while self.pausado:
            time.sleep(0.1)
          self.lista[j] = self.lista[j - h]
          self.grafica()
          j -= h
        self.lista[j] = tempo
        self.grafica()
      h = int((h - 1) / 3)
    return self.lista

  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    h = 1
    while h < len(self.lista) / 3:
      h = h * 3 + 1
  
    while h > 0:
      for i in range(h, len(self.lista)):
        tempo = self.lista[i]
        j = i
        while j >= h and self.lista[j - h] > tempo:
          self.steps += 1
          self.lista[j] = self.lista[j - h]
          j -= h
        self.lista[j] = tempo
        self.steps += 1
      h = int((h - 1) / 3)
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