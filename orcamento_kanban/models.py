from django.db import models

class Orcamento(models.Model):
    STATUS_CHOICES = [
        ('oficina', 'Oficina'),
        ('pendente', 'Pendente / Aguardando'),
        ('andamento', 'Em Andamento'),
        ('finalizado', 'Finalizado'),
    ]

    placa = models.CharField(max_length=10)
    modelo = models.CharField(max_length=100)
    filial = models.CharField(max_length=100)
    fornecedor = models.CharField(max_length=150)
    servico = models.TextField()
    valor_original = models.DecimalField(max_digits=10, decimal_places=2)
    valor_final = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.placa} - {self.fornecedor} ({self.get_status_display()})"
    
    @property
    def economia(self):
        if self.valor_final is not None:
            return self.valor_original - self.valor_final
        return 0

    class Meta:
        ordering = ['-data_criacao']
