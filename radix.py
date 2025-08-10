import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Radix:

  def __init__(self, root):
    self.lista = []
    self.listas_complejidad = []
    self.steps = 0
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
    sort_thread = threading.Thread(target=self.radix)
    sort_thread.start()

  def counting_b10(self, exp):
    lista_conteo = [0] * 10
    for i in self.lista:
      while self.pausado:
        time.sleep(0.1)
      indice = (i // exp) % 10
      lista_conteo[indice] += 1
      self.grafica(lista_conteo)
    for i in range(1, len(lista_conteo)):
      while self.pausado:
        time.sleep(0.1)
      lista_conteo[i] += lista_conteo[i - 1]
      self.grafica(lista_conteo)
    lista_salida = [None] * len(self.lista)
    for i in range(len(self.lista) - 1, -1, -1):
      while self.pausado:
        time.sleep(0.1)
      indice = (self.lista[i] // exp) % 10
      lista_salida[lista_conteo[indice] - 1] = self.lista[i]
      lista_conteo[indice] -= 1
      self.grafica(lista_salida)
    
    self.lista = lista_salida

  def radix(self):
    maximo = max(self.lista)
    exp = 1
    while maximo // exp > 0:
      while self.pausado:
        time.sleep(0.1)
      self.counting_b10(exp)
      exp *= 10
    return

  def counting_b10_simple(self, exp):
    lista_conteo = [0] * 10
    for i in self.lista:
      indice = (i // exp) % 10
      lista_conteo[indice] += 1
      self.steps += 1
    for i in range(1, len(lista_conteo)):
      lista_conteo[i] += lista_conteo[i - 1]
      self.steps += 1
    lista_salida = [None] * len(self.lista)
    for i in range(len(self.lista) - 1, -1, -1):
      indice = (self.lista[i] // exp) % 10
      lista_salida[lista_conteo[indice] - 1] = self.lista[i]
      lista_conteo[indice] -= 1
      self.steps += 1
  
    self.lista = lista_salida
  
  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    maximo = max(self.lista)
    exp = 1
    while maximo // exp > 0:
      self.counting_b10_simple(exp)
      exp *= 10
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