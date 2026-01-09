from django.db import models

# Create your models here.

class Horario(models.Model):
    codigo = models.CharField(max_length=5)
    inicio = models.TimeField()
    fim = models.TimeField()

    def __str__(self):
        return f"{self.codigo} ({self.inicio} - {self.fim})"

class DiaSemana(models.Model):
    nome = models.CharField(max_length=10)  # Seg, Ter, Qua...

    def __str__(self):
        return self.nome

class Curso(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Turma(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    nome = models.CharField(max_length=50)  # 1º, 2º A, M II

    def __str__(self):
        return f"{self.curso} - {self.nome}"

class Professor(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Disciplina(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Aula(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    dia = models.ForeignKey(DiaSemana, on_delete=models.CASCADE)
    horario = models.ForeignKey(Horario, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('turma', 'dia', 'horario')

