class Nodo:
    def __init__(self, datos, padre=None, costo=0):
        self._datos = datos
        self._padre = padre
        self._costo = costo
        self._hijos = []

    def get_datos(self):
        return self._datos

    def get_padre(self):
        return self._padre

    def set_padre(self, padre):
        self._padre = padre

    def get_costo(self):
        return self._costo

    def set_costo(self, costo):
        self._costo = costo

    def get_hijos(self):
        return self._hijos

    def set_hijos(self, hijos):
        self._hijos = hijos

    def igual(self, otro):
        return self._datos == otro.get_datos()

    def en_lista(self, lista):
        return any(self.igual(item) for item in lista)


def reconstruir_camino(nodo):
    camino = []
    actual = nodo
    while actual is not None:
        camino.append(actual.get_datos())
        actual = actual.get_padre()
    return list(reversed(camino))


def buscar_solucion_UCS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodo_inicial = Nodo(estado_inicial)
    nodo_inicial.set_costo(0)
    nodos_frontera.append(nodo_inicial)
    while (not solucionado) and len(nodos_frontera) != 0:
        nodos_frontera.sort(key=lambda n: n.get_costo())
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)
        if nodo.get_datos() == solucion:
            solucionado = True
            return nodo
        dato_nodo = nodo.get_datos()
        for un_hijo, costo in conexiones.get(dato_nodo, {}).items():
            hijo = Nodo(un_hijo, padre=nodo)
            hijo.set_costo(nodo.get_costo() + costo)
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
    return None


def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []
    nodo_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodo_inicial)
    while (not solucionado) and len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)
        if nodo.get_datos() == solucion:
            solucionado = True
            return nodo
        dato_nodo = nodo.get_datos()
        for un_hijo in conexiones.get(dato_nodo, []):
            hijo = Nodo(un_hijo, padre=nodo)
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                nodos_frontera.append(hijo)
    return None


def buscar_solucion_DFS_rec(conexiones, nodo, solucion, visitados, limite):
    if limite <= 0:
        return None
    visitados.append(nodo)
    if nodo.get_datos() == solucion:
        return nodo
    dato_nodo = nodo.get_datos()
    for un_hijo in conexiones.get(dato_nodo, []):
        hijo = Nodo(un_hijo, padre=nodo)
        if not hijo.en_lista(visitados):
            sol = buscar_solucion_DFS_rec(conexiones, hijo, solucion, visitados, limite - 1)
            if sol is not None:
                return sol
    return None


def DFS_prof_iter(conexiones, estado_inicial, solucion, max_limite=100):
    nodo_inicial = Nodo(estado_inicial)
    for limite in range(1, max_limite + 1):
        visitados = []
        sol = buscar_solucion_DFS_rec(conexiones, nodo_inicial, solucion, visitados, limite)
        if sol is not None:
            return sol
    return None


def obtener_datos_algoritmo(algoritmo):
    if algoritmo == 'ucs':
        conexiones = {
            'JiloYork': {'CDMX': 125, 'QRO': 513},
            'Morelos': {'QRO': 524},
            'CDMX': {'JiloYork': 125, 'QRO': 423, 'Hidalgo': 491},
            'Hidalgo': {'CDMX': 491, 'QRO': 356, 'Mexicali': 309, 'Monterrey': 346},
            'QRO': {'San Luis Potosi': 203, 'Morelos': 514, 'JiloYork': 513, 'CDMX': 423, 'Monterrey': 603,
                    'Sonora': 437, 'Hidalgo': 356, 'Mexicali': 313, 'Aguascalientes': 599},
            'San Luis Potosi': {'Aguascalientes': 390, 'QRO': 203},
            'Aguascalientes': {'San Luis Potosi': 390, 'QRO': 599},
            'Sonora': {'QRO': 437, 'Mexicali': 394},
            'Mexicali': {'Monterrey': 296, 'Hidalgo': 309, 'QRO': 313, 'Sonora': 394},
            'Monterrey': {'Mexicali': 296, 'Hidalgo': 346, 'QRO': 603}
        }
        return conexiones
    if algoritmo == 'bfs':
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
        return conexiones
    if algoritmo == 'dfs':
        conexiones = {
            'Jiloyork': {'Celaya', 'CDMX', 'Queretaro'},
            'Sonora': {'Zacatecas', 'Sinaloa'},
            'Guanajuato': {'Aguascalientes'},
            'Oaxaca': {'Queretaro', 'Tamaulipas'},
            'Sinaloa': {'Celaya', 'Sonora', 'Jiloyork'},
            'Queretaro': {'Monterrey'},
            'Celaya': {'Jiloyork', 'Sinaloa'},
            'Zacatecas': {'Sonora', 'Monterrey', 'Queretaro'},
            'Monterrey': {'Zacatecas', 'Sinaloa'},
            'Tamaulipas': {'Queretaro', 'CDMX', 'Aguascalientes', 'Guanajuato'},
            'CDMX': {'Tamaulipas', 'Zacatecas', 'Sinaloa', 'Jiloyork', 'Oaxaca'},
            'Aguascalientes': {'Guanajuato', 'Tamaulipas', 'Oaxaca', 'Zacatecas'}
        }
        return conexiones
    return {}


def ejecutar_busqueda(algoritmo, inicio, objetivo):
    algoritmo = algoritmo.lower()
    conexiones = obtener_datos_algoritmo(algoritmo)
    if not conexiones:
        return {'error': 'Algoritmo no válido.'}
    if inicio not in conexiones:
        return {'error': f'El nodo de inicio "{inicio}" no está en el grafo del algoritmo {algoritmo}.'}
    if objetivo not in conexiones:
        return {'error': f'El nodo objetivo "{objetivo}" no está en el grafo del algoritmo {algoritmo}.'}
    if algoritmo == 'ucs':
        nodo = buscar_solucion_UCS(conexiones, inicio, objetivo)
        if nodo is None:
            return {'error': 'No se encontró solución con UCS.'}
        return {'path': reconstruir_camino(nodo), 'cost': nodo.get_costo()}
    if algoritmo == 'bfs':
        nodo = buscar_solucion_BFS(conexiones, inicio, objetivo)
        if nodo is None:
            return {'error': 'No se encontró solución con BFS.'}
        return {'path': reconstruir_camino(nodo)}
    if algoritmo == 'dfs':
        nodo = DFS_prof_iter(conexiones, inicio, objetivo)
        if nodo is None:
            return {'error': 'No se encontró solución con DFS iterativo.'}
        return {'path': reconstruir_camino(nodo)}
    return {'error': 'Algoritmo no soportado.'}


def obtener_nodos_disponibles():
    return {
        'ucs': sorted(obtener_datos_algoritmo('ucs').keys()),
        'bfs': sorted(obtener_datos_algoritmo('bfs').keys()),
        'dfs': sorted(obtener_datos_algoritmo('dfs').keys()),
    }
