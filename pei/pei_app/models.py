from django.db import models
from django.utils import timezone

# enum com textchoices, que permite que o enum seja texto
class Status(models.TextChoices):
    RASCUNHO = "Rascunho"
    EM_ANALISE = "Em análise"
    APROVADO = "Aprovado"

class Estudante(models.Model):
    nome = models.CharField(max_length=255, unique=True)
    matricula = models.CharField(max_length=14, unique=True)

    def clean(self):
        erros = {}
        if not self.nome:
            erros['nome'] = "Nome obrigatório"
        if not self.matricula:
            erros['matricula'] = "Matrícula obrigatória"
        return erros

class PEI(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE, related_name="estudante_pei")
    status = models.CharField(choices=Status.choices)
    versao = models.IntegerField()
    data_criacao = models.DateField(auto_now_add=True)

class ItemPEI(models.Model):
    pei = models.ForeignKey(PEI, on_delete=models.CASCADE, related_name="pei_item")
    descricao = models.TextField()
    prazo = models.DateField()    

    def clean(self):
        erros = {}
        if not self.descricao:
            erros['descricao'] = "Descrição obrigatória"
        if self.prazo < timezone.localdate():
            erros['prazo'] = "Prazo não pode estar no passado"