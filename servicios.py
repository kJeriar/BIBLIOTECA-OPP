import os
from modelos import Libro, LibroDigital

class Biblioteca:
    def __init__(self, archivo="data/biblioteca.txt"):
        self.libros = []
        self.archivo = archivo
        self.cargar_desde_archivo()

    def agregar(self, libro: Libro):
        self.libros.append(libro)
        print("Libro agregado con éxito.")

    def eliminar_por_titulo(self, titulo: str):
        for i, libro in enumerate(self.libros):
            if libro.get_titulo().lower() == titulo.lower():
                self.libros.pop(i)
                print("Libro eliminado.")
                return
        print("No se encontró el libro.")

    def listar_disponibles(self):
        disponibles = [l for l in self.libros if l.get_estado() == "Disponible"]
        for libro in disponibles:
            print(libro)

    def buscar_por_titulo(self, titulo: str):
        for libro in self.libros:
            if libro.get_titulo().lower() == titulo.lower():
                print(libro)
                return libro
        print("No se encontró el libro.")
        return None

    def prestar(self, titulo: str):
        libro = self.buscar_por_titulo(titulo)
        if libro:
            if libro.get_estado() == "Disponible":
                libro.set_estado("Prestado")
                print("Libro prestado.")
            else:
                print("El libro ya está prestado.")

    def devolver(self, titulo: str):
        libro = self.buscar_por_titulo(titulo)
        if libro:
            if libro.get_estado() == "Prestado":
                libro.set_estado("Disponible")
                print("Libro devuelto.")
            else:
                print("El libro no estaba prestado.")

    def guardar_a_archivo(self):
        with open(self.archivo, "w", encoding="utf-8") as f:
            for libro in self.libros:
                if isinstance(libro, LibroDigital):
                    f.write(f"DIGITAL;{libro.get_titulo()};{libro.get_autor()};{libro.get_anio()};{libro.get_estado()};{libro._formato}\n")
                else:
                    f.write(f"FISICO;{libro.get_titulo()};{libro.get_autor()};{libro.get_anio()};{libro.get_estado()}\n")

    def cargar_desde_archivo(self):
        if not os.path.exists(self.archivo):
            return
        with open(self.archivo, "r", encoding="utf-8") as f:
            for linea in f:
                partes = linea.strip().split(";")
                if partes[0] == "DIGITAL":
                    _, titulo, autor, anio, estado, formato = partes
                    self.libros.append(LibroDigital(titulo, autor, int(anio), formato, estado))
                elif partes[0] == "FISICO":
                    _, titulo, autor, anio, estado = partes
                    self.libros.append(Libro(titulo, autor, int(anio), estado))
