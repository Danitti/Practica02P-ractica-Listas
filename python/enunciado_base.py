"""
Práctica 2: Listas en Python — Código base
AED I · Bloque I

Completa las tres funciones. Reglas:
  - Trabaja únicamente con list de Python.
  - No uses sort(), sorted(), reverse() ni set.
  - Al terminar cada ejercicio, escribe en el comentario su complejidad temporal.

Para comprobar tu solución, ejecuta este fichero:
    python enunciado_base.py
(o, si tienes pytest instalado:  pytest enunciado_base.py)
"""


# ---------------------------------------------------------------------------
# Ejercicio 1 - Ordenación por inserción (in-place)
# ---------------------------------------------------------------------------
# Define la ordenación por inserción sobre la lista recibida.
def insertion_sort(lista):
    """Ordena 'lista' de menor a mayor modificándola in-place. No devuelve nada."""
    # Tiempo: mejor O(len(lista)), peor O(len(lista)²); memoria adicional O(1).
    # Trabaja sobre la propia lista; en el peor caso recorre cada prefijo.
    # Comprueba si la lista está vacía antes de recorrerla.
    if lista == []:
        # Devuelve una lista vacía al no haber elementos que ordenar.
        return []

    # Comprueba el caso de una lista con un único elemento.
    if len(lista) == 1:
        # Devuelve esa misma lista, que ya está ordenada.
        return lista
    
    # Recorre posiciones y valores de la lista para colocar cada elemento en su prefijo.
    for i, elemento in enumerate(lista):
        # Guarda el valor que se está colocando para no perderlo durante los desplazamientos.
        valor_auxiliar_1 = elemento
        # Recorre hacia atrás las posiciones anteriores a i, hasta incluir la posición 0.
        for j in range(i-1, -1, -1):
            # Comprueba si el elemento que se coloca es menor que el valor situado en j.
            if elemento < lista[j]:
                # Desplaza ese valor una posición a la derecha para dejar sitio.
                lista[j+1] = lista[j]
                # Coloca el valor guardado en la posición que acaba de quedar libre.
                lista[j] = valor_auxiliar_1
            
            # Comprueba si el elemento es mayor que el valor que ocupa ahora la posición j.
            if elemento > lista[j]:
                # Termina el recorrido hacia atrás para pasar al siguiente elemento del bucle exterior.
                break            
            
            
                
    # Devuelve la misma lista tras realizar las inserciones.
    return lista
    



# ---------------------------------------------------------------------------
# Ejercicio 2 - Fusionar dos listas ordenadas en una sola pasada
# ---------------------------------------------------------------------------
# Define la fusión de dos listas ordenadas recibidas como a y b.
def fusionar(a, b):
    """Devuelve una lista NUEVA y ordenada con los elementos de a y b (ya ordenadas)."""
    # Tiempo y memoria adicional: O(len(a)+len(b)), incluida la lista resultado.
    # Se recorren ambas listas; el ejercicio pide crear una nueva con todos sus elementos.
    # Comprueba si las dos listas están vacías.
    if (a == [] and b == []):
        # Devuelve una lista vacía porque no hay elementos que fusionar.
        return []
    
    # Comprueba si a no contiene elementos.
    if (a == []):
        # Devuelve directamente b; esta rama reutiliza la lista recibida, sin crear una copia.
        return b
    
    # Comprueba si b no contiene elementos.
    if (b == []):
        # Devuelve directamente a; esta rama reutiliza la lista recibida, sin crear una copia.
        return a
    
    # Crea la lista en la que se acumularán los elementos fusionados.
    lista_nueva = []
    
    # Sitúa el índice de lectura de a en su primera posición.
    i = 0
    # Sitúa el índice de lectura de b en su primera posición.
    j = 0
    
    # Continúa mientras las dos listas tengan elementos pendientes de leer.
    while (i < len(a) and j < len(b)):
        # Lee el siguiente valor pendiente de a.
        valor_a = a[i]
        # Lee el siguiente valor pendiente de b.
        valor_b = b[j]
        # Comprueba si el valor de a debe aparecer antes que el de b.
        if valor_a < valor_b:
            # Añade ese valor de a al resultado.
            lista_nueva.append(valor_a)
            # Avanza la lectura de a sin consumir todavía el valor de b.
            i += 1
        
        # Comprueba el caso contrario: el valor de b es menor.
        elif valor_b < valor_a:
            # Añade ese valor de b al resultado.
            lista_nueva.append(valor_b)
            # Avanza la lectura de b sin consumir todavía el valor de a.
            j += 1
        
        # Entra cuando ambos valores son iguales, porque ninguna comparación anterior se cumplió.
        else: # valor_b = valor_a
            # Añade la aparición del valor procedente de a.
            lista_nueva.append(valor_a)
            # Añade también la aparición procedente de b: la fusión conserva los repetidos.
            lista_nueva.append(valor_b)
            # Consume el valor de a que se acaba de añadir.
            i += 1
            # Consume el valor de b que se acaba de añadir.
            j += 1
    
    # Comprueba si quedaron elementos de a tras agotarse b.
    if i < len(a):
        # Recorre todas las posiciones de a que siguen pendientes.
        while (i < len(a)):
            # Añade el siguiente elemento de a al final del resultado.
            lista_nueva.append(a[i])
            # Avanza al siguiente elemento pendiente de a.
            i += 1
    
    # Comprueba si quedaron elementos de b tras agotarse a.
    if j < len(b):
        # Recorre todas las posiciones de b que siguen pendientes.
        while (j < len(b)):
            # Añade el siguiente elemento de b al final del resultado.
            lista_nueva.append(b[j])
            # Avanza al siguiente elemento pendiente de b.
            j += 1
                
    
    # Devuelve la lista construida con los elementos de ambas entradas.
    return lista_nueva
    
    
    
    
    



# ---------------------------------------------------------------------------
# Ejercicio 3 - Eliminar duplicados conservando el orden
# ---------------------------------------------------------------------------
# Define la creación de una lista con la primera aparición de cada valor.
def sin_duplicados(lista):
    """Devuelve una lista NUEVA con la primera aparición de cada valor. Sin set."""
    # Tiempo: mejor O(len(lista)), peor O(len(lista)²).
    # Memoria adicional: O(len(lista_nueva)), un elemento por valor distinto.
    # Comprueba si no se ha recibido ningún elemento.
    if lista == []:
        # Devuelve una lista vacía en ese caso.
        return []
    
    # Crea el resultado, inicialmente sin valores distintos registrados.
    lista_nueva = []
    
    # Lee los elementos en su orden original para conservar sus primeras apariciones.
    for elemento in lista:
        # Supone inicialmente que el elemento actual no está todavía en el resultado.
        existe_ya = False
        # Comprueba si aún no se ha añadido ningún elemento al resultado.
        if lista_nueva == []:
            # Añade el primer valor recibido, que no puede estar repetido en la salida vacía.
            lista_nueva.append(elemento)
            # Pasa al siguiente elemento de entrada sin realizar una búsqueda innecesaria.
            continue
        
        # Recorre los valores que ya se han conservado en el resultado.
        for elemento_nuevos in lista_nueva:
            # Comprueba si el elemento actual coincide con uno de los valores conservados.
            if elemento == elemento_nuevos:
                # Recuerda que ya existe una aparición de ese valor.
                existe_ya = True
                # Termina la búsqueda porque basta con encontrar una coincidencia.
                break
        
        # Comprueba si la búsqueda terminó sin encontrar el elemento.
        if not existe_ya:
            # Conserva el elemento solo cuando es su primera aparición.
            lista_nueva.append(elemento)
    
    # Devuelve la lista de valores distintos en orden de primera aparición.
    return lista_nueva
            
        
            



# ---------------------------------------------------------------------------
# Pruebas (no hace falta modificarlas)
# ---------------------------------------------------------------------------
def test_ejercicio1():
    datos = [7, 3, 5, 2, 9, 1]
    insertion_sort(datos)
    assert datos == [1, 2, 3, 5, 7, 9]
    vacia = []
    insertion_sort(vacia)
    assert vacia == []
    uno = [42]
    insertion_sort(uno)
    assert uno == [42]
    repetidos = [2, 2, 1, 2]
    insertion_sort(repetidos)
    assert repetidos == [1, 2, 2, 2]
    inversa = [4, 3, 2, 1]
    insertion_sort(inversa)
    assert inversa == [1, 2, 3, 4]


def test_ejercicio2():
    assert fusionar([1, 4, 7], [2, 3, 9]) == [1, 2, 3, 4, 7, 9]
    assert fusionar([], [2, 5]) == [2, 5]
    assert fusionar([2, 5], []) == [2, 5]
    assert fusionar([], []) == []
    assert fusionar([1, 1, 3], [1, 2]) == [1, 1, 1, 2, 3]


def test_ejercicio3():
    assert sin_duplicados([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]
    assert sin_duplicados([]) == []
    assert sin_duplicados([5, 5, 5]) == [5]
    original = [3, 1, 3]
    sin_duplicados(original)
    assert original == [3, 1, 3], "No modifiques la lista de entrada"


if __name__ == "__main__":
    for prueba in (test_ejercicio1, test_ejercicio2, test_ejercicio3):
        try:
            prueba()
            print(f"OK    {prueba.__name__}")
        except AssertionError as e:
            print(f"FALLA {prueba.__name__} {e}")
