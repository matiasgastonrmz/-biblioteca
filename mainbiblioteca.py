from clasemiembro import Miembro
from claselibro import Libro
from clasebiblioteca import Biblioteca

biblioteca = Biblioteca()


def Menu():

    while True:

        try:
            print("\n--- BIBLIOTECA ---")
            print("1. Agregar libro")
            print("2. Agregar miembro")
            print("3. Mostrar libros")
            print("4. Mostrar miembros")
            print("5. Prestar libro")
            print("6. Devolver libro")
            print("7. Consultar estado libro")
            print("8. Consultar estado miembro")
            print("9. Salir")

            opcion = input("Ingrese una opción: ")
            
            # Validar opción vacía
            if not opcion:
                raise ValueError("Debe ingresar una opción")
            
            # Validar que sean números
            if not opcion.isdigit():
                raise ValueError("Solo puede ingresar números")
            
            # Validar rango de opciones
            opcion = int(opcion)

            if opcion < 1 or opcion > 9:
                raise ValueError("La opción debe estar entre 1 y 9")

            # ---------- AGREGAR LIBRO ----------
            if opcion == 1:
                
                try:
                    titulo = input("Título: ")
                    autor = input("Autor: ")
                    isbn = input("ISBN: ")
                    
                    if not titulo.strip(): #.strip() elimina espacios al principio y al final del texto
                        raise ValueError("El título no puede estar vacío")

                    if not autor.strip():
                        raise ValueError("El autor no puede estar vacío")
                    
                    if biblioteca.buscar_libro(isbn):
                        raise ValueError("Ese ISBN ya existe")
                    
                    # ISBN: solo números
                    if not isbn.isdigit():
                        raise ValueError("El ISBN solo puede contener números")

                    libro = Libro(titulo, autor, isbn)
                    biblioteca.agregar_libro(libro)

                    print("Libro agregado correctamente")

                except ValueError as e: 
                    print("Error:", e)

            # ---------- AGREGAR MIEMBRO ----------
            elif opcion == 2:

                try:
                    nombre = input("Nombre: ")
                    dni = input("DNI: ")

                    if not nombre.strip():
                        raise ValueError("El nombre no puede estar vacío")

                    if biblioteca.buscar_miembro(dni):
                        raise ValueError("Ese DNI ya existe")
                    
                    if not dni.isdigit():
                        raise ValueError("El DNI solo puede contener números")
                    
                    # DNI: exactamente 8 caracteres
                    if len(dni) != 8:
                        raise ValueError("El DNI debe tener exactamente 8 dígitos")

                    miembro = Miembro(nombre, dni)
                    biblioteca.agregar_miembro(miembro)

                    print("Miembro agregado correctamente")

                except ValueError as e: 
                    print("Error:", e)

            # ---------- MOSTRAR LIBROS ----------
            elif opcion == 3:
                
                print("LOS LIBROS EN SISTEMA SON: ")

                biblioteca.mostrar_libros()

            # ---------- MOSTRAR MIEMBROS ----------
            elif opcion == 4:
                
                print("LOS MIEMBROS EN SISTEMA SON: ")

                biblioteca.mostrar_miembros()

            # ---------- PRESTAR LIBRO ----------
            elif opcion == 5:

                try:
                    isbn = input("ISBN del libro: ").strip()
                    dni = input("DNI del miembro: ").strip()

                    if not isbn.isdigit():
                        raise ValueError("El ISBN solo puede contener números")
                    
                    if not dni.isdigit():
                        raise ValueError("El DNI solo puede contener números")
                    
                    if len(dni) != 8:
                        raise ValueError("El DNI debe tener exactamente 8 dígitos")

                    libro = biblioteca.buscar_libro(isbn)
                    miembro = biblioteca.buscar_miembro(dni)

                    if libro and miembro:
                        biblioteca.prestar_libro(libro, miembro)
                        print("Libro prestado correctamente")

                    else:
                        print("Libro o miembro inexistente")

                except ValueError as e: 
                    print("Error:", e)

            # ---------- DEVOLVER LIBRO ----------
            elif opcion == 6:

                try:
                    isbn = input("ISBN del libro: ").strip()
                    dni = input("DNI del miembro: ").strip()
                    
                    if not isbn.isdigit():
                        raise ValueError("El ISBN solo puede contener números")
                    
                    if not dni.isdigit():
                        raise ValueError("El DNI solo puede contener números")
                    
                    if len(dni) != 8:
                        raise ValueError("El DNI debe tener exactamente 8 dígitos")

                    libro = biblioteca.buscar_libro(isbn)
                    miembro = biblioteca.buscar_miembro(dni)

                    if libro and miembro:
                        biblioteca.devolver_libro(libro, miembro)
                        print("Libro devuelto correctamente")

                    else:
                        print("Libro o miembro inexistente")

                except ValueError as e: 
                    print("Error:", e)

            # ---------- CONSULTAR LIBRO ----------
            elif opcion == 7:

                try:
                    isbn = input("Ingrese ISBN: ").strip()
                        
                    if not isbn.isdigit():
                        raise ValueError("El ISBN solo puede contener números")

                    libro = biblioteca.buscar_libro(isbn)

                    if libro:
                        print(libro)

                    else:
                        print("Libro no encontrado")
                
                except ValueError as e: 
                    print("Error:", e)

            # ---------- CONSULTAR MIEMBRO ----------
            elif opcion == 8:

                try:
                    dni = input("Ingrese DNI: ").strip()

                    
                    if not dni.isdigit():
                        raise ValueError("El DNI solo puede contener números")
                    
                    # DNI: exactamente 8 caracteres
                    if len(dni) != 8:
                        raise ValueError("El DNI debe tener exactamente 8 dígitos")

                    miembro = biblioteca.buscar_miembro(dni)

                    if miembro:
                        print(miembro)

                    else:
                        print("Miembro inexistente")

                except ValueError as e: 
                    print("Error:", e)

            # ---------- SALIR ----------
            elif opcion == 9:

                print("Saliendo del sistema...")
                break


        except Exception as e:
            print("Error en menu:", e)


Menu()

