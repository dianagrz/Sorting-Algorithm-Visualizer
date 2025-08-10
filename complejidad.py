from bubble import Bubble
from counting import Counting
from heap import Heap
from insertion import Insertion
from merge import Merge
from quick import Quick
from radix import Radix
from selection import Selection
from shell import Shell
from tim import Tim
import random


class AnalisisComplejidad:

  def __init__(self, complejidad):
    self.listas = []
    self.steps = 0
    self.time = 0
    self.orden = True

    self.c_bubble = Bubble(complejidad)
    self.w_bubble = self.c_bubble.widget.get_tk_widget()
    self.c_counting = Counting(complejidad)
    self.w_counting = self.c_counting.widget.get_tk_widget()
    self.c_heap = Heap(complejidad)
    self.w_heap = self.c_heap.widget.get_tk_widget()
    self.c_insertion = Insertion(complejidad)
    self.w_insertion = self.c_insertion.widget.get_tk_widget()
    self.c_merge = Merge(complejidad)
    self.w_merge = self.c_merge.widget.get_tk_widget()
    self.c_quick = Quick(complejidad)
    self.w_quick = self.c_quick.widget.get_tk_widget()
    self.c_radix = Radix(complejidad)
    self.w_radix = self.c_radix.widget.get_tk_widget()
    self.c_selection = Selection(complejidad)
    self.w_selection = self.c_selection.widget.get_tk_widget()
    self.c_shell = Shell(complejidad)
    self.w_shell = self.c_shell.widget.get_tk_widget()
    self.c_tim = Tim(complejidad)
    self.w_tim = self.c_tim.widget.get_tk_widget()

    self.algoritmos = [
        self.c_bubble, self.c_counting, self.c_heap, self.c_insertion,
        self.c_merge, self.c_quick, self.c_radix, self.c_selection,
        self.c_shell, self.c_tim
    ]

  def reversa(self):
    self.orden = False
    self.listas = []
    for i in range(1, 2001, 10):
      lista = []
      for j in range(i, -1, -1):
        lista.append(j)
      self.listas.append(lista)

  def aleatorio(self):
    self.orden = True
    self.listas = []
    for i in range(1, 2001, 10):
      lista = random.sample(range(0, i), i)
      self.listas.append(lista)

  def complejidad(self, opcion):
    if opcion == 1:
      for i in self.listas:
        self.c_bubble.listas_complejidad.append(i)
      self.c_bubble.complejidad()
      self.steps = self.c_bubble.steps
      self.time = self.c_bubble.t
    elif opcion == 2:
      for i in self.listas:
        self.c_counting.listas_complejidad.append(i)
      self.c_counting.complejidad()
      self.steps = self.c_counting.steps
      self.time = self.c_counting.t
    elif opcion == 3:
      for i in self.listas:
        self.c_heap.listas_complejidad.append(i)
      self.c_heap.complejidad()
      self.steps = self.c_heap.steps
      self.time = self.c_heap.t
    elif opcion == 4:
      for i in self.listas:
        self.c_insertion.listas_complejidad.append(i)
      self.c_insertion.complejidad()
      self.steps = self.c_insertion.steps
      self.time = self.c_insertion.t
    elif opcion == 5:
      for i in self.listas:
        self.c_merge.listas_complejidad.append(i)
      self.c_merge.complejidad()
      self.steps = self.c_bubble.steps
      self.time = self.c_bubble.t
    elif opcion == 6:
      for i in self.listas:
        self.c_quick.listas_complejidad.append(i)
      self.c_quick.complejidad()
      self.steps = self.c_quick.steps
      self.time = self.c_quick.t
    elif opcion == 7:
      for i in self.listas:
        self.c_radix.listas_complejidad.append(i)
      self.c_radix.complejidad()
      self.steps = self.c_radix.steps
      self.time = self.c_radix.t
    elif opcion == 8:
      for i in self.listas:
        self.c_selection.listas_complejidad.append(i)
      self.c_selection.complejidad()
      self.steps = self.c_selection.steps
      self.time = self.c_selection.t
    elif opcion == 9:
      for i in self.listas:
        self.c_shell.listas_complejidad.append(i)
      self.c_shell.complejidad()
      self.steps = self.c_shell.steps
      self.time = self.c_shell.t
    else:
      for i in self.listas:
        self.c_tim.listas_complejidad.append(i)
      self.c_tim.complejidad()
      self.steps = self.c_tim.steps
      self.time = self.c_tim.t
