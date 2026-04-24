from django.http import JsonResponse

from .models import Emisor
from .models import Item
from .models import Requisito
from .models import Tipo
from .services.bcn_client import get_norma_xml
from .services.bcn_parser import parse_articulos
from .services.bcn_parser import parse_norma_xml


# Vista de prueba: obtiene una norma desde BCN y la devuelve parseada
def test_bcn(request, id_norma):
    # Llama a la API de BCN para obtener el XML
    xml = get_norma_xml(id_norma)

    # Si falla la obtención del XML
    if not xml:
        return JsonResponse({"error": "No se pudo obtener la norma"}, status=500)

    # Convierte el XML en un diccionario con datos relevantes
    data = parse_norma_xml(xml)

    # Retorna los datos como JSON
    return JsonResponse(data)


# Busca una norma por id recibido como query param (?id=...)
def search_bcn(request):
    id_norma = request.GET.get("id")

    # Validación del parámetro
    if not id_norma:
        return JsonResponse({"error": "Falta el parámetro id"}, status=400)

    # Obtiene XML desde la API
    xml = get_norma_xml(id_norma)

    if not xml:
        return JsonResponse({"error": "No se pudo obtener la norma"}, status=500)

    # Parsea el XML
    data = parse_norma_xml(xml)

    # Retorna la información
    return JsonResponse(data)


# Importa una norma desde BCN y la guarda en la base de datos junto con sus items
def import_bcn(request):
    id_norma = request.GET.get("id")

    # Validación del parámetro
    if not id_norma:
        return JsonResponse({"error": "Falta id_norma"}, status=400)

    # Evita duplicados: si ya existe la norma, no la vuelve a crear
    if Requisito.objects.filter(norma_bcn_id=id_norma).exists():
        return JsonResponse({"message": "La norma ya existe en el sistema"})

    # Obtiene el XML desde BCN
    xml = get_norma_xml(id_norma)

    if not xml:
        return JsonResponse({"error": "No se pudo obtener la norma"}, status=500)

    # Extrae los datos principales de la norma
    data = parse_norma_xml(xml)

    # --- manejar Tipo ---
    # Crea o reutiliza el tipo (ej: Ley, Decreto)
    tipo_obj = None
    if data.get("tipo"):
        tipo_obj, _ = Tipo.objects.get_or_create(nombre=data["tipo"])

    # --- manejar Emisor ---
    # Crea o reutiliza el organismo emisor
    emisor_obj = None
    if data.get("entidad"):
        emisor_obj, _ = Emisor.objects.get_or_create(nombre=data["entidad"])

    # --- crear Requisito ---
    # Guarda la norma como un requisito en la base de datos
    requisito = Requisito.objects.create(
        norma_bcn_id=id_norma,
        titulo=data.get("titulo"),
        numero=data.get("numero") or "S/N",
        descripcion=None,
        id_tipo=tipo_obj,
        id_emisor=emisor_obj,
    )

    # --- procesar artículos ---
    # Extrae todos los artículos (items) desde el XML
    articulos = parse_articulos(xml)

    # Elimina posibles items existentes asociados (seguridad ante reimportaciones)
    Item.objects.filter(id_requisito=requisito).delete()

    # Crea un Item por cada artículo
    for art in articulos:
        Item.objects.create(
            id_requisito=requisito,
            numero_item=art["numero"],
            contenido_item=art["contenido"],
        )

    # Retorna respuesta final incluyendo cantidad de items creados
    return JsonResponse(
        {
            "message": "Requisito e items creados correctamente",
            "id_requisito": requisito.id_requisito,
            "total_items": len(articulos),
        },
    )
