from django.db import models


class Empresa(models.Model):
    id_empresa = models.AutoField(primary_key=True)
    nombre_empresa = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre_empresa


class Tipo(models.Model):
    id_tipo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Emisor(models.Model):
    id_emisor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre


class Rubro(models.Model):
    id_rubro = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Requisito(models.Model):
    id_requisito = models.AutoField(primary_key=True)

    norma_bcn_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
    )

    titulo = models.TextField()
    descripcion = models.TextField(blank=True, null=True)

    numero = models.CharField(max_length=50, db_index=True)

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

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        tipo = self.id_tipo.nombre if self.id_tipo else ""
        numero = self.numero or ""
        return f"{tipo} {numero} - {self.titulo}"


class Item(models.Model):
    id_item = models.AutoField(primary_key=True)
    id_requisito = models.ForeignKey(
        Requisito,
        on_delete=models.CASCADE,
        related_name="items",
    )

    numero_item = models.CharField(max_length=50)
    contenido_item = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["numero_item"]

    def __str__(self):
        return f"{self.numero_item} - {self.id_requisito.titulo}"


class RequisitoAplicable(models.Model):
    id_reqAplicable = models.AutoField(primary_key=True)

    id_empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE)
    id_requisito = models.ForeignKey(Requisito, on_delete=models.CASCADE)

    porcentaje_cumplimiento = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("id_empresa", "id_requisito")

    def __str__(self):
        return f"{self.id_empresa} - {self.id_requisito}"


class Evaluacion(models.Model):
    ESTADO_CHOICES = [
        ("cumple", "Cumple"),
        ("no_cumple", "No cumple"),
        ("no_aplica", "No aplica"),
    ]

    id_evaluacion = models.AutoField(primary_key=True)

    id_reqAplicable = models.ForeignKey(
        RequisitoAplicable,
        on_delete=models.CASCADE,
        related_name="evaluaciones",
    )

    id_item = models.ForeignKey(Item, on_delete=models.CASCADE)

    estado_cumplimiento = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        null=True,
        blank=True,
    )

    justificacion = models.TextField(blank=True)
    evidencia_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("id_reqAplicable", "id_item")

    def __str__(self):
        return f"Eval {self.id_item} - {self.id_reqAplicable}"
