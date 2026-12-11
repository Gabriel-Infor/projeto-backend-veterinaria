from django.utils import timezone
from rest_framework import serializers

from .models import Pet

class TutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tutor
        fields = ["id", "nome", "cpf", "telefone", "email"]
        read_only_fields = ["id"]


class VeterinarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veterinario
        fields = ["id", "nome", "crmv", "especialidade", "ativo"]
        read_only_fields = ["id"]


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = [
            "id",
            "data_hora",
            "motivo",
            "diagnostico",
            "valor",
            "status",
            "pet",
            "veterinario",
        ]
        read_only_fields = ["id"]
        
class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = ["id", "nome", "especie", "raca", "data_nascimento", "peso_kg", "vacinado", "criado_em",]
        read_only_fields = ["id", "criado_em"]

    def validate_peso_kg(self, value):
        if value <= 0:
            raise serializers.ValidationError("O peso do animal precisa ser maior que zero")
        return value
    
    def validate_data_nascimento(self, value):
        if value > timezone.localdate():
            raise serializers.ValidationError("A data de nascimento não pode estar no futuro.")
        return value