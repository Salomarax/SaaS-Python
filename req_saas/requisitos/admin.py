from django.contrib import admin

from .models import Emisor
from .models import Empresa
from .models import Evaluacion
from .models import Item
from .models import Requisito
from .models import RequisitoAplicable
from .models import Rubro
from .models import Tipo

admin.site.register(Empresa)
admin.site.register(Tipo)
admin.site.register(Emisor)
admin.site.register(Rubro)
admin.site.register(Requisito)
admin.site.register(Item)
admin.site.register(RequisitoAplicable)
admin.site.register(Evaluacion)
