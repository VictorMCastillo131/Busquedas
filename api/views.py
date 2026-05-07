import json
from django.http import HttpRequest, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .search_logic import ejecutar_todas_las_busquedas, obtener_nodos_disponibles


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
    inicio = data.get('start')
    objetivo = data.get('goal')
    if not inicio or not objetivo:
        return JsonResponse({'error': 'Faltan los campos start o goal.'}, status=400)
    resultados = ejecutar_todas_las_busquedas(inicio, objetivo)
    return JsonResponse({'results': resultados})


def metadata_api(request: HttpRequest):
    datos = obtener_nodos_disponibles()
    return JsonResponse({'nodes': datos})
