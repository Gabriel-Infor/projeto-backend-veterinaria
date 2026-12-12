from django.db.models import Count, ProtectedError
from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from .models import Consulta, Pet, Tutor, Veterinario
from .serializers import (
    ConsultaSerializer,
    PetSerializer,
    TutorSerializer,
    VeterinarioSerializer,
)


class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.all()
    serializer_class = PetSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        especie = self.request.query_params.get("especie")
        vacinado = self.request.query_params.get("vacinado")

        if especie:
            queryset = queryset.filter(especie__iexact=especie.strip())

        if vacinado is not None:
            valor = vacinado.strip().lower()
            if valor in ("true", "1", "sim"):
                queryset = queryset.filter(vacinado=True)
            elif valor in ("false", "0", "nao", "não"):
                queryset = queryset.filter(vacinado=False)
            else:
                raise ValidationError(
                    {"vacinado": "Use true/false (ou 1/0) para vacinado."}
                )

        tutor = self.request.query_params.get("tutor")

        if tutor and tutor.isdigit():
            queryset = queryset.filter(tutor_id=tutor)

        return queryset

    @action(detail=True, methods=["post"])
    def vacinar(self, request, pk=None):
        pet = self.get_object()

        if pet.vacinado:
            return Response(
                {"detail": "Este pet já está vacinado."},
                status=status.HTTP_409_CONFLICT,
            )

        pet.vacinado = True
        pet.save()

        return Response(self.get_serializer(pet).data)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Não é possível apagar este registro porque ele está em uso."},
                status=status.HTTP_409_CONFLICT,
            )


@api_view(["GET"])
def resumo_pets(request):
    total = Pet.objects.count()
    vacinados = Pet.objects.filter(vacinado=True).count()
    por_especie = list(
        Pet.objects.values("especie")
        .annotate(total=Count("id"))
        .order_by("especie")
    )

    return Response(
        {
            "total": total,
            "vacinados": vacinados,
            "nao_vacinados": total - vacinados,
            "por_especie": por_especie,
        }
    )


class TutorViewSet(viewsets.ModelViewSet):
    queryset = Tutor.objects.all()
    serializer_class = TutorSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Não é possível apagar este registro porque ele está em uso."},
                status=status.HTTP_409_CONFLICT,
            )


class VeterinarioViewSet(viewsets.ModelViewSet):
    queryset = Veterinario.objects.all()
    serializer_class = VeterinarioSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Não é possível apagar este registro porque ele está em uso."},
                status=status.HTTP_409_CONFLICT,
            )


class ConsultaViewSet(viewsets.ModelViewSet):
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Não é possível apagar este registro porque ele está em uso."},
                status=status.HTTP_409_CONFLICT,
            )
