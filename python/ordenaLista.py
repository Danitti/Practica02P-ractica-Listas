# Define la ordenación por inserción sobre la lista recibida.
def ordena(lista):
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
        


lista = list(map(int, input().split()))
lista = ordena(lista)

print(*lista)