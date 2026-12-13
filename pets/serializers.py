from django.utils import timezone
from rest_framework import serializers

from .models import Consulta, Pet, Tutor, Veterinario

class TutorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tutor
        fields = ["id", "nome", "cpf", "telefone", "email"]
        read_only_fields = ["id"]
    
    def validate_cpf(self, value):
        cpf_limpo = value.strip()
        if not cpf_limpo.isdigit() or len(cpf_limpo) != 11:
            raise serializers.ValidationError(
                "O CPF deve conter exatamente 11 dígitos numéricos, sem pontos ou traços."
            )
        return cpf_limpo
    

class VeterinarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veterinario
        fields = ["id", "nome", "crmv", "especialidade", "telefone", "email", "ativo"]
        read_only_fields = ["id"]


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = [
            "id",
            "data_hora",
            "motivo",
            "observacoes",
            "valor",
            "status",
            "pet",
            "veterinario",
        ]
        read_only_fields = ["id"]

    def validate_valor(self, value):
        if value is not None and value <= 0:
            raise serializers.ValidationError(
                "O valor da consulta deve ser maior que zero."
            )
        return value

    def validate_data_hora(self, value):
        if value is not None and value < timezone.now():
            raise serializers.ValidationError(
                "A data e hora da consulta não podem estar no passado."
            )
        return value

    
class PetSerializer(serializers.ModelSerializer):
    tutor = serializers.PrimaryKeyRelatedField(
        queryset=Tutor.objects.all(),
        error_messages={
            "does_not_exist": "O tutor informado com id {pk_value} não existe.",
            "incorrect_type": "Informe um ID de tutor válido (número inteiro).",
        },
    )

    class Meta:
        model = Pet
        fields = [
            "id", "nome", "especie", "raca", "data_nascimento",
            "peso_kg", "vacinado", "criado_em", "tutor",
        ]
        read_only_fields = ["id", "criado_em"]

    def validate_peso_kg(self, value):
        if value <= 0:
            raise serializers.ValidationError("O peso do animal precisa ser maior que zero")
        return value

    def validate_data_nascimento(self, value):
        if value > timezone.localdate():
            raise serializers.ValidationError("A data de nascimento não pode estar no futuro.")
        return value