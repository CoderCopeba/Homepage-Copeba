from django.contrib import admin
from django.http import HttpResponse
from django.utils import timezone
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .models import Preafiliacion, SolicitudTarjeta

admin.site.site_header = 'Administración COPEBA, R.L.'
admin.site.site_title = 'COPEBA'


def exportar_excel(titulo, columnas):
    """Crea una acción del admin que descarga las filas seleccionadas en un .xlsx.
    columnas: lista de (encabezado, función que recibe el objeto y devuelve el valor)."""

    def accion(modeladmin, request, queryset):
        wb = Workbook()
        ws = wb.active
        ws.title = titulo[:31]
        ws.append([c[0] for c in columnas])
        for celda in ws[1]:
            celda.font = Font(bold=True, color='FFFFFF')
            celda.fill = PatternFill('solid', fgColor='0D5C2A')
            celda.alignment = Alignment(horizontal='center', vertical='center')
        for obj in queryset:
            ws.append([f(obj) for _, f in columnas])
        for i, (enc, _) in enumerate(columnas, start=1):
            largo = max([len(str(enc))] + [len(str(c.value or '')) for c in ws[get_column_letter(i)]])
            ws.column_dimensions[get_column_letter(i)].width = min(largo + 3, 60)
        ws.freeze_panes = 'A2'
        ws.auto_filter.ref = ws.dimensions
        resp = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        nombre = f'{titulo.lower().replace(" ", "-")}-{timezone.localdate():%Y-%m-%d}.xlsx'
        resp['Content-Disposition'] = f'attachment; filename="{nombre}"'
        wb.save(resp)
        return resp

    accion.short_description = 'Descargar seleccionadas en Excel'
    accion.__name__ = f'exportar_{titulo.lower().replace(" ", "_")}'
    return accion


def _fecha(o):
    return timezone.localtime(o.creada).strftime('%d/%m/%Y %H:%M')


def _tel(o):
    return f'{o.telefono[:4]}-{o.telefono[4:]}'


@admin.register(Preafiliacion)
class PreafiliacionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'agencia', 'estado', 'creada')
    list_filter = ('estado', 'agencia', 'creada')
    list_editable = ('estado',)
    search_fields = ('nombre', 'dpi', 'telefono')
    readonly_fields = ('creada',)
    actions = [exportar_excel('Pre-afiliaciones', [
        ('Fecha', _fecha), ('Nombre', lambda o: o.nombre), ('DPI', lambda o: o.dpi),
        ('Teléfono', _tel), ('Agencia', lambda o: o.agencia),
        ('Estado', lambda o: o.get_estado_display()), ('Notas', lambda o: o.notas),
    ])]


@admin.register(SolicitudTarjeta)
class SolicitudTarjetaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'telefono', 'agencia', 'estado', 'creada')
    list_filter = ('tipo', 'estado', 'agencia', 'creada')
    list_editable = ('estado',)
    search_fields = ('nombre', 'dpi', 'telefono')
    readonly_fields = ('creada',)
    actions = [exportar_excel('Pedidos de tarjeta', [
        ('Fecha', _fecha), ('Nombre', lambda o: o.nombre), ('DPI', lambda o: o.dpi),
        ('Teléfono', _tel), ('Agencia', lambda o: o.agencia),
        ('Tipo', lambda o: o.get_tipo_display()), ('Estado', lambda o: o.get_estado_display()),
        ('Notas', lambda o: o.notas),
    ])]
