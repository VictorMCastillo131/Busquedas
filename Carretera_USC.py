# Viaje por carretera con busqueda de costo uniforme
from arbol import Nodo

def buscar_solucion_UCS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodo_inicial = Nodo(estado_inicial)
    nodo_inicial.set_costo(0)
    nodos_frontera.append(nodo_inicial)
    while (not solucionado) and len(nodos_frontera) != 0:
        # Ordenar nodos frontera por costo acumulado
        nodos_frontera.sort(key=lambda n: n.get_costo())
        nodo = nodos_frontera.pop(0)
        # Extraer el nodo y añadirlo a visitados
        nodos_visitados.append(nodo)
        if nodo.get_datos() == solucion:
            # Solucion encontrada
            solucionado = True
            return nodo
        else:
            # Expandir los nodos hijos (ciudades con conexion)
            dato_nodo = nodo.get_datos()
            lista_hijos = []
            for un_hijo, costo in conexiones[dato_nodo].items():
                hijo = Nodo(un_hijo)
                hijo.set_costo(nodo.get_costo() + costo)
                lista_hijos.append(hijo)
                if hijo.en_lista(nodos_visitados):
                    continue
                if hijo.en_lista(nodos_frontera):
                    for n in nodos_frontera:
                        if n.igual(hijo) and n.get_costo() > hijo.get_costo():
                            nodos_frontera.remove(n)
                            nodos_frontera.append(hijo)
                            break
                else:
                    nodos_frontera.append(hijo)
            nodo.set_hijos(lista_hijos)
if __name__ == "__main__":
    conexiones = {
        'JiloYork': {'CDMX': 125, 'QRO': 513},
        'Morelos': {'QRO': 524},
        'CDMX':{'JiloYork': 125, 'QRO': 423, 'Hidalgo': 491},
        'Hidalgo': {'CDMX': 491, 'QRO': 356, 'Mexicali': 309, 'Monterrey': 346},
        'QRO': {'San Luis Potosi': 203, 'Morelos': 514, 'JiloYork': 513, 'CDMX': 423, 'Monterrey': 603,\
                 'Sonora': 437, 'Hidalgo': 356, 'Mexicali': 313, 'Aguascalientes': 599},
        'San Luis Potosi': {'Aguascalientes': 390, 'QRO': 203},
        'Aguascalientes': {'San Luis Potosi': 390, 'QRO': 599},
        'Sonora': {'QRO': 437, 'Mexicali': 394},
        'Mexicali': {'Monterrey': 296, 'Hidalgo': 309, 'QRO': 313, 'Sonora': 394},
        'Monterrey': {'Mexicali': 296, 'Hidalgo': 346, 'QRO': 603} 

    }

estado_inicial = 'JiloYork'
solucion = 'Aguascalientes'
nodo_solucion = buscar_solucion_UCS(conexiones, estado_inicial, solucion)
# Mostrar resultado
resultado = []
nodo = nodo_solucion
while nodo.get_padre() != None:
    resultado.append(nodo.get_datos())
    nodo = nodo.get_padre()
resultado.append(estado_inicial)
resultado.reverse()
print(resultado)
print("Costo total:", nodo_solucion.get_costo())

                   

