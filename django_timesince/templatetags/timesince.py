from datetime import datetime

from django.template import Library
from django.utils.timesince import timesince as _timesince


register = Library()


@register.filter
def timesince(d):
    if not d:
        return ''
    td = datetime.now()-d
    total_seconds = td.total_seconds()
    if not td.days and total_seconds<60:
        return ('%s second' % int(total_seconds))+('s' if not int(total_seconds) else '')
    return _timesince(d).split(',')[0]
