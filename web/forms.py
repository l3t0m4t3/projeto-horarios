from django import forms
from .models import Aula

class AulaForm(forms.ModelForm):
    class Meta:
        model = Aula
        fields = ['disciplina', 'professor']

    def __init__(self, *args, **kwargs):
        self.turma = kwargs.pop('turma', None)
        self.dia = kwargs.pop('dia', None)
        self.horario = kwargs.pop('horario', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()

        if Aula.objects.filter(
            turma=self.turma,
            dia=self.dia,
            horario=self.horario
        ).exists():
            raise forms.ValidationError(
                "Já existe uma aula cadastrada para esse dia e horário."
            )

        return cleaned_data