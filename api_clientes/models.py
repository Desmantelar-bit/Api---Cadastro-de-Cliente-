from django.db import models

# Create your models here.

class Valor(models.Model):
    Valor = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"R$ {self.Valor}"

class Instalador(models.Model):
    Nome = models.CharField(max_length=100)
    
    def __str__(self):
        return self.Nome

class DataPag(models.Model):
    DataPaga = models.CharField(max_length=10)
    
    def __str__(self):
        return str(self.DataPaga)

class DataVenc(models.Model):
    DataVenci = models.CharField(max_length=10)
    
    def __str__(self):
        return str(self.DataVenci)

class Plano(models.Model):
    MB = models.CharField(max_length=100)
    ValorId = models.ForeignKey(Valor, verbose_name="Valor", on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.MB} - {self.ValorId}"

class Cliente(models.Model):
    NomeCompleto = models.CharField(max_length=100)
    DataInstalacao = models.DateField()
    PlanoId = models.ForeignKey(Plano, verbose_name="Plano", on_delete=models.CASCADE)
    ValorId = models.ForeignKey(Valor, verbose_name="Valor", on_delete=models.CASCADE)
    InstaladorId = models.ForeignKey(Instalador, verbose_name="Instalador", on_delete=models.CASCADE)
    RG = models.CharField(max_length=20)
    CPF = models.CharField(max_length=20)
    Telefone = models.CharField(max_length=20)
    Endereco = models.CharField(max_length=200)
    DataPagId = models.ForeignKey(DataPag, verbose_name="Data de Pagamento", on_delete=models.CASCADE)
    DataVencId = models.ForeignKey(DataVenc, verbose_name="Data de Vencimento", on_delete=models.CASCADE)
    
    def __str__(self):
        return self.NomeCompleto


