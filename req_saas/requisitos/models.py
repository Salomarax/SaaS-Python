from django.db import models


# Empresa
class Empresa(models.Model):
    id_empresa = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre


# Tipo Requisito
class Tipo(models.Model):
    id_tipo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


# Organismo Emisor
class Emisor(models.Model):
    id_emisor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre


# Rubro / Tema
class Rubro(models.Model):
    id_rubro = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


# Requisito (global)
class Requisito(models.Model):
    id_requisito = models.AutoField(primary_key=True)

    norma_bcn_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
    )

    titulo = models.TextField()
    descripcion = models.TextField(blank=True)

    id_emisor = models.ForeignKey(
        Emisor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    id_tipo = models.ForeignKey(Tipo, on_delete=models.SET_NULL, null=True, blank=True)
    id_rubro = models.ForeignKey(
        Rubro,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.titulo


# Item (antes Articulo/Capitulo)
class Item(models.Model):
    id_item = models.AutoField(primary_key=True)
    id_requisito = models.ForeignKey(
        Requisito,
        on_delete=models.CASCADE,
        related_name="items",
    )

    numero_item = models.CharField(max_length=50)
    contenido_item = models.TextField()

    class Meta:
        ordering = ["numero_item"]

    def __str__(self):
        return f"{self.numero_item} - {self.id_requisito.titulo}"


# Modelo que relaciona empresa con requisito aplicable.
class RequisitoAplicable(models.Model):
    id_req_aplicable = models.AutoField(primary_key=True)

    id_empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)
    id_requisito = models.ForeignKey(Requisito, on_delete=models.CASCADE)

    porcentaje_cumplimiento = models.FloatField(default=0)

    class Meta:
        unique_together = ("id_empresa", "id_requisito")

    def __str__(self):
        return f"{self.id_empresa} - {self.id_requisito}"


# Evaluacion
class Evaluacion(models.Model):
    id_evaluacion = models.AutoField(primary_key=True)

    id_req_aplicable = models.ForeignKey(
        RequisitoAplicable,
        on_delete=models.CASCADE,
        related_name="evaluaciones",
    )

    id_item = models.ForeignKey(Item, on_delete=models.CASCADE)

    cumplimiento = models.BooleanField(null=True, blank=True)
    justificacion = models.TextField(blank=True)
    evidencia_url = models.URLField(blank=True)

    class Meta:
        unique_together = ("id_req_aplicable", "id_item")

    def __str__(self):
        return f"Eval {self.id_item} - {self.id_req_aplicable}"
