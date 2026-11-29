from django.contrib import admin
from .models import Preafiliacion

admin.site.site_header = 'Administración COPEBA, R.L.'
admin.site.site_title = 'COPEBA'


@admin.register(Preafiliacion)
class PreafiliacionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'agencia', 'estado', 'creada')
    list_filter = ('estado', 'agencia', 'creada')
    list_editable = ('estado',)
    search_fields = ('nombre', 'dpi', 'telefono')
    readonly_fields = ('creada',)
