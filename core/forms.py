import re
from django import forms
from .models import Preafiliacion, SolicitudTarjeta


class PreafiliacionForm(forms.ModelForm):
    # Aceptan espacios/guiones; se limpian abajo a 13 y 8 dígitos
    dpi = forms.CharField(label='Número de DPI', max_length=20, widget=forms.TextInput(attrs={'placeholder': '13 dígitos', 'inputmode': 'numeric'}))
    telefono = forms.CharField(label='Teléfono / WhatsApp', max_length=15, widget=forms.TextInput(attrs={'placeholder': 'Ej. 5512-3456', 'inputmode': 'tel', 'autocomplete': 'tel'}))

    class Meta:
        model = Preafiliacion
        fields = ['nombre', 'dpi', 'telefono', 'agencia']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Ej. María Elena Tzoc', 'autocomplete': 'name'}),
            'dpi': forms.TextInput(attrs={'placeholder': '13 dígitos', 'inputmode': 'numeric', 'maxlength': 13, 'pattern': r'\d{13}'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Ej. 5512-3456', 'inputmode': 'tel', 'autocomplete': 'tel'}),
            'agencia': forms.Select(),
        }

    def __init__(self, *args, agencias=(), **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['agencia'].widget.choices = [(a, a) for a in agencias]

    def clean_nombre(self):
        n = ' '.join(self.cleaned_data['nombre'].split())
        if len(n.split()) < 2:
            raise forms.ValidationError('Escribe tu nombre y apellido.')
        return n

    def clean_dpi(self):
        d = re.sub(r'\D', '', self.cleaned_data['dpi'])
        if len(d) != 13:
            raise forms.ValidationError('El DPI debe tener 13 dígitos.')
        return d

    def clean_telefono(self):
        t = re.sub(r'\D', '', self.cleaned_data['telefono'])
        if t.startswith('502') and len(t) == 11:
            t = t[3:]
        if len(t) != 8:
            raise forms.ValidationError('El teléfono debe tener 8 dígitos.')
        return t

    def clean_agencia(self):
        a = self.cleaned_data['agencia']
        if a not in dict(self.fields['agencia'].widget.choices):
            raise forms.ValidationError('Selecciona una agencia.')
        return a


class SolicitudTarjetaForm(PreafiliacionForm):
    """Mismas validaciones de nombre, DPI, teléfono y agencia que la pre-afiliación."""

    class Meta(PreafiliacionForm.Meta):
        model = SolicitudTarjeta
        fields = ['tipo', 'nombre', 'dpi', 'telefono', 'agencia']
        widgets = {**PreafiliacionForm.Meta.widgets, 'tipo': forms.RadioSelect()}
