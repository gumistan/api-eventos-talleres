from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    fecha = models.DateTimeField()
    lugar = models.CharField(max_length=120)
    cupo = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nombre} - {self.fecha}"

class Asistente(models.Model):
    nombre = models.CharField(max_length=120)
    codigo = models.CharField(max_length=20, unique=True)
    correo = models.EmailField(unique=True)
    programa = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Inscripcion(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.PROTECT, related_name="inscripciones")
    asistente = models.ForeignKey(Asistente, on_delete=models.PROTECT, related_name="inscripciones")
    fecha_inscripcion = models.DateTimeField(auto_now_add=True)
    asistio = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.evento.nombre} - {self.asistente.nombre} - {self.fecha_inscripcion}"