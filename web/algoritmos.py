from .models import Aula, Turma, Disciplina, DiaSemana, Horario


def pode_alocar(turma, professor, dia, horario):
    if Aula.objects.filter(turma=turma, dia=dia, horario=horario).exists():
        return False

    if Aula.objects.filter(professor=professor, dia=dia, horario=horario).exists():
        return False

    return True


def pares_consecutivos(horarios):
    return [
        (horarios[i], horarios[i + 1])
        for i in range(len(horarios) - 1)
    ]

def gerar_grade_para_todas_as_turmas():
    dias = list(DiaSemana.objects.all())

    horarios_manha = list(
        Horario.objects.filter(codigo__startswith='M').order_by('inicio')
    )

    horarios_tarde = list(
        Horario.objects.filter(codigo__startswith='T').order_by('inicio')
    )

    # Limpa tudo
    Aula.objects.all().delete()

    turmas = Turma.objects.all().order_by('id')

    for turma in turmas:
        disciplinas = (
            Disciplina.objects
            .filter(turma=turma)
            .order_by('-aulas_por_semana')
        )

        for disciplina in disciplinas:
            professor = disciplina.professor
            aulas_restantes = disciplina.aulas_por_semana

            # ========= MANHÃ =========

            # 1️⃣ blocos duplos
            for dia in dias:
                for h1, h2 in pares_consecutivos(horarios_manha):
                    if aulas_restantes < 2:
                        break

                    if (
                        pode_alocar(turma, professor, dia, h1) and
                        pode_alocar(turma, professor, dia, h2)
                    ):
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=h1
                        )
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=h2
                        )
                        aulas_restantes -= 2

                if aulas_restantes < 2:
                    break

            # 2️⃣ aulas soltas
            for dia in dias:
                for horario in horarios_manha:
                    if aulas_restantes == 0:
                        break

                    if pode_alocar(turma, professor, dia, horario):
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=horario
                        )
                        aulas_restantes -= 1

                if aulas_restantes == 0:
                    break

            # ========= TARDE =========

            # 3️⃣ blocos duplos
            for dia in dias:
                for h1, h2 in pares_consecutivos(horarios_tarde):
                    if aulas_restantes < 2:
                        break

                    if (
                        pode_alocar(turma, professor, dia, h1) and
                        pode_alocar(turma, professor, dia, h2)
                    ):
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=h1
                        )
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=h2
                        )
                        aulas_restantes -= 2

                if aulas_restantes < 2:
                    break

            # 4️⃣ aulas soltas
            for dia in dias:
                for horario in horarios_tarde:
                    if aulas_restantes == 0:
                        break

                    if pode_alocar(turma, professor, dia, horario):
                        Aula.objects.create(
                            turma=turma,
                            disciplina=disciplina,
                            professor=professor,
                            dia=dia,
                            horario=horario
                        )
                        aulas_restantes -= 1

                if aulas_restantes == 0:
                    break

            # ⚠️ aviso (não quebra tudo)
            if aulas_restantes > 0:
                print(
                    f'⚠️ {turma} — '
                    f'faltaram {aulas_restantes} aulas de {disciplina.nome}'
                )

def gerar_grade_automatica(turma):
    dias = list(DiaSemana.objects.all())

    horarios_manha = Horario.objects.filter(
        codigo__startswith='M'
    ).order_by('inicio')

    disciplinas = (
        Disciplina.objects
        .filter(turma=turma)
        .order_by('-aulas_por_semana')
    )

    Aula.objects.filter(turma=turma).delete()

    for disciplina in disciplinas:
        professor = disciplina.professor
        aulas_restantes = disciplina.aulas_por_semana

        for dia in dias:
            for horario in horarios_manha:
                if aulas_restantes == 0:
                    break

                if pode_alocar(turma, professor, dia, horario):
                    Aula.objects.create(
                        turma=turma,
                        disciplina=disciplina,
                        professor=professor,
                        dia=dia,
                        horario=horario
                    )
                    aulas_restantes -= 1

            if aulas_restantes == 0:
                break

        if aulas_restantes > 0:
            raise Exception(
                f'Não foi possível alocar todas as aulas de {disciplina.nome}'
            )
