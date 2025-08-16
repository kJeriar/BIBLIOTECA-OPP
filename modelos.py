class Libro:
    def __init__(self, titulo, autor, anio, estado="Disponible"):
        self._titulo = titulo
        self._autor = autor
        self._anio = anio
        self._estado = estado

    # Getters
    def get_titulo(self):
        return self._titulo

    def get_autor(self):
        return self._autor

    def get_anio(self):
        return self._anio

    def get_estado(self):
        return self._estado

    # Setters
    def set_estado(self, estado):
        self._estado = estado

    def __str__(self):
        return f"Título: {self._titulo}, Autor: {self._autor}, Año: {self._anio}, Estado: {self._estado}"


class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, estado="Disponible"):
        super().__init__(titulo, autor, anio, estado)
        self._formato = formato

    def __str__(self):
        return f"{super().__str__()}, Formato: {self._formato}"
