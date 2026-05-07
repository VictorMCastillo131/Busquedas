# Vuelos con busqueda en amplitud

from arbol import Nodo

def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)
    while (not solucionado) and len(nodos_frontera) != 0:
        nodo = nodos_frontera[0]
        #Extraer nodo y añadirño a visitados
        nodos_visitados.append(nodos_frontera.pop(0))
        if nodo.get_datos() == solucion:
            #Solucion encontrada
            solucionado = True
            return nodo 
        else:
            #Expandir nodos hijo {ciudades con conexion}
            dato_nodo = nodo.get_datos()
            lista_hijos = []
            for un_hijo in conexiones[dato_nodo]:
                hijo = Nodo(un_hijo)
                lista_hijos.append(hijo)
                if not hijo.en_lista(nodos_visitados)\
                and not hijo.en_lista(nodos_frontera):
                    nodos_frontera.append(hijo)
            nodo.set_hijos(lista_hijos)

if __name__ == "__main__":
    conexiones = {
        'JiloYork': {'Celaya', 'CDMX', 'Querétaro'},
        'Sonora': {'Zacatecas', 'Sinaloa'},
        'Guanajuato': {'AguasCalientes'},
        'Oaxaca': {'Querétaro'},
        'Sinaloa': {'Celaya', 'Sonora', 'JiloYork'},
        'Querétaro': {'Monterrey', 'Tamaulipas', 'Zacatecas', 'Sinaloa', 'JiloYork', 'Oaxaca'},
        'Celaya': {'JiloYork', 'Sinaloa'},
        'Zacatecas': {'Sonora', 'Monterrey', 'Querétaro'},
        'Monterrey': {'Zacatecas', 'Sinaloa'},
        'Tamaulipas': {'Querétaro'},
        'CDMX': set(),
        'AguasCalientes': set()
    }

    estado_inicial = 'JiloYork'
    solucion = 'Zacatecas'
    nodo_solucion = buscar_solucion_BFS(conexiones, estado_inicial, solucion)
    #Mostrar el resultado
    resultado = []
    nodo = nodo_solucion
    while nodo.get_padre() != None:
        resultado.append(nodo.get_datos())
        nodo = nodo.get_padre()
    resultado.append(estado_inicial)
    resultado.reverse()
    print(resultado)
