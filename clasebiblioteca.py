class Biblioteca:
    def __init__(self):
        self.libros = []
        self.miembros = []
    
    def agregar_libro(self, libro):
        self.libros.append(libro)
        
    def agregar_miembro(self, miembro):
        self.miembros.append(miembro)
        
    def mostrar_libros(self):
        if len(self.libros) == 0:
            print("No hay libros registrados")
        else:
            for libro in self.libros:
                print(libro.titulo, "-", libro.autor)
                
    def mostrar_miembros(self):
        if len(self.miembros) == 0:
            print("No hay miembros encontrados")
        else:
            for miembro in self.miembros:
                print(miembro.nombre, miembro.dni)  
                
    def buscar_libro(self, isbn):
        for libro in self.libros:
            if libro.isbn == isbn:
                return libro
        return None 
    
    def buscar_miembro(self, dni):
        for miembro in self.miembros:
            if miembro.dni == dni:
                return miembro
        return None     
    
    def prestar_libro(self, libro, miembro):
        if libro.disponible:
            libro.disponible = False
            libro.prestado_a = miembro
            miembro.libros_prestados.append(libro)
        else:
            print("El libro ya está prestado")
            
    def devolver_libro(self, libro, miembro):
        if libro in miembro.libros_prestados:
            libro.disponible = True
            libro.prestado_a = None
            miembro.libros_prestados.remove(libro)
            print("Libro devuelto correctamente")
        else:
            print("Ese miembro no tiene prestado este libro")
    
    def consultar_estado_libro(self, isbn):
        libro = self.buscar_libro(isbn)
        if libro:
            print(libro)
        else:
            print("Libro no encontrado")
    
    def consultar_estado_miembro(self, dni):
        miembro = self.buscar_miembro(dni)
        if miembro:
            print(miembro)
        else:
            print("Miembro no encontrado")

biblioteca = Biblioteca()