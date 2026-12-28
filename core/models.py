from django.db import models


class Preafiliacion(models.Model):
    ESTADOS = [('nueva', 'Nueva'), ('contactada', 'Contactada'), ('cita', 'Cita agendada'), ('afiliada', 'Afiliada'), ('descartada', 'Descartada')]

    nombre = models.CharField('Nombre completo', max_length=150)
    dpi = models.CharField('Número de DPI', max_length=13)
    telefono = models.CharField('Teléfono / WhatsApp', max_length=8, blank=True)
    agencia = models.CharField('Agencia de preferencia', max_length=80, blank=True)
    estado = models.CharField(max_length=12, choices=ESTADOS, default='nueva')
    notas = models.TextField(blank=True)
    creada = models.DateTimeField('Fecha de solicitud', auto_now_add=True)

    class Meta:
        verbose_name = 'Pre-afiliación'
        verbose_name_plural = 'Pre-afiliaciones'
        ordering = ['-creada']

    def __str__(self):
        return f'{self.nombre} ({self.agencia})'


class SolicitudTarjeta(models.Model):
    TIPOS = [('cambio', 'Cambio de tarjeta actual (gratis)'), ('nueva', 'Tarjeta nueva (primera vez)')]
    ESTADOS = [('nueva', 'Nueva'), ('contactada', 'Contactada'), ('en_proceso', 'En proceso'),
               ('lista', 'Lista para entregar'), ('entregada', 'Entregada'), ('descartada', 'Descartada')]

    nombre = models.CharField('Nombre completo', max_length=150)
    dpi = models.CharField('Número de DPI', max_length=13)
    telefono = models.CharField('Teléfono / WhatsApp', max_length=8, blank=True)
    agencia = models.CharField('Agencia donde recogerá', max_length=80, blank=True)
    tipo = models.CharField('Tipo de solicitud', max_length=10, choices=TIPOS, default='cambio')
    estado = models.CharField(max_length=12, choices=ESTADOS, default='nueva')
    notas = models.TextField(blank=True)
    creada = models.DateTimeField('Fecha de solicitud', auto_now_add=True)

    class Meta:
        verbose_name = 'Solicitud de tarjeta'
        verbose_name_plural = 'Solicitudes de tarjeta'
        ordering = ['-creada']

    def __str__(self):
        return f'{self.nombre} - {self.get_tipo_display()}'
