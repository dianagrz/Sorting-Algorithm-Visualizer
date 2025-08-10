import matplotlib.pyplot as plt
import time
import threading
import random
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Merge:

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
    sort_thread = threading.Thread(target=self.full_merge)
    sort_thread.start()
    
  def merge(self, lista, izq, der):
    i = j = k = 0
    while i < len(izq) and j < len(der):
      while self.pausado:
        time.sleep(0.1)
      if izq[i] < der[j]:
        lista[k] = izq[i]
        self.grafica()
        i += 1
      else:
        lista[k] = der[j]
        self.grafica()
        j += 1
      k += 1
    while i < len(izq):
      while self.pausado:
        time.sleep(0.1)
      lista[k] = izq[i]
      self.grafica()
      i += 1
      k += 1
    while j < len(der):
      while self.pausado:
        time.sleep(0.1)
      lista[k] = der[j]
      self.grafica()
      j += 1
      k += 1

  def mergeSort(self, lista):
    if len(lista) > 1:
      mid = len(lista) // 2
      izq = lista[:mid]
      der = lista[mid:]
      self.mergeSort(izq)
      self.mergeSort(der)
      self.merge(lista, izq, der)
    else:
      return self.lista

  def full_merge(self):
    return self.mergeSort(self.lista)

  def merge_simple(self, lista, izq, der):
    i = j = k = 0
    while i < len(izq) and j < len(der):
      self.steps += 1
      if izq[i] < der[j]:
        lista[k] = izq[i]
        i += 1
      else:
        lista[k] = der[j]
        j += 1
      k += 1
    while i < len(izq):
      self.steps += 1
      lista[k] = izq[i]
      i += 1
      k += 1
    while j < len(der):
      self.steps += 1
      lista[k] = der[j]
      j += 1
      k += 1
  
  def mergeSort_simple(self, lista):
    if len(lista) > 1:
      mid = len(lista) // 2
      izq = lista[:mid]
      der = lista[mid:]
      self.mergeSort_simple(izq)
      self.mergeSort_simple(der)
      self.merge_simple(lista, izq, der)
    else:
      return self.lista
  
  def sort_simple(self):
    self.steps = 0
    self.t = time.time() 
    self.mergeSort_simple(self.lista)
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