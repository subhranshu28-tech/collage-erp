from django import template

register = template.Library()

@register.filter(name='split')
def split_filter(value, delimiter=','):
    """Splits a string by a delimiter. Usage: {{ "a,b,c"|split:"," }}"""
    return value.split(delimiter)
