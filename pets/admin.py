from django.contrib import admin
from .models import Tutor, Veterinario, Pet, Consulta


@admin.register(Tutor)
class TutorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'cpf', 'telefone', 'email', 'criado_em')
    list_filter = ('criado_em',)
    search_fields = ('nome', 'cpf', 'email')


@admin.register(Veterinario)
class VeterinarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'crmv', 'especialidade', 'telefone', 'ativo')
    list_filter = ('especialidade', 'ativo')
    search_fields = ('nome', 'crmv', 'email')


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'especie', 'raca', 'tutor', 'peso_kg', 'vacinado', 'criado_em')
    list_filter = ('especie', 'vacinado')
    search_fields = ('nome', 'raca', 'tutor__nome')


@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet', 'veterinario', 'data_hora', 'valor', 'status')
    list_filter = ('status', 'veterinario', 'data_hora')
    search_fields = ('pet__nome', 'veterinario__nome', 'motivo')