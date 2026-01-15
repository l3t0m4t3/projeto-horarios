from django.db import models
from django.core.exceptions import ValidationError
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
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Disciplina(models.Model):
    nome = models.CharField(max_length=100)
    turma = models.ForeignKey(
        Turma,
        on_delete=models.CASCADE,
        related_name='disciplinas'
    )
    aulas_por_semana = models.PositiveIntegerField()
    professor = models.ForeignKey(
        Professor,
        on_delete=models.PROTECT
    )

    def __str__(self):
        return f'{self.nome}'

class Aula(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    dia = models.ForeignKey(DiaSemana, on_delete=models.CASCADE)
    horario = models.ForeignKey(Horario, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor, on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['turma', 'dia', 'horario'],
                name='unique_aula_por_turma'
            ),
            models.UniqueConstraint(
                fields=['professor', 'dia', 'horario'],
                name='unique_professor_horario'
            ),
        ]

    def save(self, *args, **kwargs):
        self.professor = self.disciplina.professor
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.turma}-{self.dia}-{self.horario}'

