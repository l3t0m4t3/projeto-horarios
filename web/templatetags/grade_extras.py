from django import template

register = template.Library()

@register.simple_tag
def get_aula(grade, dia_id, horario_id):
    return grade.get((dia_id, horario_id))
