from django.urls import path
from .views import *

urlpatterns = [
    path('turma/<int:turma_id>/grade/', grade_horario, name='grade_horario'),
    path(
        'turma/<int:turma_id>/dia/<int:dia_id>/horario/<int:horario_id>/add/',
        adicionar_aula,
        name='adicionar_aula'
    ),
    path(
        'turma/<int:turma_id>/dia/<int:dia_id>/horario/<int:horario_id>/',
        adicionar_aula,
        name='aula_modal'
    ),
    path(
        'aula/<int:aula_id>/editar/',
        adicionar_aula,
        name='editar_aula_modal'
    ),
    path('aula/<int:aula_id>/apagar/', apagar_aula, name='apagar_aula'),
]
