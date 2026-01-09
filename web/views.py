from django.shortcuts import render, get_object_or_404
from .models import Turma, Aula, DiaSemana, Horario
from .forms import AulaForm
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.db import IntegrityError

def adicionar_aula(request, turma_id=None, dia_id=None, horario_id=None, aula_id=None):
    aula = None

    if aula_id:
        aula = get_object_or_404(Aula, id=aula_id)
        turma = aula.turma
        dia = aula.dia
        horario = aula.horario
    else:
        turma = get_object_or_404(Turma, id=turma_id)
        dia = get_object_or_404(DiaSemana, id=dia_id)
        horario = get_object_or_404(Horario, id=horario_id)

    if request.method == 'POST':
        form = AulaForm(
            request.POST,
            instance=aula,
            turma=turma,
            dia=dia,
            horario=horario
        )
        if form.is_valid():
            aula = form.save(commit=False)
            aula.turma = turma
            aula.dia = dia
            aula.horario = horario
            try:
                aula.save()
                return HttpResponse('OK')
            except IntegrityError:
                form.add_error(None, 'Conflito de horário.')
    else:
        form = AulaForm(
            instance=aula,
            turma=turma,
            dia=dia,
            horario=horario
        )

    html = render_to_string(
        'horarios/_form_aula.html',
        {
            'form': form,
            'turma': turma,
            'dia': dia,
            'horario': horario,
            'aula': aula,
        },
        request=request
    )

    return HttpResponse(html)


def grade_horario(request, turma_id):
    turma = get_object_or_404(Turma, id=turma_id)

    dias = DiaSemana.objects.all()
    horarios = Horario.objects.all().order_by('inicio')

    grade = {}
    for aula in Aula.objects.filter(turma=turma):
        grade[(aula.dia.id, aula.horario.id)] = aula

    return render(
        request,
        'horarios/grade.html',   # ⬅️ TEM que ser esse
        {
            'turma': turma,
            'dias': dias,
            'horarios': horarios,
            'grade': grade,
        }
    )


