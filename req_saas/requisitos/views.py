from django.http import JsonResponse

from .models import Emisor
from .models import Empresa
from .models import Item
from .models import Requisito
from .models import RequisitoAplicable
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


# Busca una norma primero en la BD local y luego en BCN
def search_bcn(request):
    id_norma = request.GET.get("id")

    # Validación del parámetro
    if not id_norma:
        return JsonResponse({"error": "Falta el parámetro id"}, status=400)

    # ---------------------------------------------------
    # 1. Buscar primero en base de datos local
    # ---------------------------------------------------
    requisito = Requisito.objects.filter(norma_bcn_id=id_norma).first()

    # Si existe localmente, devuelve datos desde la BD
    if requisito:
        items = Item.objects.filter(id_requisito=requisito)

        return JsonResponse(
            {
                "source": "local",
                "id_requisito": requisito.id_requisito,
                "norma_bcn_id": requisito.norma_bcn_id,
                "titulo": requisito.titulo,
                "numero": requisito.numero,
                "tipo": requisito.id_tipo.nombre if requisito.id_tipo else None,
                "emisor": (requisito.id_emisor.nombre if requisito.id_emisor else None),
                "items": [
                    {
                        "numero_item": item.numero_item,
                        "contenido_item": item.contenido_item,
                    }
                    for item in items
                ],
            },
        )

    # ---------------------------------------------------
    # 2. Si no existe localmente, consultar BCN
    # ---------------------------------------------------
    xml = get_norma_xml(id_norma)

    if not xml:
        return JsonResponse(
            {"error": "No se pudo obtener la norma"},
            status=500,
        )

    data = parse_norma_xml(xml)

    return JsonResponse(
        {
            "source": "bcn",
            "data": data,
        },
    )


# Importa una norma desde BCN y la guarda en la base de datos
# además de asociarla a una empresa como RequisitoAplicable
def import_bcn(request):
    id_norma = request.GET.get("id")
    id_empresa = request.GET.get("id_empresa")

    # ---------------------------------------------------
    # Validación de parámetros
    # ---------------------------------------------------
    if not id_norma or not id_empresa:
        return JsonResponse(
            {"error": "Faltan parámetros requeridos"},
            status=400,
        )

    # ---------------------------------------------------
    # Buscar empresa
    # ---------------------------------------------------
    empresa = Empresa.objects.filter(id_empresa=id_empresa).first()

    if not empresa:
        return JsonResponse(
            {"error": "Empresa no encontrada"},
            status=404,
        )

    # ---------------------------------------------------
    # Buscar si el requisito ya existe en la BD
    # ---------------------------------------------------
    requisito = Requisito.objects.filter(
        norma_bcn_id=id_norma,
    ).first()

    # ---------------------------------------------------
    # Si NO existe, importarlo desde BCN
    # ---------------------------------------------------
    if not requisito:
        # Obtiene XML desde BCN
        xml = get_norma_xml(id_norma)

        if not xml:
            return JsonResponse(
                {"error": "No se pudo obtener la norma"},
                status=500,
            )

        # Parsea información principal
        data = parse_norma_xml(xml)

        # ---------------------------------------------------
        # Manejar Tipo
        # ---------------------------------------------------
        tipo_obj = None

        if data.get("tipo"):
            tipo_obj, _ = Tipo.objects.get_or_create(
                nombre=data["tipo"],
            )

        # ---------------------------------------------------
        # Manejar Emisor
        # ---------------------------------------------------
        emisor_obj = None

        if data.get("entidad"):
            emisor_obj, _ = Emisor.objects.get_or_create(
                nombre=data["entidad"],
            )

        # ---------------------------------------------------
        # Crear Requisito
        # ---------------------------------------------------
        requisito = Requisito.objects.create(
            norma_bcn_id=id_norma,
            titulo=data.get("titulo"),
            numero=data.get("numero") or "S/N",
            descripcion=None,
            id_tipo=tipo_obj,
            id_emisor=emisor_obj,
        )

        # ---------------------------------------------------
        # Procesar artículos
        # ---------------------------------------------------
        articulos = parse_articulos(xml)

        # Crear items
        for art in articulos:
            Item.objects.create(
                id_requisito=requisito,
                numero_item=art["numero"],
                contenido_item=art["contenido"],
            )

    # ---------------------------------------------------
    # Verificar si ya está asociado a la empresa
    # ---------------------------------------------------
    requisito_aplicable = RequisitoAplicable.objects.filter(
        id_empresa=empresa,
        id_requisito=requisito,
    ).first()

    # Si ya existe relación empresa-requisito
    if requisito_aplicable:
        return JsonResponse(
            {
                "message": "El requisito ya está agregado a la empresa",
                "id_requisito": requisito.id_requisito,
            },
        )

    # ---------------------------------------------------
    # Crear RequisitoAplicable
    # ---------------------------------------------------
    requisito_aplicable = RequisitoAplicable.objects.create(
        id_empresa=empresa,
        id_requisito=requisito,
    )

    # ---------------------------------------------------
    # Contar items asociados
    # ---------------------------------------------------
    total_items = Item.objects.filter(
        id_requisito=requisito,
    ).count()

    # ---------------------------------------------------
    # Respuesta final
    # ---------------------------------------------------
    return JsonResponse(
        {
            "message": "Requisito agregado correctamente",
            "id_requisito": requisito.id_requisito,
            "id_requisito_aplicable": (requisito_aplicable.id_reqAplicable),
            "total_items": total_items,
        },
    )
