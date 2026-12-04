from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import PetViewSet, resumo_pets

router = DefaultRouter()
router.register(r"pets", PetViewSet, basename="pet")

urlpatterns = [
    path("pets/resumo/", resumo_pets, name="pet-resumo"),
    path("", include(router.urls)),
]
