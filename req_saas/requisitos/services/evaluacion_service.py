from req_saas.requisitos.models import Evaluacion
from req_saas.requisitos.models import Item
from req_saas.requisitos.models import RequisitoAplicable


# Guarda o actualiza la evaluación de un ítem para una empresa y requisito
def guardar_evaluacion(id_empresa, id_requisito, id_item, estado, justificacion=""):

    # Obtiene la relación Empresa - Requisito
    # (es decir, el requisito aplicado a esa empresa)
    req_aplicable = RequisitoAplicable.objects.get(
        id_empresa_id=id_empresa,
        id_requisito_id=id_requisito,
    )

    # Obtiene el ítem específico a evaluar
    item = Item.objects.get(id_item=id_item)

    # Crea o actualiza la evaluación
    # Si ya existe una evaluación para ese item y requisito aplicado, la actualiza
    # Si no existe, la crea
    evaluacion, created = Evaluacion.objects.update_or_create(
        id_reqAplicable=req_aplicable,
        id_item=item,
        defaults={
            "estado_cumplimiento": estado,
            "justificacion": justificacion,
        },
    )

    # Retorna el objeto evaluación creado o actualizado
    return evaluacion


# Calcula el porcentaje de cumplimiento de un requisito aplicado a una empresa
def calcular_porcentaje_cumplimiento(id_req_aplicable):

    # Obtiene el requisito aplicado (Empresa + Requisito)
    req = RequisitoAplicable.objects.get(id_reqAplicable=id_req_aplicable)

    # Cuenta TODOS los ítems del requisito (base total)
    total_items = Item.objects.filter(
        id_requisito=req.id_requisito,
    ).count()

    # Obtiene todas las evaluaciones realizadas para ese requisito aplicado
    evaluaciones = Evaluacion.objects.filter(
        id_reqAplicable=req,
    )

    # Contador de ítems cumplidos
    cumplidos = 0

    # Recorre las evaluaciones
    for e in evaluaciones:
        # Se considera cumplido si está en "cumple" o "no_aplica"
        if e.estado_cumplimiento in ["cumple", "no_aplica"]:
            cumplidos += 1

    # Evita división por cero
    if total_items == 0:
        porcentaje = 0
    else:
        # Calcula porcentaje en base al total de ítems (no solo evaluados)
        porcentaje = (cumplidos / total_items) * 100

    # Guarda el resultado en la tabla RequisitoAplicable
    req.porcentaje_cumplimiento = porcentaje
    req.save()

    # Retorna el porcentaje calculado
    return porcentaje
