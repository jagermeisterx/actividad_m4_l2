# DEFINICIÓN DE UNA CLASE CON CONSTRUCTOR
class Libro:
    def __init__(self, titulo, autor, anio_publicacion):
        self._titulo = titulo
        self._autor = autor
        self._anio_publicacion = anio_publicacion

    def mostrar_info(self):
        print(f"Título: {self._titulo}")
        print(f"Autor: {self._autor}")
        print(f"Año de publicación: {self._anio_publicacion}")


# MÉTODOS ACCESADORES Y MUTADORES
    def get_titulo(self):
        return self._titulo

    def set_titulo(self, nuevo_titulo):
        self._titulo = nuevo_titulo

    def get_anio_publicacion(self):
        return self._anio_publicacion

    def set_anio_publicacion(self, nuevo_anio):
        self._anio_publicacion = nuevo_anio

    """
    SOBRECARGA DE MÉTODOS
    Simularemos la sobrecarga usando un valor por defecto (None) y
    un condicional para verificar si se recibió un parámetro o no.
    """

    def resumen(self, texto=None):
       # Si no recibe parámetros, indica que no hay resumen, si recibe un texto, lo muestra como resumen del libro.
        if texto is None:
            print("Libro sin resumen disponible")
        else:
            print(f"Resumen: {texto}")

print("=" * 50)
print("EJERCICIOS 1, 2 y 3")
print("=" * 50)

mi_libro = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
print("\n--- Información del libro ---")
mi_libro.mostrar_info()

print(f"\nTítulo actual (get): {mi_libro.get_titulo()}")
mi_libro.set_titulo("El amor en los tiempos del cólera")
print(f"Título modificado (set): {mi_libro.get_titulo()}")

print(f"\nAño actual (get): {mi_libro.get_anio_publicacion()}")
mi_libro.set_anio_publicacion(1985)
print(f"Año modificado (set): {mi_libro.get_anio_publicacion()}")

print("\n--- Sobrecarga de resumen ---")
mi_libro.resumen()
mi_libro.resumen("Una historia de amor en una ciudad del Caribe colombiano.")


"""
COLABORACIÓN ENTRE OBJETOS
En la colaboración, un objeto usa a otro objeto que fue creado
por fuera. El objeto Autor se crea de forma independiente y
luego se le pasa al Libro. Si el libro se elimina, el autor
sigue existiendo porque no depende del libro.
"""
class Autor:
    def __init__(self, nombre, pais):
        self.nombre = nombre
        self.pais = pais


class LibroConAutor:
    def __init__(self, titulo, autor, anio_publicacion):
        """
        El parámetro autor debe ser una instancia de la clase Autor.
        El objeto Autor se crea afuera y se pasa como parámetro.
        """
        self._titulo = titulo
        self._autor = autor
        self._anio_publicacion = anio_publicacion

    def mostrar_info(self):
        print(f"Título: {self._titulo}")
        print(f"Autor: {self._autor.nombre}")
        print(f"País del autor: {self._autor.pais}")
        print(f"Año de publicación: {self._anio_publicacion}")


print("\n" + "=" * 50)
print("EJERCICIO 4 - COLABORACIÓN")
print("=" * 50)

autor1 = Autor("Isabel Allende", "Chile")
libro_colab = LibroConAutor("La casa de los espíritus", autor1, 1982)
print("\n--- Libro con colaboración ---")
libro_colab.mostrar_info()


"""
COMPOSICIÓN
En la composición, un objeto se crea DENTRO de otro objeto.
La Editorial se crea dentro del constructor del Libro, así que
si el libro se elimina, la editorial asociada también desaparece.
Esa es la diferencia principal con la colaboración: en la
composición hay una dependencia fuerte entre los objetos.
"""

class Editorial:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad


class LibroCompleto:
    """
    Clase Libro final con colaboración (Autor) y composición (Editorial).
    El Autor se recibe desde afuera (colaboración).
    La Editorial se crea dentro del constructor (composición).
    """

    def __init__(self, titulo, autor, anio_publicacion, nombre_editorial, ciudad_editorial):
        self._titulo = titulo
        self._autor = autor
        self._anio_publicacion = anio_publicacion
        self._editorial = Editorial(nombre_editorial, ciudad_editorial)

    def mostrar_info(self):
        print(f"Título: {self._titulo}")
        print(f"Autor: {self._autor.nombre}")
        print(f"País del autor: {self._autor.pais}")
        print(f"Año de publicación: {self._anio_publicacion}")
        print(f"Editorial: {self._editorial.nombre}")
        print(f"Ciudad editorial: {self._editorial.ciudad}")

    def resumen(self, texto=None):
        """Sobrecarga simulada del método resumen."""
        if texto is None:
            print("Libro sin resumen disponible")
        else:
            print(f"Resumen: {texto}")


print("\n" + "=" * 50)
print("EJERCICIO 5 - COMPOSICIÓN")
print("=" * 50)

autor2 = Autor("Pablo Neruda", "Chile")
libro_final = LibroCompleto(
    "Veinte poemas de amor y una canción desesperada",
    autor2,
    1924,
    "Editorial Nascimento",
    "Santiago"
)
print("\n--- Libro completo (colaboración + composición) ---")
libro_final.mostrar_info()
print()
libro_final.resumen()
libro_final.resumen("Una colección de poemas de amor escritos por Neruda en su juventud.")
