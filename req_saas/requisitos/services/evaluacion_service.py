from req_saas.requisitos.models import Evaluacion
from req_saas.requisitos.models import Item
from req_saas.requisitos.models import RequisitoAplicable

# Estados válidos permitidos por el sistema
ESTADOS_VALIDOS = [
    "cumple",
    "no_cumple",
    "no_aplica",
]


# Guarda o actualiza la evaluación de un ítem
# para una empresa y requisito específico
def guardar_evaluacion(
    id_empresa,
    id_requisito,
    id_item,
    estado,
    justificacion="",
):

    # ---------------------------------------------------
    # Validar estado permitido
    # ---------------------------------------------------
    if estado not in ESTADOS_VALIDOS:
        msg = "Estado de cumplimiento inválido"
        raise ValueError(msg)

    # Obtener relación Empresa - Requisito (RequisitoAplicable)

    req_aplicable = RequisitoAplicable.objects.filter(
        id_empresa_id=id_empresa,
        id_requisito_id=id_requisito,
    ).first()

    # Validar existencia de relación aplicable
    if not req_aplicable:
        msg = "El requisito no está asignado a la empresa"
        raise ValueError(msg)

    # ---------------------------------------------------
    # Obtener ítem específico
    # ---------------------------------------------------
    item = Item.objects.filter(
        id_item=id_item,
    ).first()

    # Validar existencia del item
    if not item:
        msg = "El item indicado no existe"
        raise ValueError(msg)

    # ---------------------------------------------------
    # Validar que el item pertenezca al requisito
    # aplicado correspondiente
    # ---------------------------------------------------
    if item.id_requisito != req_aplicable.id_requisito:
        msg = "El item no pertenece al requisito indicado"
        raise ValueError(msg)

    # ---------------------------------------------------
    # Crear o actualizar evaluación
    # ---------------------------------------------------
    evaluacion, _ = Evaluacion.objects.update_or_create(
        id_reqAplicable=req_aplicable,
        id_item=item,
        defaults={
            "estado_cumplimiento": estado,
            "justificacion": justificacion,
        },
    )

    # ---------------------------------------------------
    # Recalcular porcentaje automáticamente
    # ---------------------------------------------------
    calcular_porcentaje_cumplimiento(
        req_aplicable.id_reqAplicable,
    )

    # ---------------------------------------------------
    # Retornar evaluación
    # ---------------------------------------------------
    return evaluacion


# Calcula el porcentaje de cumplimiento
# de un requisito aplicado a una empresa
def calcular_porcentaje_cumplimiento(
    id_req_aplicable,
):

    # ---------------------------------------------------
    # Obtener requisito aplicado
    # ---------------------------------------------------
    req = RequisitoAplicable.objects.filter(
        id_reqAplicable=id_req_aplicable,
    ).first()

    # Validar existencia
    if not req:
        msg = "El requisito aplicable no existe"
        raise ValueError(msg)

    # ---------------------------------------------------
    # Total de items del requisito
    # ---------------------------------------------------
    total_items = Item.objects.filter(
        id_requisito=req.id_requisito,
    ).count()

    # ---------------------------------------------------
    # Obtener evaluaciones realizadas
    # ---------------------------------------------------
    evaluaciones = Evaluacion.objects.filter(
        id_reqAplicable=req,
    )

    # ---------------------------------------------------
    # Contador de cumplimiento
    # ---------------------------------------------------
    cumplidos = 0

    for evaluacion in evaluaciones:
        # Se considera cumplimiento:
        # - cumple
        # - no_aplica
        if evaluacion.estado_cumplimiento in [
            "cumple",
            "no_aplica",
        ]:
            cumplidos += 1

    # ---------------------------------------------------
    # Calcular porcentaje
    # ---------------------------------------------------
    porcentaje = 0 if total_items == 0 else (cumplidos / total_items) * 100

    # ---------------------------------------------------
    # Guardar porcentaje actualizado
    # ---------------------------------------------------
    req.porcentaje_cumplimiento = porcentaje
    req.save()

    # ---------------------------------------------------
    # Retornar porcentaje
    # ---------------------------------------------------
    return porcentaje
