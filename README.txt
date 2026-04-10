Actividad N°2
¿Qué relación me pareció más fácil de implementar: colaboración o composición? ¿Por qué?

Sinceramente, la colaboración me pareció más fácil de implementar. La razón
es que simplemente creo el objeto Autor por separado y se lo paso al Libro
como parámetro, es bastante intuitivo. Es como decir "este libro fue escrito
por este autor" y listo, cada uno existe por su cuenta.
La composición me costó un poco más entenderla al principio, porque la
Editorial se crea adentro del constructor del Libro. Tuve que pensar bien
en que los datos de la editorial (nombre y ciudad) se pasan como parámetros
al Libro, y es el Libro el que internamente crea el objeto Editorial.
Pero una vez que entendí la diferencia, me hizo mucho sentido: en la
colaboración los objetos son independientes (si elimino el libro, el autor
sigue existiendo), mientras que en la composición hay una dependencia
fuerte (si elimino el libro, la editorial asociada a ese libro también
desaparece). Es como la diferencia entre un profesor que trabaja en un
colegio (colaboración) versus un motor que está dentro de un auto
(composición).
