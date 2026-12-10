from django.contrib import admin

from django.contrib import admin
from .models import Pet


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'especie', 'raca', 'peso_kg', 'vacinado', 'criado_em')
    list_filter = ('especie', 'vacinado')
    search_fields = ('nome', 'raca')