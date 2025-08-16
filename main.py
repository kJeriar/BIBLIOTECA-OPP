from servicios import Biblioteca
from modelos import Libro, LibroDigital

def menu():
    print("\n--- Gestor de Biblioteca ---")
    print("1. Agregar libro físico")
    print("2. Agregar libro digital")
    print("3. Eliminar libro")
    print("4. Ver libros disponibles")
    print("5. Buscar libro")
    print("6. Marcar libro como prestado")
    print("7. Devolver libro")
    print("8. Salir")
    return input("Elige una opción: ")

if __name__ == "__main__":
    biblioteca = Biblioteca()

    while True:
        opcion = menu()

        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            anio = int(input("Año: "))
            biblioteca.agregar(Libro(titulo, autor, anio))

        elif opcion == "2":
            titulo = input("Título: ")
            autor = input("Autor: ")
            anio = int(input("Año: "))
            formato = input("Formato (PDF, ePub, etc.): ")
            biblioteca.agregar(LibroDigital(titulo, autor, anio, formato))

        elif opcion == "3":
            titulo = input("Título a eliminar: ")
            biblioteca.eliminar_por_titulo(titulo)

        elif opcion == "4":
            biblioteca.listar_disponibles()

        elif opcion == "5":
            titulo = input("Título a buscar: ")
            biblioteca.buscar_por_titulo(titulo)

        elif opcion == "6":
            titulo = input("Título a prestar: ")
            biblioteca.prestar(titulo)

        elif opcion == "7":
            titulo = input("Título a devolver: ")
            biblioteca.devolver(titulo)

        elif opcion == "8":
            biblioteca.guardar_a_archivo()
            print("Datos guardados. ¡Hasta luego!")
            break

        else:
            print("Opción inválida.")
