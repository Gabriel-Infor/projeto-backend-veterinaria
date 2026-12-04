from django.db import models


class Pet(models.Model):
    ESPECIE_CHOICES = [
        ('cao', 'Cão'),
        ('gato', 'Gato'),
        ('ave', 'Ave'),
        ('outro', 'Outro'),
    ]

    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=10, choices=ESPECIE_CHOICES)
    raca = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    peso_kg = models.DecimalField(max_digits=5, decimal_places=2)
    vacinado = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} ({self.get_especie_display()})"