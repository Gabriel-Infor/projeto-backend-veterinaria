from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ConsultaViewSet,
    PetViewSet,
    TutorViewSet,
    VeterinarioViewSet,
    resumo_pets,
)

router = DefaultRouter()
router.register(r"pets", PetViewSet, basename="pet")
router.register(r"tutores", TutorViewSet, basename="tutor")
router.register(r"veterinarios", VeterinarioViewSet, basename="veterinario")
router.register(r"consultas", ConsultaViewSet, basename="consulta")

urlpatterns = [
    path("pets/resumo/", resumo_pets, name="pet-resumo"),
    path("", include(router.urls)),
]
