from django import forms
from .models import *

class AulaForm(forms.ModelForm):
    class Meta:
        model = Aula
        fields = ['disciplina']

    def __init__(self, *args, **kwargs):
        self.turma = kwargs.pop('turma')
        self.dia = kwargs.pop('dia')
        self.horario = kwargs.pop('horario')
        super().__init__(*args, **kwargs)

        # 👇 MOSTRA APENAS DISCIPLINAS DA TURMA
        self.fields['disciplina'].queryset = (
            self.fields['disciplina']
            .queryset
            .filter(turma=self.turma)
        )

    def clean(self):
        cleaned_data = super().clean()
        disciplina = cleaned_data.get('disciplina')

        if not disciplina:
            return cleaned_data

        professor = disciplina.professor

        qs = Aula.objects.filter(
            professor=professor,
            dia=self.dia,
            horario=self.horario,
        )

        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            aula = qs.first()
            raise forms.ValidationError(
                f"O professor {professor} já está dando aula na turma "
                f"{aula.turma} neste horário."
            )

        return cleaned_data