import json
from django.http import HttpRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .search_logic import ejecutar_busqueda, obtener_nodos_disponibles


def index(request: HttpRequest):
    return render(request, 'api/index.html')


@csrf_exempt
def search_api(request: HttpRequest):
    if request.method != 'POST':
        return JsonResponse({'error': 'Use POST para ejecutar la búsqueda.'}, status=405)
    try:
        data = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON inválido.'}, status=400)
    algoritmo = data.get('algorithm')
    inicio = data.get('start')
    objetivo = data.get('goal')
    if not algoritmo or not inicio or not objetivo:
        return JsonResponse({'error': 'Faltan los campos algorithm, start o goal.'}, status=400)
    resultado = ejecutar_busqueda(algoritmo, inicio, objetivo)
    if 'error' in resultado:
        return JsonResponse(resultado, status=400)
    return JsonResponse(resultado)


def metadata_api(request: HttpRequest):
    datos = obtener_nodos_disponibles()
    return JsonResponse(datos)
