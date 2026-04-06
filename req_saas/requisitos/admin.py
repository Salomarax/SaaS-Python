from django.contrib import admin
from .models import (
    
    Empresa,
    Tipo,
    Emisor,
    Rubro,
    Requisito,
    Item,
    RequisitoAplicable,
    Evaluacion,
)


admin.site.register(Empresa)
admin.site.register(Tipo)
admin.site.register(Emisor)
admin.site.register(Rubro)
admin.site.register(Requisito)
admin.site.register(Item)
admin.site.register(RequisitoAplicable)
admin.site.register(Evaluacion)