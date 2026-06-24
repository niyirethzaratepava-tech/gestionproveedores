from django.db import models
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator


class Proveedor(models.Model):

    nit = models.CharField(
        max_length=15,
        unique=True,
        validators=[
            RegexValidator(
                r'^\d{8,15}$',
                'El NIT debe tener entre 8 y 15 dígitos.'
            )
        ]
    )

    nombre = models.CharField(max_length=120)

    telefono = models.CharField(
        max_length=15,
        validators=[
            RegexValidator(
                r'^\d{7,10}$',
                'El teléfono debe tener entre 7 y 10 dígitos.'
            )
        ]
    )

    correo = models.EmailField(unique=True)

    direccion = models.CharField(max_length=150)

    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'proveedor'

    def __str__(self):
        return self.nombre

class Criterio(models.Model):

    nombre = models.CharField(max_length=100)

    descripcion = models.TextField()

    peso = models.DecimalField(
        max_digits=3,
        decimal_places=2
    )

    class Meta:
        db_table = 'criterio'

    def __str__(self):
        return self.nombre

class Evaluacion(models.Model):

    class Estado(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        COMPLETADA = 'COMPLETADA', 'Completada'

    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.PROTECT,
        related_name='evaluaciones'
    )

    criterio = models.ForeignKey(
        Criterio,
        on_delete=models.PROTECT,
        related_name='evaluaciones'
    )

    calificacion = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    observacion = models.TextField(
        blank=True
    )

    estado = models.CharField(
        max_length=15,
        choices=Estado.choices,
        default=Estado.PENDIENTE
    )

    fecha = models.DateField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'evaluacion'
        ordering = ['id']

    def __str__(self):
        return f"{self.proveedor} - {self.criterio}"
        