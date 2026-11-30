from django.contrib import admin
from .models import Evento, Asistente, Inscripcion

# Register your models here.

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion", "fecha", "lugar", "cupo")
    search_fields = ("nombre", "descripcion")
    ordering = ("fecha",)
    list_filter = ("fecha", "lugar")

@admin.register(Asistente)
class AsistenteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "correo", "programa")
    search_fields = ("nombre", "correo")
    ordering = ("correo",)
    list_filter = ("programa",)

@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("evento__nombre", "asistente__correo", "fecha_inscripcion", "asistio")
    ordering = ("fecha_inscripcion",)
    search_fields = ("asistente__nombre", "asistente__correo", "evento__nombre")
    list_filter = ("evento__nombre", "asistio")
    list_select_related = ("evento", "asistente")
