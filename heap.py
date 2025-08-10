import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class Heap:

  def __init__(self, root):
    self.lista = []
    self.listas_complejidad = []
    self.steps = 0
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
    sort_thread = threading.Thread(target=self.heap)
    sort_thread.start()

  def heapify(self, n, i):
    h_izq = 2 * i + 1
    h_der = 2 * i + 2

    if h_izq < n and self.lista[i] < self.lista[h_izq]:
      mayor = h_izq
    else:
      mayor = i
    if h_der < n and self.lista[mayor] < self.lista[h_der]:
      mayor = h_der
    if mayor != i:
      self.lista[i], self.lista[mayor] = self.lista[mayor], self.lista[i]
      self.grafica()
      self.heapify(n, mayor)
    else:
      return

  def heap(self):
    n = len(self.lista)
    for i in range(n // 2 - 1, -1, -1):
      while self.pausado:
        time.sleep(0.1)
      self.heapify(n, i)
    for i in range(n - 1, 0, -1):
      while self.pausado:
        time.sleep(0.1)
      self.lista[0], self.lista[i] = self.lista[i], self.lista[0]
      self.grafica()
      self.heapify(i, 0)
    return self.lista

  def heapify_simple(self, n, i):
    h_izq = 2 * i + 1
    h_der = 2 * i + 2

    self.steps += 1
    if h_izq < n and self.lista[i] < self.lista[h_izq]:
      mayor = h_izq
    else:
      mayor = i
    
    if h_der < n and self.lista[mayor] < self.lista[h_der]:
      mayor = h_der
      self.steps += 1
    
    if mayor != i:
      self.lista[i], self.lista[mayor] = self.lista[mayor], self.lista[i]
      self.heapify_simple(n, mayor)
      self.steps += 1
    else:
      return

  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    n = len(self.lista)
    for i in range(n // 2 - 1, -1, -1):
      self.heapify_simple(n, i)
    for i in range(n - 1, 0, -1):
      self.lista[0], self.lista[i] = self.lista[i], self.lista[0]
      self.heapify_simple(i, 0)
    self.time = time.time() - 0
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