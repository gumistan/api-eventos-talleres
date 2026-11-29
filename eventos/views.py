from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Evento, Asistente, Inscripcion
from .serializers import EventoSerializer, AsistenteSerializer, InscripcionSerializer

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.prefetch_related("inscripciones")
    serializer_class = EventoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = {
        "lugar": ["exact"],
        "fecha": ["date__gte", "date__lte"],
    }
    search_fields = ["nombre", "descripcion"]
    ordering_fields = ["fecha", "cupo"]
    ordering = ["fecha"]

    @action(detail=True)
    def inscritos(self, request, pk=None):
        evento = self.get_object()
        asistentes = Asistente.objects.filter(inscripciones__evento=evento)
        return Response(AsistenteSerializer(asistentes, many=True).data)

class AsistenteViewSet(viewsets.ModelViewSet):
    queryset = Asistente.objects.all()
    serializer_class = AsistenteSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["nombre"]

class InscripcionViewSet(viewsets.ModelViewSet):
    queryset = Inscripcion.objects.select_related("evento", "asistente")
    serializer_class = InscripcionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["evento", "asistente", "asistio"]

    @action(detail=True, methods=["post"], url_path="marcar-asistencia")
    def marcar_asistencia(self, request, pk=None):
        inscripcion = self.get_object()

        if inscripcion.asistio:
            return Response({"asistio": "La asistencia ya se encuentra registrada"}, status=400)
        
        inscripcion.asistio = True
        inscripcion.save(update_fields=["asistio"])
        return Response(self.get_serializer(inscripcion).data)



