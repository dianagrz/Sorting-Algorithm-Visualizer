import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Counting:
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
    self.widget = FigureCanvasTkAgg(self.fig, master=self.root)

  def insertar_sample(self, lista):
    self.steps = 0
    self.lista = []
    for i in lista:
      self.lista.append(i)

  def grafica(self, lista):
    self.ax.clear()
    self.ax.bar(range(len(lista)), lista)
    self.widget.draw()
    self.root.update()
    time.sleep(self.vel)

  def cambiar_vel(self, nueva_vel):
    self.vel = 1.01 - (nueva_vel) / 10

  def pausa(self):
    self.pausado = not self.pausado

  def sort(self):
    self.paused = False
    sort_thread = threading.Thread(target=self.counting)
    sort_thread.start()

  def counting(self):
    maximo = max(self.lista)
    lista_conteo = [0] * (maximo + 1)
    for i in self.lista:
      while self.pausado:
        time.sleep(0.1)
      lista_conteo[i] += 1
      self.grafica(lista_conteo)
    for i in range(1, len(lista_conteo)):
      while self.pausado:
        time.sleep(0.1)
      lista_conteo[i] += lista_conteo[i - 1]
      self.grafica(lista_conteo)
    lista_salida = [None] * len(self.lista)
    for i in range(len(self.lista)):
      while self.pausado:
        time.sleep(0.1)
      lista_salida[lista_conteo[self.lista[i]] - 1] = self.lista[i]
      lista_conteo[self.lista[i]] -= 1
      self.grafica(lista_salida)
    self.lista = lista_salida
    return self.lista

  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    maximo = max(self.lista)
    lista_conteo = [0] * (maximo + 1)
    for i in self.lista:
      self.steps += 1
      lista_conteo[i] += 1
    for i in range(1, len(lista_conteo)):
      self.steps += 1
      lista_conteo[i] += lista_conteo[i - 1]
    lista_salida = [None] * len(self.lista)
    for i in range(len(self.lista)):
      self.steps += 1
      lista_salida[lista_conteo[self.lista[i]] - 1] = self.lista[i]
      lista_conteo[self.lista[i]] -= 1
    self.lista = lista_salida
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