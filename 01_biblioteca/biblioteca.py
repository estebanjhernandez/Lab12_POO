"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:

  def __init__(self, titulo: str, autor: str, year: int):
    self.titulo = titulo
    self.autor = autor
    self.year = year
    self._disponible = True

  def prestar(self):
    if self._disponible:
      self._disponible = False
      return True
    return False

  def devolver(self):
    if not self._disponible:
      self._disponible = True
      return True
    return False

  def mostrar_info(self):
    estado = "Disponible" if self._disponible else "No disponible"
    return f"'{self.titulo}' - {self.autor} ({self.year}) [{estado}]"


class Biblioteca:

  def __init__(self):
    self.libros = []

  def agregar_libro(self, libro):
    self.libros.append(libro)

  def buscar_por_titulo(self, titulo):
    for libro in self.libros:
      if libro.titulo == titulo:
        return libro
    return None
  
  def listar_disponible(self) -> list[Libro]:
    return [libro for libro in self.libros if "Estado: Disponible" in libro.mostrar_info()]

  def prestar_por_titulo(self, titulo: str) -> bool:
    libro = self.buscar_por_titulo(titulo)
    if libro is None:
      return False
    return libro.prestar()
  
  



biblioteca = Biblioteca()

libro1 = Libro("discourse on inequality", "jean-jacques rousseau", 1755)
libro2 = Libro("categorising the occult", "tarl warwick", 2016)
libro3 = Libro("the stranger", "albert camus", 1942)

biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)

libro_a_buscar = "the stranger"
libro_encontrado = biblioteca.buscar_por_titulo(libro_a_buscar)
if libro_encontrado:
  print("titulo encontrado: ")
  print(libro_encontrado.mostrar_info())
  libro_encontrado.prestar()

  print("el libro se ha prestado: ")
  print(libro_encontrado.mostrar_info())

  print("se pudo prestar de nuevo?:", libro_encontrado.prestar())
  print(libro_encontrado.mostrar_info())

libro_a_buscar = "complete works"
libro_encontrado = biblioteca.buscar_por_titulo(libro_a_buscar)
if libro_encontrado:
  print("titulo encontrado: ")
  print(libro_encontrado.mostrar_info())
  libro_encontrado.prestar()
else:
  print(f"No se encontró el libro: '{libro_a_buscar}'")
