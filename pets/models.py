from django.db import models


class Tutor(models.Model):
    nome = models.CharField(max_length=120)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    endereco = models.CharField(max_length=200, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.cpf})"


class Veterinario(models.Model):
    nome = models.CharField(max_length=120)
    crmv = models.CharField(max_length=20, unique=True)
    especialidade = models.CharField(max_length=80)
    telefone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f"Dr(a). {self.nome} - CRMV: {self.crmv}"


class Pet(models.Model):
    ESPECIE_CHOICES = [
        ('cao', 'Cão'),
        ('gato', 'Gato'),
        ('ave', 'Ave'),
        ('outro', 'Outro'),
    ]

    tutor = models.ForeignKey(
        Tutor,
        on_delete=models.PROTECT,
        related_name='pets',
        null=True,
        blank=True,
    )
    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=10, choices=ESPECIE_CHOICES)
    raca = models.CharField(max_length=100, blank=True)
    data_nascimento = models.DateField()
    peso_kg = models.DecimalField(max_digits=5, decimal_places=2)
    vacinado = models.BooleanField(default=False)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} ({self.get_especie_display()})"


class Consulta(models.Model):
    STATUS_CHOICES = [
        ('agendada', 'Agendada'),
        ('realizada', 'Realizada'),
        ('cancelada', 'Cancelada'),
    ]

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='consultas',
    )
    veterinario = models.ForeignKey(
        Veterinario,
        on_delete=models.PROTECT,
        related_name='consultas',
    )
    data_hora = models.DateTimeField()
    motivo = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='agendada',
    )
    observacoes = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_hora']

    def __str__(self):
        return f"Consulta de {self.pet.nome} com {self.veterinario.nome} ({self.get_status_display()})"