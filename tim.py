import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Tim:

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
    sort_thread = threading.Thread(target=self.tim)
    sort_thread.start()

  def run_size(self):
    n = len(self.lista)
    r = 0
    while n < 8:
      if n % 2 == 1:
        r = 1
        n //= 2
    return n + r

  def insertion(self, l, r):
    for i in range(l + 1, r + 1):
      while self.pausado:
        time.sleep(0.1)
      j = i
      while j > l and self.lista[j] < self.lista[j - 1]:
        while self.pausado:
          time.sleep(0.1)
        self.lista[j], self.lista[j - 1] = self.lista[j - 1], self.lista[j]
        self.grafica()
        j -= 1

  def merge(self, l, m, r):
    len1, len2 = m - l + 1, r - m
    left, right = [], []
    for i in range(0, len1):
      left.append(self.lista[l + i])
    for i in range(0, len2):
      right.append(self.lista[m + 1 + i])

    i, j, k = 0, 0, l
    while i < len1 and j < len2:
      while self.pausado:
        time.sleep(0.1)
      if left[i] <= right[j]:
        self.lista[k] = left[i]
        self.grafica()
        i += 1
      else:
        self.lista[k] = right[j]
        self.grafica()
        j += 1
      k += 1
    while i < len1:
      while self.pausado:
        time.sleep(0.1)
      self.lista[k] = left[i]
      self.grafica()
      k += 1
      i += 1
    while j < len2:
      while self.pausado:
        time.sleep(0.1)
      self.lista[k] = right[j]
      self.grafica()
      k += 1
      j += 1

  def tim(self):
    self.steps = 0
    n = len(self.lista)
    min_run = self.run_size()

    for ini in range(0, n, min_run):
      fin = min(ini + min_run - 1, n - 1)
      self.insertion(ini, fin)

    size = min_run
    while size < n:
      for izq in range(0, n, 2 * size):
        mid = min(n - 1, izq + size - 1)
        der = min((izq + 2 * size - 1), (n - 1))
        if mid < der:
          self.merge(izq, mid, der)
      size *= 2
    return self.lista

  def insertion_simple(self, l, r):
    for i in range(l + 1, r + 1):
      j = i
      while j > l and self.lista[j] < self.lista[j - 1]:
        self.lista[j], self.lista[j - 1] = self.lista[j - 1], self.lista[j]
        self.steps += 1
        j -= 1
  
  def merge_simple(self, l, m, r):
    len1, len2 = m - l + 1, r - m
    left, right = [], []
    for i in range(0, len1):
      left.append(self.lista[l + i])
    for i in range(0, len2):
      right.append(self.lista[m + 1 + i])
  
    i, j, k = 0, 0, l
    while i < len1 and j < len2:
      self.steps += 1
      if left[i] <= right[j]:
        self.lista[k] = left[i]
        i += 1
      else:
        self.lista[k] = right[j]
        j += 1
      k += 1
    while i < len1:
      self.lista[k] = left[i]
      self.steps += 1
      k += 1
      i += 1
    while j < len2:
      self.lista[k] = right[j]
      self.steps += 1
      k += 1
      j += 1
  
  def sort_simple(self):
    self.steps = 0
    self.t = time.time()
    n = len(self.lista)
    min_run = self.run_size()
  
    for ini in range(0, n, min_run):
      fin = min(ini + min_run - 1, n - 1)
      self.insertion_simple(ini, fin)
  
    size = min_run
    while size < n:
      for izq in range(0, n, 2 * size):
        mid = min(n - 1, izq + size - 1)
        der = min((izq + 2 * size - 1), (n - 1))
        if mid < der:
          self.merge_simple(izq, mid, der)
      size *= 2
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