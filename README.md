Nombre de la estudiante: Doménica Hidalgo

Descripción: El algoritmo Bubble sort organiza una lista de datos de acuerdo a si un número es mayor o menor a otro, comparándolos de dos en dos, las veces que sean necesarias hasta que todos los números estén ordenados y allí se detiene el algoritmmo.

Complejidad computacional:

¿Cuál es la complejidad Big O de su solución?: La complejidad en un caso extenso es de O(n2) porque el primer for se ejecuta n veces, mientras que el segundo for hace aproximadamente n veces también, entonces dentro de los loops hacemos un intercambio que es O(1), es decir, un tiempo constante.

¿Qué pasa si la lista tiene 10 elementos vs 100 elementos?
Usando la complejidad Big O esto nos daría 10^2=100 y 100^2=10.000 por lo que usar este algoritmo no sería muy eficiente para listas grandes.

¿Por qué tiene esa complejidad Justificar
La complejidad de mi solución es O(n2) porque tengo dos bucles juntos, el primero recorre todos los elementos de la lista, mientras que el otro compara cada para de elementos cercanos. Por cada i de mi primer bucle el otro recorre casi toda la lista. lo que hace que sean n*n operaciones.
