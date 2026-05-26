class Miembro:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        self.libros_prestados = []

    def __str__(self):
        if len(self.libros_prestados) == 0:
            libros = "No tiene libros prestados"
        else:
            libros = ""
            for libro in self.libros_prestados:
                libros += libro.titulo + ", "
        return f"{self.nombre} - DNI: {self.dni} - Libros: {libros}"